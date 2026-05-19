import argparse
import os
import pandas as pd
import torch
import torchvision
import hashlib
import json
from utils import utils
from utils import utils_torch
from utils.utils_torch import get_transforms
from evaluation_loop import evaluate, predict
from datetime import datetime
import copy
from pathlib import Path
from att_dataset_seg import AttDatasetSeg
from modelsseg import AttributePredictorSeg, SegBasedAggLayer

def setup_args():
    parser = argparse.ArgumentParser(description="WBC Attribute Prediction")
    parser.add_argument(
        "--attribute",
        type=str,
        default="./dataset_txt/attribute.yml",
        help="attribute yaml file that defines the attribute names and possible values",
    )
    parser.add_argument(
        "--model_path",
        type=str,
        required=True,
        help="Path to the trained model weight file",
    )
    parser.add_argument("--batch_size", type=int, default=128, help="batch size")
    parser.add_argument(
        "--input_csv",
        type=str,
        required=True,
        help="Path to the input CSV file containing image paths for prediction",
    )
    parser.add_argument(
        "--image_col",
        type=str,
        default="path",
        help="Column name for image path in the CSV file",
    )
    parser.add_argument(
        "--image_dir",
        type=str,
        default="",
        help="Root directory containing image files",
    )
    parser.add_argument(
        "--label_col",
        type=str,
        default=None,
        help="Column name for labels (not attributes) in the CSV file, optional",
    )
    parser.add_argument(
        "--append_gt_label",
        action="store_true",
        help="save the ground truth label in the output CSV file",
    )
    parser.add_argument(
        "--save_dir",
        type=str,
        required=False,
        help="Directory to save the predicted attribute CSV files. If not specified, saved in the same directory as --model_path.",
    )
    parser.add_argument(
        "--accimage", action="store_true", help="use accimage for image loading"
    )
    parser.add_argument(
        "--float32_precision",
        type=str,
        default="highest",
        choices=["highest", "high", "medium"],
        help="value for torch.set_float32_matmul_precision()",
    )
    return parser.parse_args()


