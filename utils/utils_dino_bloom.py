import torch
import torch.nn as nn
import torch.nn.functional as F
import os

# Constants
EMBED_SIZES = {
    "dinov2_vits14": 384,
    "dinov2_vitb14": 768,
    "dinov2_vitl14": 1024,
    "dinov2_vitg14": 1536,
}
WEIGHTS_PATH = {
    "dinov2_vits14": "./data/dinobloom/DinoBloom-S.pth",
    "dinov2_vitb14": "./data/dinobloom/DinoBloom-B.pth",
    "dinov2_vitl14": "./data/dinobloom/DinoBloom-L.pth",
    "dinov2_vitg14": "./data/dinobloom/DinoBloom-G.pth",
}

def get_dino_bloom(modelname,modelpath=None,imagenet=False):
    if modelpath is None:
        modelpath = WEIGHTS_PATH[modelname]
    """Loads the DinoBloom model."""
    model = torch.hub.load("facebookresearch/dinov2", modelname, pretrained=imagenet)
    if imagenet:
        print("Loaded imagenet weights")
        return model
    if not os.path.exists(modelpath):
        print(f"Model path {modelpath} does not exist. please download from https://zenodo.org/records/10908163/files/DinoBloom-S.pth ")
        raise ValueError(f"Model path {modelpath} does not exist.")
    print("Loading model from", modelpath)
    pretrained = torch.load(modelpath, map_location=torch.device("cpu"))
    new_state_dict = {
        key.replace("backbone.", ""): value
        for key, value in pretrained["teacher"].items()
        if "dino_head" not in key and "ibot_head" not in key
    }
    model.pos_embed = torch.nn.Parameter(
        torch.zeros(1, 257, EMBED_SIZES[modelname])
    )
    model.load_state_dict(new_state_dict, strict=True)
    return model

# model_path = "../data/dinobloom/DinoBloom-S.pth"
# model_name = "dinov2_vits14"
# feature_extractor = get_dino_bloom(modelname=model_name,modelpath=model_path)

# transform = transforms.Compose([
#     transforms.ToTensor(),
#     transforms.Normalize(mean=(0.485, 0.456, 0.406), std=(0.229, 0.224, 0.225)),
# ])

def get_resized_positional_embedding(model, new_size=(360, 360)):
    '''
    while the model *can* take larger image, it interpolates the pos encoding on the fly
    we want to make it more efficient by doing the interpolation only once 
    '''
    with torch.no_grad():
        x = torch.randn(1, 3, new_size[0] , new_size[1])
        B, nc, w, h = x.shape
        x = model.patch_embed(x)
        x = torch.cat((model.cls_token.expand(x.shape[0], -1, -1), x), dim=1)
        new_pos_embed = model.interpolate_pos_encoding(x, w, h)

    #-1 is just remove cls embed
    oldsize = (model.pos_embed.shape[1]-1)**0.5
    newsize = (new_pos_embed.shape[1]-1)**0.5
    print(f"Resized positional encoding from {oldsize}x{oldsize} tokens to {newsize}x{newsize} tokens.")
    return torch.nn.Parameter(new_pos_embed)


class ZeroPadToMultiple(nn.Module):
    def __init__(self, multiple):
        """
        Pads an input image so its height and width become multiples of `multiple`.
        
        Args:
            multiple (int): The value to which height and width should be multiples.
        """
        super().__init__()
        self.multiple = multiple

    def forward(self, x):
        _, _, h, w = x.shape
        pad_h = (self.multiple - h % self.multiple) % self.multiple
        pad_w = (self.multiple - w % self.multiple) % self.multiple

        # Padding (right & bottom only) 
        return F.pad(x, (0, pad_w, 0, pad_h), mode="constant", value=0)


class ViTSeg(nn.Module):
    # just trying to replicate https://dl.fbaipublicfiles.com/dinov2/dinov2_vits14/dinov2_vits14_voc2012_ms_config.py
    def __init__(self, backbone, in_channels=[384, 384, 384, 384], num_classes=21, input_size=(360, 360), in_factor=1, freeze_backbone=False):
        super(ViTSeg, self).__init__()
        self.backbone = backbone
        self.in_channels = in_channels
        self.in_factor = in_factor
        self.input_size = input_size

        if freeze_backbone:
            for param in self.backbone.parameters():
                param.requires_grad = False
            print("Backbone frozen.")

        self.upsample_in = nn.Identity()
        if in_factor != 1:
            self.upsample_in = nn.Upsample(scale_factor=in_factor, mode="bilinear", align_corners=True)
        upsample_out = self.backbone.patch_size // in_factor
        assert self.backbone.patch_size % in_factor == 0, "patchsize must be dividable by in_factor"
        self.upsample_out = nn.Upsample(scale_factor=upsample_out, mode="bicubic", align_corners=True)
        print(f"in_factor:{in_factor}, out_factor:{upsample_out}")

        # make pad layer
        patch_size = self.backbone.patch_size
        self.pad_layer = ZeroPadToMultiple(patch_size)
        x = torch.zeros(1, 3, input_size[0], input_size[1])
        x = self.upsample_in(x)
        x = self.pad_layer(x)

        print(f"input will be zero-padded from {input_size} to {tuple(x.shape[2:])}")

        # adjust positional embedding
        new_pos_embed = get_resized_positional_embedding(self.backbone, new_size=(x.size(2),x.size(3)))
        self.backbone.pos_embed = new_pos_embed

        self.norm = nn.SyncBatchNorm(sum(in_channels))  # Apply SyncBN to concatenated channels
        self.relu = nn.ReLU(inplace=True)  # Activation
        self.final_1x1conv = nn.Conv2d(sum(in_channels), num_classes, kernel_size=1)  # Final output layer
        
    def forward(self, x, get_feat=False):
        _, _, orig_h, orig_w = x.shape  # Store original input size
        h = self.get_feat(x)
        x = self.classifier(h)
        # Remove extra padding (right & bottom only)
        x = x[:, :, :orig_h, :orig_w]
        if get_feat:
            return {
                "output": x,
                "feat": h,
            }
        else:
            del h # do we need this explicitly to relase memory?!
            return x
    
    # divide into feat and classifier
    def get_feat(self, x):
        x = self.upsample_in(x)
        x = self.pad_layer(x)
        # https://github.com/facebookresearch/dinov2/blob/e1277af2ba9496fbadf7aec6eba56e8d882d1e35/dinov2/models/vision_transformer.py#L298
        x = self.backbone.get_intermediate_layers(x, n=len(self.in_channels), reshape=True) #NOTE n=len(self.in_channels)=4 means last 4 layers
        # in case i wonder their reshape order inside get_intermediate_layers https://github.com/facebookresearch/dinov2/issues/504
        x = torch.cat(x, dim=1)  # Concatenate along channel dimension
        x = self.norm(x)  # **Apply SyncBN to concatenated features**
        x = self.relu(x)  # ReLU activation
        return x

    def classifier(self, x):
        x = self.final_1x1conv(x)  # Final segmentation output
        x = self.upsample_out(x)
        return x

def get_seg_model(model_name = "bloom_dinov2_vits14", num_classes=6, input_size=(360, 360), in_factor=2, freeze_backbone=False, imagenet=False):
    assert model_name=="bloom_dinov2_vits14", "currently it's only for this model"
    backbone = get_dino_bloom(modelname="dinov2_vits14",imagenet=imagenet)
    model = ViTSeg(backbone, num_classes=num_classes, input_size=input_size, in_factor=in_factor, freeze_backbone=freeze_backbone)
    return model