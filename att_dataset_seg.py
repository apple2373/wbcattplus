import os
import random
import torch
from torch.utils.data import Dataset
from torchvision.datasets.folder import default_loader
from torchvision import transforms
from torchvision.transforms.functional import crop, center_crop

class AttDatasetSeg(Dataset):
    # this dataset combines transofrm 
    def __init__(
        self,
        df,
        attribute_encoders,
        attribute_columns=None,
        image_dir="",
        image_key="path",
        to_tensor=True,
        imagenet_normalize=True,
        pflip=0.5,
        multiply=1,
        input_size=256,
        crop_size=224,
        random_crop=False,
        load_attribute=True,
        loader=default_loader,
    ):
        self.df = df
        self.image_dir = image_dir
        self.image_key = image_key
        self.multiply = multiply
        if attribute_columns is None:
            attribute_columns = list(attribute_encoders.keys())
        self.attribute_columns = attribute_columns
        self.attribute_encoders = attribute_encoders
        self.attribute_decoders = self.create_attribute_decoders(
            self.attribute_encoders
        )
        self.loader = loader  # Use default_loader from torchvision

        self.resize = transforms.Resize(input_size, interpolation=transforms.InterpolationMode.BILINEAR)
        self.resize_mask = transforms.Resize(input_size, interpolation=transforms.InterpolationMode.NEAREST_EXACT)

        self.to_tensor = transforms.ToTensor()
        self.normalize = transforms.Normalize(
            mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]
        )
        self.pflip = pflip
        self.horizontal_flip = transforms.functional.hflip
        self.vertical_flip = transforms.functional.vflip
        self.input_size = input_size
        self.crop_size = crop_size
        self.random_crop = random_crop
        self.load_attribute = load_attribute

        if imagenet_normalize:
            assert  to_tensor, "to_tensor must be True if imagenet_normalize is True"

    def __len__(self):
        return len(self.df) * self.multiply

    def create_attribute_encoders(self):
        attribute_encoders = {}
        for col in self.attribute_columns:
            attribute_encoders[col] = {
                value: idx for idx, value in enumerate(sorted(self.df[col].unique()))
            }
        return attribute_encoders

    def create_attribute_decoders(self, attribute_encoders):
        # Create reverse mapping for each dictionary
        attribute_decoders = {}
        for col, encoding in attribute_encoders.items():
            attribute_decoders[col] = {v: k for k, v in encoding.items()}
        return attribute_decoders

    def __getitem__(self, idx):
        idx = idx % len(self.df)

        image_path = os.path.join(self.image_dir, self.df.loc[idx, self.image_key])
        image = self.loader(image_path)
        mask_path = image_path.replace(".jpg", "_mask.png")
        mask = self.loader(mask_path)

        # Resize image and mask to input_size
        image = self.resize(image)
        mask = self.resize_mask(mask)
        
        if self.crop_size < self.input_size:
            if self.random_crop:
                i, j, h, w = transforms.RandomCrop.get_params(
                    image, output_size=(self.crop_size, self.crop_size)
                )
                image = crop(image, i, j, h, w)
                mask = crop(mask, i, j, h, w)
            else:
                image = center_crop(image, self.crop_size)
                mask = center_crop(mask, self.crop_size)
        elif self.crop_size == self.input_size:
            pass
        else:
            raise ValueError("crop_size must be less than or equal to input_size")

        if random.random() < self.pflip:
            image = self.horizontal_flip(image)
            mask = self.horizontal_flip(mask)

        if random.random() < self.pflip: 
            image = self.vertical_flip(image)
            mask = self.vertical_flip(mask)

        maskb = None
        if self.to_tensor:
            image = self.to_tensor(image)
            # https://pytorch.org/vision/stable/generated/torchvision.transforms.ToTensor.html
            # Because the input image is scaled to [0.0, 1.0], so we need to multiply 255
            mask = self.to_tensor(mask)  * 255
            mask = mask.long()
            mask = mask[0]  # remove channel dimension
            # this is to make binary mask per class, instead of standard semantic segmentation mask of class indices
            maskb = torch.stack(
                [mask == i for i in range(6)]
            )  # NOTE this 6 is hardcoded!!

        if self.normalize:
            image = self.normalize(image)

        sample = {
            "image": image,
            "mask": mask,
            "maskb": maskb,
            "img_path": image_path,
            "mask_path": mask_path,
            "idx": idx,
        }

        if not self.load_attribute:
            return sample

        attribute_values = [self.df.loc[idx, col] for col in self.attribute_columns]
        # Convert attribute values to indices then to tensors
        attributes = torch.tensor(
            [
                self.attribute_encoders[col][value]
                for col, value in zip(self.attribute_columns, attribute_values)
            ],
            dtype=torch.long,
        )
        sample["attributes"] = attributes
        sample["attribute_values"] = attribute_values

        return sample