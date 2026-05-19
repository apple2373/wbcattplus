import os
import torch
from pathlib import Path
from jsonargparse import lazy_instance
from lightning.pytorch.cli import ArgsType, LightningCLI
from lightning.pytorch import LightningDataModule, LightningModule
from torch.utils.data import DataLoader, Dataset, IterableDataset, Subset
from torchvision import transforms
from torchmetrics import ConfusionMatrix, Accuracy
import torchvision
import numpy as np
from mmengine.utils.dl_utils.parrots_wrapper import SyncBatchNorm
import mmcv
import mmseg
from mmseg.apis import init_model
from mmengine.config import Config
from mmseg.registry import MODELS

# from PIL import Image
from torchvision.datasets.folder import default_loader
from torch import nn
from torchvision.datasets import ImageFolder
from torchvision.transforms import (
    RandomHorizontalFlip,
    RandomVerticalFlip,
    ToTensor,
    Normalize,
)
torch.set_float32_matmul_precision('medium')

# from torchmetrics.classification import MulticlassJaccardIndex
import torchmetrics
import torcheval
from lightning.pytorch.loggers import TensorBoardLogger
from torch import Tensor
import torch
import kornia as K
from kornia.contrib import Lambda
from typing import Any, Dict, Iterator, List, Optional, Tuple
from lightning.pytorch.utilities.types import STEP_OUTPUT
import pandas as pd
from collections import OrderedDict

# from pytorch_lightning.callbacks import EarlyStopping, ModelCheckpoint
from lightning.pytorch.callbacks import EarlyStopping, ModelCheckpoint
from lightning.pytorch.callbacks import LearningRateMonitor
from lightning.pytorch import Trainer, seed_everything
import yaml
from utils import utils, utils_torch

import random
from PIL import Image
from io import BytesIO
from torchvision import transforms

class JPEGCompressionTransform:
    def __init__(self, min_quality=70, max_quality=90):
        self.min_quality = min_quality
        self.max_quality = max_quality

    def __call__(self, img_pil):
        # Generate a random quality value within the specified range
        quality = random.randint(self.min_quality, self.max_quality)

        # Apply JPEG compression without saving to disk
        compressed_image_buffer = BytesIO()
        img_pil.save(compressed_image_buffer, format="JPEG", quality=quality)
        compressed_image_buffer.seek(0)  # Reset buffer position to the beginning

        # Decompress the JPEG image without saving to disk
        compressed_image = Image.open(compressed_image_buffer)

        return compressed_image

class SynchronizedRandomFlips(object):
    def __init__(self, p=0.5, apply_transforms=True, img_key="input", mask_key="mask", imgpath_key="path", center_crop=360):
        # NOTE: the center_crop of 360 is somehow hardcoded here
        self.p = p
        self.horizontal_flip = RandomHorizontalFlip(p=1)
        self.vertical_flip = RandomVerticalFlip(p=1)
        self.apply_transforms = apply_transforms
        self.img_key = img_key
        self.mask_key = mask_key
        self.imgpath_key = imgpath_key
        self.center_crop = center_crop
        if apply_transforms:
            self.to_tensor = ToTensor()
            self.normalize = Normalize(
                mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]
            )
            # self.random_planckian_jitter = K.augmentation.RandomPlanckianJitter()

    def __call__(self, sample):
        img, mask = sample[self.img_key], sample[self.mask_key]

        if torch.rand(1) < self.p:
            img = self.horizontal_flip(img)
            mask = self.horizontal_flip(mask)

        if torch.rand(1) < self.p:
            img = self.vertical_flip(img)
            mask = self.vertical_flip(mask)

        if self.apply_transforms:
            img = self.to_tensor(img)
            # img = self.random_planckian_jitter(img)[0]
            img = self.normalize(img)
            # https://pytorch.org/vision/stable/generated/torchvision.transforms.ToTensor.html
            # Because the input image is scaled to [0.0, 1.0], so we need to multiply 255
            mask = self.to_tensor(mask) * 255
            mask = mask.long()
            mask = mask[0]  # remove channel dimension

        if self.center_crop > 0:
            img = transforms.CenterCrop(self.center_crop)(img)
            mask = transforms.CenterCrop(self.center_crop)(mask)

        return {self.img_key: img, self.mask_key: mask, self.imgpath_key: sample[self.imgpath_key]}


