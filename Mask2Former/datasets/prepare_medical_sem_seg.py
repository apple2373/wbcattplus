#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) Facebook, Inc. and its affiliates.
import os
from pathlib import Path

import numpy as np
import tqdm
from PIL import Image
import pandas as pd
import shutil

if __name__ == "__main__":
    dataset_dir = Path(os.getenv("DETECTRON2_DATASETS", "datasets")) / "pbcseg_final_v1"
    for name in ["train", "val", "test"]:
        csv_file = "datasets/wbcatt-main/submission/pbc_attr_v1_{}.csv".format(name) # get split list
        df = pd.read_csv(csv_file)
        name_list = df["img_name"].unique()

        annotation_dir = dataset_dir
        output_dir = dataset_dir / "annotations_detectron2" / name # get corresponding split annotation
        output_dir.mkdir(parents=True, exist_ok=True)
        for file in tqdm.tqdm(list(annotation_dir.iterdir())):
            if file.name[-4:] == ".png":
                axis_name, number_name, crop_name, mask_name = file.name.split('_')
                file_name = axis_name + "_" + number_name + ".jpg"
                if file_name in name_list:
                    output_file = output_dir / file.name
                    shutil.copy(file, output_file)
        print("finish {}".format(name))

        annotation_dir = dataset_dir / "images"
        output_dir = dataset_dir / "images_new" / name # get corresponding split image
        output_dir.mkdir(parents=True, exist_ok=True)
        for file in tqdm.tqdm(list(annotation_dir.iterdir())):
            axis_name, number_name, crop_name = file.name.split('_')
            file_name = axis_name + "_" + number_name + ".jpg"
            if file_name in name_list:
                output_file = output_dir / file.name
                shutil.copy(file, output_file)
        print("finish {}".format(name))