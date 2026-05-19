import os
import argparse
import torch
import copy
import random
import torchvision
import itertools
import numpy as np
import math
import pandas as pd
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
import contextlib
import predict_att
from io import BytesIO
from multi_task_loss import MultiTaskLoss
from utils.logger import Logger
from utils import utils
from utils import utils_torch
from utils.utils_torch import get_transforms
from utils.average_value_tracker import AverageValueTracker
from utils.utils import LoopingIterator
from evaluation_loop import evaluate

import time
from datetime import datetime
from tqdm.auto import tqdm
from pathlib import Path

# for transformer seg
from att_dataset_seg import AttDatasetSeg
from modelsseg import AttributePredictorSeg, SegBasedAggLayer

utils_torch.make_deterministic(123)


def setup_args():
    parser = argparse.ArgumentParser(
        description="Segmentation Based Attribute Recognition"
    )
    # datasets
    parser.add_argument(
        "--attribute",
        type=str,
        default="./dataset_txt/attribute.yml",
        help="attribute yaml file that defines the attribtue names and possible values",
    )
    parser.add_argument(
        "--train",
        type=str,
        default="./dataset_txt/pbc_attr_v1_ccrop_train.csv",
        help="training data",
    )
    parser.add_argument(
        "--image_crop",
        type=int,
        default=224,
        help="image crop size",
    )
    parser.add_argument(
        "--image_dir",
        default="./data/PBC/pbcseg_final_v1/",
        help="Root directory containing image files",
    )
    parser.add_argument(
        "--val",
        type=str,
        default="./dataset_txt/pbc_attr_v1_ccrop_val.csv",
        help="validation data",
    )
    parser.add_argument(
        "--image_dir_val",
        default=None,
        help="Root directory containing image files if different from train",
    )
    parser.add_argument(
        "--test",
        nargs="*",
        default=[
            "./dataset_txt/pbc_attr_v1_ccrop_test.csv",
        ],
        help="Paths to the test CSV files. Multiple paths possible.",
    )
    parser.add_argument(
        "--image_dir_test",
        nargs="*",
        default=["./data/PBC/pbcseg_final_v1/"],
        help="Root directories for test images, corresponding to each test file path",
    )
    parser.add_argument("--batch_size", type=int, default=96, help="batch size")
    parser.add_argument(
        "--lr", type=float, default=0.0001, help="initial learning rate"
    )
    parser.add_argument(
        "--lr_min",
        type=float,
        default=-1,
        help="minimum learning rate to reach with cosine lr decay. -1 means no lr scheduler",
    )
    parser.add_argument("--decay", type=float, default=0.01, help="weight decay")
    parser.add_argument(
        "--num_iterations",
        type=int,
        default=2000,
        help="number of iterations (training steps)",
    )
    parser.add_argument(
        "--eval_interval",
        type=int,
        default=200,
        help="evaluation interval in iterations (-1 means no mid-training evaluation)",
    )
    parser.add_argument(
        "--eval_metric",
        default="f1_macro",
        help="Evaluation metric for model selection.",
        choices=["f1_macro", "acc", "loss_val"],
    )
    parser.add_argument(
        "--grad_acc",
        type=int,
        default=1,
        help="gradient accumulation steps. 1 means no gradient accumulation",
    )
    parser.add_argument(
        "--backbone", default="resnet50", help="Choice of image encoder"
    )
    parser.add_argument(
        "--freeze_backbone",
        action="store_true",
        help="Freeze the image encoder if specified",
    )
    parser.add_argument(
        "--use_eval_mode",
        action="store_true",
        help="Use .eval() even for training. Only for backbone. ResNet often improves the performance with this.",
    )
    parser.add_argument(
        "--pretrained",
        type=str,
        default="imagenet",
        help="pretrained weight of backbone",
    )
    parser.add_argument("--resume", type=str, default=None, help="checkpoint to resume")
    parser.add_argument(
        "--agg",
        type=str,
        default="no",
        help="context aggregation layer. no means no segmentation based encoding",
        choices=["no", "concat", "max", "ave", "wave","sa_plain", "sa_plain_ln", "max+"],
    )
    parser.add_argument(
        "--label_smoothing", type=float, default=0.05, help="label smoothing"
    )
    parser.add_argument(
        "--seed", default=1, type=int, help="seed. -1 means random from time."
    )
    parser.add_argument(
        "--cudnn_deterministic", type=int, default=1, help="cudnn_deterministic"
    )
    parser.add_argument(
        "--cudnn_benchmark", type=int, default=0, help="cudnn_benchmark"
    )
    parser.add_argument("--cudnn_enabled", type=int, default=1, help="cudnn_enabled")
    parser.add_argument(
        "--workers", type=int, default=8, help="workers for torch.utils.data.DataLoader"
    )
    parser.add_argument(
        "--float16",
        type=int,
        default=1,
        help="use half precision training or not. 0 is no half precision. 1 is half precision. ",
    )
    parser.add_argument(
        "--float32_precision",
        type=str,
        default="medium",
        choices=["highest", "high", "medium"],
        help="value for torch.set_float32_matmul_precision()",
    )
    parser.add_argument("--compile", action="store_true", help="use torch.compile")
    parser.add_argument(
        "--compile_mode",
        default="default",
        choices=["default", "reduce-overhead", "max-autotune"],
        help="mode for torch.compile",
    )
    parser.add_argument(
        "--accimage", action="store_true", help="use accimage for image loading"
    )
    parser.add_argument(
        "--save_dir",
        default=None,
        required=False,
        help="Hard-coded directory to save the logs. Otional.  If not specified, --saveroot --saveprefix --saveargs will be used with datetime in the dir name.",
    )
    parser.add_argument(
        "--saveroot",
        default="./experiments/cls",
        help="Root directory to make the output directory",
    )
    parser.add_argument(
        "--saveprefix",
        default="att",
        help="prefix to append to the name of log directory",
    )
    parser.add_argument(
        "--saveargs",
        default=["backbone", "agg", "seed"],
        nargs="+",
        help="args to append to the name of log directory",
    )
    parser.add_argument(
        "--savemodel",
        type=int,
        default=0,
        choices=[0, 1],
        help="savemodel weights or not",
    )
    parser.add_argument(
        "--single_thread_logging",
        action="store_true",
        help="Do not use multi-thread for logging",
    )
    return parser.parse_args()