class SemanticSegmentationDataset(Dataset):
    def __init__(self, dataframe, img_col, mask_col, transform=None, transform_imgonly = None):
        self.dataframe = dataframe
        self.img_col = img_col
        self.mask_col = mask_col
        self.transform = transform
        self.transform_imgonly = transform_imgonly

    def __len__(self):
        return len(self.dataframe)

    def __getitem__(self, idx):
        path = None
        if isinstance(self.dataframe, list):
            img = self.dataframe[idx][self.img_col]
            mask = self.dataframe[idx][self.mask_col]
            if "path" in self.dataframe[idx]:
                path = self.dataframe[idx]["path"]
        else:
            img = self.dataframe.iloc[idx][self.img_col]
            mask = self.dataframe.iloc[idx][self.mask_col]
            if "path" in self.dataframe.iloc[idx]:
                path = self.dataframe.iloc[idx]["path"]

        # Load the image and mask
        if isinstance(img, str):
            img = default_loader(img)
        if isinstance(mask, str):
            mask = default_loader(mask)

        if self.transform_imgonly:
            # data augmentation should be for training images only
            if self.dataframe[idx]["split"] == "train":
                img = self.transform_imgonly(img)

        sample = {"input": img, "mask": mask, "path": path}

        if self.transform:
            sample = self.transform(sample)

        return sample


class SegDataModule(LightningDataModule):
    def __init__(
        self,
        image_dir="./data/PBC/pbcseg_final_v1",
        dataset_csv="./dataset_txt/pbc_attr_v1_ccrop_all.csv",
        batch_size=2,
        workers=4,
        dataaug = 0,
    ):
        super().__init__()
        self.image_dir = image_dir
        self.df = pd.read_csv(dataset_csv)
        self.batch_size = batch_size
        self.workers = workers
        self.dslist = []
        self.split2ds = {}
        self.dataaug = dataaug # this is very heavy data agumentation (color jitter, gaussian blur, jpeg compression) for training stronger model.  not used in baselines.

    def setup(self, stage: str) -> None:
        # stage (can be 'fit', 'test', or 'predict') is a required argument for LightningDataModule
        # but we don't use it here.
        for i, row in self.df.iterrows():
            img_path = os.path.join(self.image_dir, row["path"])
            mask_path = img_path.replace(".jpg", "_mask.png")
            img = default_loader(img_path)
            mask = default_loader(mask_path)
            self.dslist.append({"input": img, "mask": mask, "path": img_path, "split": row["split"]})

        transform_imgonly = None
        if self.dataaug:
            transform_imgonly = transforms.Compose([
                transforms.RandomApply([transforms.ColorJitter(brightness=0.25,contrast=0.25,saturation=0.25,hue=0.25)], p=0.5),
                transforms.RandomApply([transforms.GaussianBlur(kernel_size=11)], p=0.5),
                transforms.RandomApply([JPEGCompressionTransform(10,50)], p=0.5),
            ])
        self.ds = SemanticSegmentationDataset(
            self.dslist, "input", "mask", transform=SynchronizedRandomFlips(), transform_imgonly=transform_imgonly
        )
        for split in ["train", "val", "test"]:
            indices = self.df.query(f"split == '{split}'").index
            self.split2ds[split] = Subset(self.ds, indices=indices)

    def setup_dataloader(self, key):
        return torch.utils.data.DataLoader(
            dataset=self.split2ds[key],
            batch_size=self.batch_size,
            shuffle=(key == "train"),
            num_workers=self.workers,
            pin_memory=True,
        )

    def train_dataloader(self):
        return self.setup_dataloader("train")

    def val_dataloader(self):
        return self.setup_dataloader("val")

    def test_dataloader(self):
        return self.setup_dataloader("test")

    def predict_dataloader(self) -> DataLoader:
        raise NotImplementedError
        

