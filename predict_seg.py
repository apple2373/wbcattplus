import argparse
import os
import pandas as pd
import torch
import hashlib
from datetime import datetime

from tqdm import tqdm
import numpy as np
import shutil
from IPython.display import Markdown, display, HTML
from PIL import Image
from collections import OrderedDict
from matplotlib.colors import ListedColormap
from pathlib import Path
from torch import nn
from torch.utils.data import Dataset, DataLoader
from torch.utils.data import Dataset, DataLoader, Subset
from torchvision import transforms
from torchvision.datasets import ImageFolder
from torchvision.transforms import (
    RandomHorizontalFlip,
    RandomVerticalFlip,
    ToTensor,
    Normalize,
)
from tqdm.auto import tqdm
import collections
import copy
import cv2
import glob
import json
import math
import matplotlib.pyplot as plt
import matplotlib_inline.backend_inline
import numpy as np
import os
import pandas as pd
import re
import requests
import seaborn as sns
import sys
import time
import torch
import torch.nn.functional as F
import torchvision

# from my script
import main_seg
from utils import utils
from utils import utils_torch

def setup_args():
    parser = argparse.ArgumentParser(
        description="Just predict segmentation masks on images and save it."
    )
    parser.add_argument(
        "--log_path",
        type=str,
        required=True,
        help="Path to the pl training log",
    )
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
        "--save_dir",
        type=str,
        default="./results/seg",
        help="Where to save the predicted masks.",
    )
    parser.add_argument(
        "--nosave_prob", action="store_true", help="do not softmax probability maps"
    )
    parser.add_argument(
        "--nosave_img", action="store_true", help="do save resized images"
    )
    return parser.parse_args()


def main(args):
    # dataset
    df = pd.read_csv(args.input_csv)

    # setup a pretrained segmentation model
    # TODO: disable logger so that logdir won't be created
    logdir = Path(args.log_path)
    ckpt_path = list((logdir / "checkpoints").glob("*.ckpt"))[0]
    print(ckpt_path)
    ckpt = torch.load(ckpt_path)
    config = utils.load_yaml(logdir / "config.yaml")
    args_pl = [
        "fit",
        "--model.modelname",
        config["model"]["modelname"],
        "--model.config_url",
        config["model"]["config_url"],
        "--model.checkpoint_url",
        config["model"]["checkpoint_url"],
        "--model.upsample_in",
        config["model"]["upsample_in"],
        "--model.upsample_out",
        config["model"]["upsample_out"],
        "--model.align_corners",
        config["model"]["align_corners"],
        "--trainer.max_epochs",
        "0",
        "--trainer.num_sanity_val_steps",
        "0",
    ]
    args_pl = [str(arg) for arg in args_pl]  # some are Path objects or Booleans
    cli = main_seg.cli_main(args=args_pl)
    print(cli.model.load_state_dict(ckpt["state_dict"]))
    model = cli.model.model

    transform_test = transforms.Compose(
        [   
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]
            ),
        ]
    )

    model.eval()
    model.cuda()

    for i, row in tqdm(df.iterrows()):
        path = row["path"]
        path_mask = Path(path.replace(".jpg","_mask.png"))
        path_maskprob = Path(path.replace(".jpg","_maskprob.npz"))
        path_imsave = Path(args.save_dir) / path

        path = os.path.join(args.image_dir, path)
        # NOTE: this 256x256 is hardcoded
        x = Image.open(path).convert('RGB').resize((256,256))
        if not args.nosave_img:
            path_imsave.parent.mkdir(parents=True, exist_ok=True)
            x.save(path_imsave,quality = 95)
        x = transform_test(x).unsqueeze(0)

        with torch.no_grad():
            x = x.cuda()
            logits = model(x)
            probs = F.softmax(logits, dim=1)
            _, preds = torch.max(probs, dim=1)
            segprob = probs.squeeze().cpu().numpy()
            segmask = preds.squeeze().cpu().numpy().astype(np.uint8)

        # save
        path_mask = args.save_dir / path_mask
        path_maskprob = args.save_dir / path_maskprob
        path_mask.parent.mkdir(parents=True, exist_ok=True)
        path_maskprob.parent.mkdir(parents=True, exist_ok=True)
        if not args.nosave_prob:
            np.savez_compressed(path_maskprob, segprob)
        Image.fromarray(segmask).save(path_mask)

        # for loading
        # segprob = np.load(path_maskprob)["arr_0"]
        # segmask = np.array(Image.open(path_mask))

    # saving metadata for this end-to-end cbm prediction
    metadata = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "args": vars(args),
        "ckpt": str(ckpt_path),
        "ckpt_md5": hashlib.md5(open(ckpt_path, "rb").read()).hexdigest()
    }
    print(metadata)
    metadata_json_path = os.path.join(args.save_dir,f"segmetadata.json")
    utils.save_json(metadata, metadata_json_path)
    print(f"Saved metadata to {metadata_json_path}")

if __name__ == "__main__":
    args = setup_args()
    main(args)