def main(args):
    print(args)

    # set seed and other basic configurations
    args.seed = utils.setup_seed(args.seed)
    utils_torch.make_deterministic(
        args.seed,
        cudnn_deterministic=args.cudnn_deterministic,
        cudnn_benchmark=args.cudnn_benchmark,
        cudnn_enabled=args.cudnn_enabled,
    )
    torch.set_float32_matmul_precision(args.float32_precision)

    # logging
    if args.save_dir is None:
        log_dir = utils.setup_savedir(
            prefix=args.saveprefix,
            basedir=args.saveroot,
            args=args,
            append_args=args.saveargs,
        )
    else:
        log_dir = args.save_dir
        if os.path.exists(log_dir):
            print(
                f"Directory {log_dir} already exists. Please delete it or specify a different directory."
            )
            exit(1)
        os.makedirs(log_dir)
        print(f"Saving logs to {log_dir}")
    log = {}
    log["git"] = utils.check_gitstatus()
    log["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_metadata_path = os.path.join(log_dir, "log_metadata.json")
    utils.save_json(log, log_metadata_path)
    utils.save_args(log_dir, args)
    log_path = os.path.join(log_dir, "log.json")
    logger = Logger(log_path, multithreading=(not args.single_thread_logging))

    # dataset and dataloader
    attribute_dict = utils.load_yaml(args.attribute)
    if args.image_dir_val is None:
        args.image_dir_val = args.image_dir
    df_train = pd.read_csv(args.train)
    dataset_train = AttDatasetSeg(
        df_train,
        image_dir=args.image_dir,
        attribute_encoders=attribute_dict,
        pflip=0.5,
        crop_size=args.image_crop,
        random_crop=True,
    )
    df_val = pd.read_csv(args.val)
    dataset_val = AttDatasetSeg(
        df_val,
        image_dir=args.image_dir_val,
        attribute_encoders=attribute_dict,
        pflip=0,
        crop_size=args.image_crop,
        random_crop=False,
    )
    dataloader_train = DataLoader(
        dataset_train,
        batch_size=args.batch_size,
        shuffle=True,
        num_workers=args.workers,
        persistent_workers=(args.workers > 0),
        pin_memory=True,
        drop_last=True,
    )
    dataloader_val = DataLoader(
        dataset_val,
        batch_size=args.batch_size,
        shuffle=False,
        num_workers=args.workers,
        persistent_workers=(args.workers > 0),
        pin_memory=True,
        drop_last=False,
    )

    # image encoder
    image_encoder, image_encoder_output_dim = utils_torch.get_image_encoder(
        args.backbone, pretrained=args.pretrained
    )
    # image_encoder.classifier = nn.Flatten()
    for param in image_encoder.parameters():
        param.requires_grad = True
    if args.freeze_backbone:
        for param in image_encoder.parameters():
            param.requires_grad = False

    # attribute prediction model
    attribute_sizes = [len(attribute_dict[key]) for key in attribute_dict.keys()]

    seg_image_encoder = SegBasedAggLayer(
        image_encoder,
        agg=args.agg,
    )
    with torch.no_grad():
        fakeimg = torch.zeros(1, 3, 224, 224)
        fakeseg = torch.zeros(1, 6, 224, 224)
        image_encoder_output_dim = int(seg_image_encoder(fakeimg, fakeseg).size(1))
    model = AttributePredictorSeg(
        attribute_sizes=attribute_sizes,
        image_encoder_output_dim=image_encoder_output_dim,
        seg_image_encoder=seg_image_encoder,
    )

    if args.resume is not None:
        model = utils.resume_model(model, args.resume, state_dict_key="model")
    model.cuda()

    # loss
    task_configs = []
    attribute_names = list(attribute_dict.keys())
    weight = 1.0 / len(attribute_names)
    for i in range(len(attribute_names)):
        task_configs.append(
            {
                "name": attribute_names[i],
                "loss_func": nn.CrossEntropyLoss(label_smoothing=args.label_smoothing),
                "weight": weight,
            }
        )
    criterion = MultiTaskLoss(task_configs)

    # sgd training optimizer,  lr scheduler, etc 
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.decay)
    optimizer.zero_grad()

    scheduler = None
    if args.lr_min >= 0:
        print("lr scheduler is used")
        assert args.lr > args.lr_min, "lr_min must be smaller than lr"
        scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
            optimizer, T_max=args.num_iterations, eta_min=args.lr_min
        )  # You can adjust eta_min as needed

    # if args.ema > 0:
    #     ema = EMA(model, args.ema)

    # computing
    scaler = None
    model_compiled = None
    if args.float16:
        print("mixed precision training!")
        # https://pytorch.org/blog/accelerating-training-on-nvidia-gpus-with-pytorch-automatic-mixed-precision/
        scaler = torch.cuda.amp.GradScaler()
    if args.compile:
        print(f"model is complied with torch.compile with {args.compile_mode} mode")
        # we want to keep model (uncompiled model) for loading and saving weights
        # see https://discuss.pytorch.org/t/how-to-save-load-a-model-with-torch-compile/179739/2
        model_compiled = torch.compile(model, mode=args.compile_mode)
    if args.accimage:
        torchvision.set_image_backend("accimage")

    # prepare for training loop
    # create an AverageValueTracker for the specified metrics
    metrics_to_track = ["loss", "loss_cls"]
    value_tracker = AverageValueTracker(metrics_to_track)

    # initialize metric tracking, assume higher metric is better
    current_val_metric = 0
    best_val_metric = float("-inf")
    best_iter = 0
    best_epoch = 0

    # starting to train with SGD iterations
    looping_iterator = LoopingIterator(dataloader_train)
    tqdm_bar = tqdm(
        total=args.num_iterations, desc="Train", unit="batch", dynamic_ncols=True
    )
    # loss_adapt = torch.tensor(0.0)
    if args.compile:
        model_nocompile = model  # keep it for saving weights etc
        model = model_compiled
    if args.use_eval_mode:
        model.train()
        model.seg_image_encoder.image_encoder.eval()
    else:
        model.train()
    for i, data in enumerate(looping_iterator, start=1):
        if i > args.num_iterations:
            break
        with contextlib.nullcontext() if scaler is None else torch.cuda.amp.autocast():
            images, attribute_gt = data["image"].cuda(), data["attributes"].cuda()
            maskb = data["maskb"].cuda()
            attribute_pred = model(images, maskb)
            loss_cls = criterion(attribute_pred, attribute_gt.t())
            loss = loss_cls

        # Update the model and perform backward pass here
        # NOTE: Backward passes under autocast are not recommended
        # see https://web.archive.org/web/20230901200752/https://pytorch.org/docs/stable/notes/amp_examples.html#amp-examples
        if scaler is not None:
            scaler.scale(loss).backward()
            if i % args.grad_acc == 0 or i == args.num_iterations:
                scaler.step(optimizer)
                scaler.update()
                optimizer.zero_grad()
        else:
            loss.backward()
            if i % args.grad_acc == 0 or i == args.num_iterations:
                optimizer.step()
                optimizer.zero_grad()

        if scheduler is not None:
            scheduler.step()

        # Update values for each metric
        values = {
            "loss": loss.item(),
            "loss_cls": loss_cls.item(),
        }
        value_tracker.update(values)

        # Update the tqdm progress bar for iterations with the current values
        tqdm_bar.set_postfix(**values)
        tqdm_bar.update(1)
        values["iteration"] = i
        values["key"] = "train"
        logger.log(values)

        # Check if it's time for evaluation
        if i == args.num_iterations or (
            args.eval_interval > 0 and i % args.eval_interval == 0
        ):
            epoch = i / len(dataloader_train)
            model.eval()
            results = evaluate(
                model, dataloader_val, criterion=criterion, scaler=scaler
            )
            if args.use_eval_mode:
                model.train()
                model.seg_image_encoder.image_encoder.eval()
            else:
                model.train()
            # del results; torch.cuda.empty_cache() #if you want to save memory
            # # get eval metrics
            df_eval = pd.DataFrame([results["overall_metrics"]])
            df_eval = df_eval[["f1_macro", "pre_macro", "rec_macro", "acc"]]
            # df_print = 100 * df_eval.iloc[0]
            values_eval = df_eval.iloc[0].to_dict()

            # log and print
            values = value_tracker.get_averages()
            value_tracker.reset()
            values = {k + "_train": v for k, v in values.items()}
            values["loss_val"] = results["loss"]
            values.update(values_eval)
            # print
            formatted_values = []
            for col, value in values.items():
                if col.startswith("loss"):
                    formatted_value = f"{value:.5f}"
                else:
                    formatted_value = f"{value * 100:.2f}"
                formatted_values.append(f"{col}: {formatted_value}")
            print(", ".join([f"epoch: {epoch:.2f}"] + formatted_values))
            # log with other non-printed metadata
            values["iteration"] = i
            values["epoch"] = epoch
            values["lr"] = optimizer.param_groups[0]["lr"]
            values["key"] = "val"
            logger.log(values, force=True)
            # the below is for the best model selection, we intentionally use the negative loss
            # we copy because this will be kept inside logger, we do not want to put negative loss in the logger
            values_ = values.copy()
            values_["loss_val"] = -values_["loss_val"]
            current_val_metric = values_[args.eval_metric]
            current_val_metric += 1
            if current_val_metric > best_val_metric:
                if args.compile:
                    # use the original model for saving etc
                    model = model_nocompile
                best_val_metric = current_val_metric
                # https://discuss.pytorch.org/t/how-to-make-a-copy-of-a-gpu-model-on-the-cpu/90955/4
                # Save the model to memory from GPU
                model_data_in_memory = BytesIO()
                torch.save(model.state_dict(), model_data_in_memory, pickle_protocol=-1)
                model_data_in_memory.seek(0)
                best_iter = i
                best_epoch = epoch
                if args.compile:
                    model_nocompile = model  # keep it for saving weights etc
                    model = model_compiled
    tqdm_bar.close()

    if args.compile:
        # use the original model for saving etc
        model = model_nocompile
    # last model
    if args.savemodel:
        last_model_path = os.path.join(log_dir, "model_last.pth")
        other_info = {
            "backbone": args.backbone,
            "attribute_sizes": model.attribute_sizes,
        }
        utils_torch.save_checkpoint(
            last_model_path, model, key="model", other_info=other_info
        )
    last_model = model
    del model
    # best model
    if args.eval_interval > 0:
        print("best iter:", best_iter, "best epoch:", round(best_epoch, 2))
        model_state_dict_in_cpu = torch.load(model_data_in_memory, map_location="cpu")
        model_data_in_memory.close()
        # creat a new instance of a model
        best_model = copy.deepcopy(last_model)
        best_model.load_state_dict(model_state_dict_in_cpu)
        if args.savemodel:
            best_model_path = os.path.join(log_dir, "model_bestval.pth")
            other_info = {
                "backbone": args.backbone,
                "attribute_sizes": best_model.attribute_sizes,
            }
            utils_torch.save_checkpoint(
                best_model_path, best_model, key="model", other_info=other_info
            )

    print("Testing")
    df_eval_ = []
    for modelname in ["last", "bestval"]:
        # this part is a bit ugly...
        model_path_save = None
        if modelname == "bestval":
            if args.eval_interval < 0:
                continue
            model = best_model
            model_path_save = os.path.join(log_dir, f"model_{modelname}.pth")
        else:
            model = last_model
            model_path_save = os.path.join(log_dir, f"model_{modelname}.pth")
        model.cuda()
        for csv_path, image_dir in zip(args.test, args.image_dir_test):
            df_eval, metadata, metadata_json_path = predict_att.main(
                attribute=args.attribute,
                input_csv=csv_path,
                save_dir=log_dir,
                image_dir=image_dir,
                model=model,
                model_path_save=model_path_save,
                crop_size=args.image_crop,
            )
            if df_eval is None:
                continue
            df_eval.index = [Path(csv_path).stem]
            df_eval["model"] = modelname
            df_eval_.append(df_eval)

    if len(df_eval_) > 0:
        # don't print att pred results when doing cell type prediction, as they are confusing
        df_eval = pd.concat(df_eval_).reset_index()
        df_eval = df_eval.set_index(["model", "index"])
        print(df_eval.round(2))


if __name__ == "__main__":
    since = time.time()
    args = setup_args()
    main(args)
    time_elapsed = time.time() - since
    print("Elapsed Time {:.0f}m {:.0f}s".format(time_elapsed // 60, time_elapsed % 60))