def setup_pytorch_model(name):
    # Load the pre-trained FCN-ResNet50 model
    if name == "resnet50fcn":
        model = torchvision.models.segmentation.fcn_resnet50(pretrained=True)
    elif name == "resnet101fcn":
        model = torchvision.models.segmentation.fcn_resnet101(pretrained=True)
    elif name == "resnet50deeplab":
        model = torchvision.models.segmentation.deeplabv3_resnet50(pretrained=True)
    elif name == "resnet101deeplab":
        model = torchvision.models.segmentation.deeplabv3_resnet101(pretrained=True)
    else:
        raise NotImplementedError
    in_channels = model.classifier[4].in_channels
    model.classifier[4] = torch.nn.Conv2d(in_channels, 6, kernel_size=1, stride=1)
    model.aux_classifier = nn.Identity()  # Disable the auxiliary classifier
    custom_model = nn.Sequential(
        OrderedDict(
            [
                ("fcn", model),
                (
                    "extract",
                    Lambda(lambda x: x["out"]),
                ),
            ]
        )
    )
    return custom_model


def setup_mmeseg(config_url, checkpoint_url=None, mmseg_filepath=None, num_classes=6, keep_data_prep=False):
    # mmseg_filepath = "/home/ssd_satoshi/projects/wbcas/mmsegmentation/"
    # config_url
    print("config_url", config_url)
    if mmseg_filepath is None:
        mmseg_filepath = mmseg.__file__ if hasattr(mmseg, "__file__") else None
        assert mmseg_filepath is not None, "mmseg filepath not found"
        assert mmseg_filepath.endswith("__init__.py")
        mmseg_filepath = mmseg_filepath.replace("__init__.py", ".mim/")
    config_file = mmseg_filepath + config_url.replace(
        "https://github.com/open-mmlab/mmsegmentation/blob/main/", ""
    )
    assert os.path.exists(config_file), "config file not found"
    print("config_file", config_file)

    # checkpoint_url
    checkpoint_file = None
    if checkpoint_url is not None:
        print("checkpoint_url", checkpoint_url)
        checkpoint_file = os.path.join(
            torch.hub.get_dir(), "checkpoints", Path(checkpoint_url).name
        )
        if not os.path.exists(checkpoint_file):
            torch.hub.load_state_dict_from_url(checkpoint_url)
        assert os.path.exists(checkpoint_file), "checkpoint file not found"
        print("checkpoint_file", checkpoint_file)

    # initialize pretrained model first
    model_pretrained = init_model(
        config=config_file, checkpoint=checkpoint_file, device="cpu"
    )

    # then make a new model with the same config but different number of classes
    cfg = Config.fromfile(config_file)
    cfg.model.decode_head.num_classes = num_classes
    model = MODELS.build(cfg.model)

    # copy pretrained weights
    pretrained_sd = model_pretrained.state_dict()
    model_sd = model.state_dict()
    pretrained_sd_new = {
        k: v
        for k, v in pretrained_sd.items()
        if k in model_sd and model_sd[k].size() == pretrained_sd[k].size()
    }
    msg = model.load_state_dict(pretrained_sd_new, strict=False)
    print(msg)

    del pretrained_sd, model_sd, pretrained_sd_new, model_pretrained

    if hasattr(model, "auxiliary_head"):
        # this one is for aux loss, but we don't use it. we define loss outside of the mode by ourself.
        del model.auxiliary_head

    if hasattr(model, "data_preprocessor"):
        # this one has mean/std normalization etc, but we do this by ourself
        del model.data_preprocessor

    return model


def setup_upsamples(model, upsample_in=False, upsample_out=False, align_corners=True):
    # upsample_in/upsample_out should be scaling factor (an positive integer) or False
    upsample_in = (
        nn.Upsample(
            scale_factor=upsample_in, mode="bilinear", align_corners=align_corners
        )
        if upsample_in
        else nn.Identity()
    )
    upsample_out = (
        nn.Upsample(
            scale_factor=upsample_out, mode="bilinear", align_corners=align_corners
        )
        if upsample_out
        else nn.Identity()
    )
    return nn.Sequential(
        OrderedDict(
            [
                ("upsample_in", upsample_in),
                ("model", model),
                ("upsample_out", upsample_out),
            ]
        )
    )


# class M2FAdapter(nn.Module):
#     def __init__(self, model, align_corners=True):
#         super().__init__()
#         self.model = model
#         self.align_corners = align_corners