def main(
    attribute,
    input_csv,
    save_dir,
    image_dir,
    image_col="path",
    label_col=None,
    model_path=None,
    model=None,
    model_path_save=None,
    batch_size=128,
    print_per_att_metrics=False,
    no_save=False,
    no_test=False,
    append_gt_label=False,
    crop_size=224,
):
    print("--------------------")
    # `model_path_save` is just to save the string. this is for the case when model is nn.Module object but still want to save path
    direct_model_flag = None
    if model_path is not None:
        # I have to be able to resume the checkpoint of AttributePredictorSeg and SegBasedAggLayer
        # just modify below but have to get the tr_num_head etc from the ckpt
        assert model is None, "Only one of model or model_path can be specified"
        model_path_save = model_path
        direct_model_flag = False
        # Load model from model_path
        ckpt = torch.load(model_path, map_location="cpu")
        # backbone = ckpt["backbone"] if "backbone" in ckpt else "convnext_tiny"

        args_path = Path(model_path).parent / "args.json"
        assert args_path.exists(), f"args.json not found in {args_path}"
        with open(args_path, "r") as f:
            args = argparse.Namespace(**json.load(f))
        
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

        attribute_sizes = ckpt["attribute_sizes"] if "attribute_sizes" in ckpt else None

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
        model.load_state_dict(ckpt["model"])
    else:
        assert model is not None, "Only one of model or model_path can be specified"
        direct_model_flag = True

    model.eval()
    model.cuda()

    # Load attribute YAML file
    attribute_dict = utils.load_yaml(attribute)

    # Check if all attribute columns exist in the input CSV
    df = pd.read_csv(input_csv)
    assert "path" in df.columns, "Input CSV must contain a 'path' column"
    all_attributes = set(attribute_dict.keys())

    attribute_annotation_flag = all_attributes.issubset(set(df.columns)) #True if all attributes are in the input csv otherwise False
    no_test = not attribute_annotation_flag
    dataset_input = AttDatasetSeg(
        df,
        attribute_encoders=attribute_dict,
        image_dir=image_dir,
        pflip=0,
        crop_size=crop_size,
        random_crop=False,
        load_attribute=attribute_annotation_flag,
    )

    # Prepare dataset and dataloader
    dataloader_input = torch.utils.data.DataLoader(
        dataset_input, batch_size=batch_size, shuffle=False, num_workers=8
    )

    # Perform inference and evaluation
    overall_metrics = None
    per_attribute_metrics = None
    if no_test:
        results = predict(model, dataloader_input, attribute_dict)
    else:
        true_label_key_save = None
        if append_gt_label:
            true_label_key_save = "label"
        results = evaluate(
            model,
            dataloader_input,
            true_label_key=label_col,
            true_label_key_save=true_label_key_save,
        )
        overall_metrics = results["overall_metrics"]
        per_attribute_metrics = results["per_attribute_metrics"]

    # Ensure the save directory exists
    if save_dir is not None:
        save_directory = save_dir
        if not os.path.exists(save_directory):
            os.makedirs(save_directory)
            print(f"Created directory: {save_directory}")
    else:
        save_directory = os.path.dirname(model_path)
        print(
            f"Save directory not specified. Saving in the same directory as model_path: {save_directory}"
        )

    # Create DataFrames for predictions and probabilities
    df_pred_value = results["df_pred_value"]
    df_pred_prob = results["df_pred_prob"]

    # Save predicted attributes as CSV files with unique file names
    input_filename = os.path.splitext(os.path.basename(input_csv))[0]
    pred_value_csv_path = utils.get_unique_file_path(
        os.path.join(save_directory, f"{input_filename}-attpred.csv")
    )
    pred_prob_csv_path = utils.get_unique_file_path(
        os.path.join(save_directory, f"{input_filename}-attpred_binarized.csv")
    )
    if not no_save:
        df_pred_value.to_csv(pred_value_csv_path, index=False)
        df_pred_prob.to_csv(pred_prob_csv_path, index=False)

    # Save metadata JSON file with unique file name
    input_csv_md5 = hashlib.md5(open(input_csv, "rb").read()).hexdigest()
    pred_value_md5 = (
        hashlib.md5(open(pred_value_csv_path, "rb").read()).hexdigest()
        if not no_save
        else None
    )
    pred_prob_md5 = (
        hashlib.md5(open(pred_prob_csv_path, "rb").read()).hexdigest()
        if not no_save
        else None
    )
    model_md5 = None
    if model_path is not None or model_path_save is not None:
        if os.path.exists(model_path_save):
            model_md5 = hashlib.md5(open(model_path_save, "rb").read()).hexdigest()

    metadata = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "input_csv_path": input_csv,
        "input_csv_md5": input_csv_md5,
        "pred_value_csv_path": pred_value_csv_path,
        "pred_value_csv_md5": pred_value_md5,
        "pred_prob_csv_path": pred_prob_csv_path,
        "pred_prob_csv_md5": pred_prob_md5,
        "model_path": model_path_save,
        "model_md5": model_md5,
        "direct_model_flag": direct_model_flag,
        "overall_metrics": overall_metrics,
        "per_attribute_metrics": per_attribute_metrics,
        "attribute_dict": attribute_dict,
    }

    metadata_json_path = utils.get_unique_file_path(
        os.path.join(save_directory, f"{input_filename}-attpred-metadata.json")
    )
    if not no_save:
        utils.save_json(metadata, metadata_json_path)

    metadata_ = copy.deepcopy(metadata)
    del metadata_["overall_metrics"]
    del metadata_["per_attribute_metrics"]
    del metadata_["attribute_dict"]
    print(metadata_)
    print(f"Saved metadata to {metadata_json_path}")
    if no_test:
        print("No attribute evaluation")
        return None, metadata, metadata_json_path
    print("input csv path: ", input_csv)
    per_attribute_metrics["average"] = overall_metrics
    df_print = (
        100
        * pd.DataFrame.from_dict(per_attribute_metrics).T[
            ["f1_macro", "pre_macro", "rec_macro", "acc"]
        ]
    )
    if not print_per_att_metrics:
        df_print = df_print.iloc[[-1]]
    print(df_print.round(2))
    return df_print, metadata, metadata_json_path


if __name__ == "__main__":
    args = setup_args()
    if args.accimage:
        torchvision.set_image_backend("accimage")
    torch.set_float32_matmul_precision(args.float32_precision)
    main(
        attribute=args.attribute,
        input_csv=args.input_csv,
        save_dir=args.save_dir,
        image_dir=args.image_dir,
        image_col=args.image_col,
        label_col=args.label_col,
        model_path=args.model_path,
        batch_size=args.batch_size,
        print_per_att_metrics=True,
        append_gt_label=args.append_gt_label,
    )