#     def forward(self, x):
#         x = self.model(x,mode="predict")
#         x = torch.stack([x[i].seg_logits.data for i in range(len(x))])
#         return x


class PlModel(LightningModule):
    def __init__(
        self,
        modelname="mmseg",
        config_url="https://github.com/open-mmlab/mmsegmentation/blob/main/configs/deeplabv3plus/deeplabv3plus_r50-d8_4xb4-80k_ade20k-512x512.py",
        checkpoint_url="https://download.openmmlab.com/mmsegmentation/v0.5/deeplabv3plus/deeplabv3plus_r50-d8_512x512_80k_ade20k/deeplabv3plus_r50-d8_512x512_80k_ade20k_20200614_185028-bf1400d8.pth",
        upsample_in=False,
        upsample_out=4,
        align_corners=True,
        freezebn=True,
        learning_rate=0.0001,
        weight_decay=0.01,
        label_smoothing=0.1,
        num_classes=6,
    ):
        super().__init__()
        if modelname == "mmseg":
            model = setup_mmeseg(config_url, checkpoint_url, num_classes=num_classes)
            # mask2former did not work! 
            # see https://github.com/open-mmlab/mmsegmentation/issues/3105
            # if "configs/mask2former" in config_url:
            #     model = M2FAdapter(model, align_corners=align_corners)
            # else:
            #     model = setup_upsamples(model, upsample_in, upsample_out, align_corners)
            model = setup_upsamples(model, upsample_in, upsample_out, align_corners)
        else:
            model = setup_pytorch_model(modelname)
            assert upsample_in*upsample_out == False
        assert model(torch.randn(2, 3, 360, 360)).size() == (2, num_classes, 360, 360)
        self.model = model
        self.freezebn = freezebn
        self.learning_rate = learning_rate
        self.weight_decay = weight_decay
        self.criterion = nn.CrossEntropyLoss(label_smoothing=label_smoothing)
        self.confusion_matrix = ConfusionMatrix(
            num_classes=num_classes, task="multiclass"
        )

    def setup(self, stage: str):
        if self.global_rank == 0:
            gitstatus = utils.check_gitstatus()
            print("logdir", self.logger.log_dir)
            utils.save_json(
                gitstatus, os.path.join(self.logger.log_dir, "gitstatus.json")
            )

    def on_train_epoch_start(self):
        if self.freezebn:
            for m in self.model.modules():
                if isinstance(m, nn.BatchNorm2d) or isinstance(m, SyncBatchNorm):
                    m.eval()
                    for p in m.parameters():
                        p.requires_grad = False

    def training_step(self, batch, batch_idx):
        images, target = batch["input"], batch["mask"]
        # # The debug code to "visualize just before the net."
        # # this is to avoid "perhaps you forgot to flip your labels when you left-right flipped the image during data augmentation."
        # # see https://karpathy.github.io/2019/04/25/recipe/ and where the quotes are from.
        # from IPython import embed; embed()
        # torchvision.utils.save_image(utils_torch.denormalize(images), f"main_images_debug.png")
        # target = target.unsqueeze(1)  # (B, 1, H, W)
        # torchvision.utils.save_image(utils_torch.denormalize(target/6), f"img_debug_mask.png")
        # images_masked = (target==0)*images
        # torchvision.utils.save_image(utils_torch.denormalize(images_masked), f"img_debug_bg.png")
        output = self.model(images)
        loss = self.criterion(output, target)
        self.log("train_loss", loss, prog_bar=True, batch_size=images.size(0))
        return loss

    def eval_step(self, batch, batch_idx, prefix: str):
        images, masks = batch["input"], batch["mask"]
        outputs = self.model(images)
        loss = self.criterion(outputs, masks)
        self.log(f"{prefix}_loss", loss, prog_bar=True, sync_dist=True, batch_size=images.size(0))

        ## code for visualization
        # paths = batch['path']
        # preds = torch.argmax(output, dim=1).cpu().numpy()
        # masks = target.cpu().numpy()
        # rgbs = (utils_torch.denormalize(images.cpu()).numpy()*255).astype(np.uint8)
        # import matplotlib.pyplot as plt
        # plt.imshow(rgbs[0].transpose([1,2,0]))
        # plt.imshow(preds[0], alpha=0.5,vmin=0, vmax=5, interpolation='nearest')
        # plt.imshow(masks[0],vmin=0, vmax=5, interpolation='nearest')
        # plt.savefig("./results.jpg",dpi=400, bbox_inches='tight', pad_inches = 0)

        ## evaluation it tricky. mIOU seems to be global, not per image.
        # https://github.com/CSAILVision/semantic-segmentation-pytorch/issues/271
        # ious = torchmetrics.functional.classification.multiclass_jaccard_index(output, target, num_classes=6, average=None)
        # even for f1, what should i do wtih the class with no ground truth?
        # f1score = torchmetrics.functional.classification.multiclass_f1_score(
        #     outputs, masks, ignore_index=0, num_classes=6, average="macro"
        # )
        # self.log(f"{prefix}_f1", f1score, prog_bar=True, sync_dist=True)

        preds = torch.argmax(outputs, dim=1)
        self.confusion_matrix(preds, masks)

        return loss

    def validation_step(self, batch, batch_idx):
        return self.eval_step(batch, batch_idx, "val")

    def test_step(self, batch, batch_idx):
        return self.eval_step(batch, batch_idx, "test")

    def epoch_end(self, stage):
        # Compute the mIOU from the confusion matrix
        confusion_matrix = self.confusion_matrix.compute()
        iou_per_class = torch.diag(confusion_matrix) / (
            confusion_matrix.sum(dim=1)
            + confusion_matrix.sum(dim=0)
            - torch.diag(confusion_matrix)
        )
        miou = iou_per_class[1:].mean()  # remove background class for mIOU
        acc = (
            torch.diag(confusion_matrix).sum() / confusion_matrix.sum()
        )  # accuracy does include background class
        self.log(f"{stage}_acc", acc, prog_bar=True, logger=True, sync_dist=True)

        self.log(f"{stage}_miou", miou, prog_bar=True, logger=True, sync_dist=True)
        for i, class_iou in enumerate(iou_per_class):
            self.log(
                f"{stage}_iou_class_{i}",
                class_iou,
                prog_bar=True,
                logger=True,
                sync_dist=True,
            )

        self.confusion_matrix.reset()

    def on_validation_epoch_end(self):
        self.epoch_end("val")

    def on_test_epoch_end(self):
        self.epoch_end("test")

    def configure_optimizers(self):
        params = list(filter(lambda p: p.requires_grad, self.model.parameters()))
        return torch.optim.AdamW(
            params, lr=self.learning_rate, weight_decay=self.weight_decay
        )


class MyLightningCLI(LightningCLI):
    def add_arguments_to_parser(self, parser):
        parser.add_lightning_class_args(ModelCheckpoint, "checkpoint")
        parser.set_defaults(
            {
                "checkpoint.monitor": "val_miou",
                "checkpoint.mode": "max",
                "checkpoint.filename": "{epoch}-{val_loss:.2f}-{val_miou:.2f}",
            }
        )
        parser.add_lightning_class_args(LearningRateMonitor, "lr_monitor")
        parser.set_defaults(
            {
                "lr_monitor.logging_interval": "epoch",
            }
        )

    def before_instantiate_classes(self):
        print(self.config)


def cli_main(args: ArgsType = None):
    cli = MyLightningCLI(
        args=args,
        model_class=PlModel,
        trainer_defaults={
            "max_epochs": 30,
            "deterministic": "warn",
            "accelerator": "gpu",
            "devices": 1,
            "logger": {
                "class_path": "lightning.pytorch.loggers.TensorBoardLogger",
                "init_args": {"save_dir": "experiments", "name": "default"},
            },
        },
        save_config_kwargs={"overwrite": True},
        datamodule_class=SegDataModule,
        seed_everything_default=0,
        # note: this will call seed_everything(seed_everything_default, workers=True)
        # https://github.com/Lightning-AI/lightning/blob/1fcb4ae6376bdfc54ccfb7fbb35874cbc02264c6/src/lightning/pytorch/cli.py#L693-L706
    )
    return cli


if __name__ == "__main__":
    cli_main()
    # note: it is good practice to implement the CLI in a function and call it in the main if block
