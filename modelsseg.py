import torch
import torch.nn as nn
import torch.nn.functional as F
import torchvision

class SegBasedAggLayer(nn.Module):
    def __init__(
        self,
        image_encoder,
        agg="ave",
        n_class_seg=6,
    ):
        super().__init__()
        self.agg = agg
        self.n_class_seg = n_class_seg
        if self.agg[-1] == "+":
            self.also_whole_img = True
            self.agg = self.agg[:-1]
        else:
            self.also_whole_img = False
        if self.agg == "no":
            pass
        elif self.agg == "concat":
            pass
        elif self.agg == "max":
            pass
        elif self.agg == "ave":
            pass
        elif self.agg == "wave":
            self.weight_ave = nn.Parameter(
                torch.ones(n_class_seg) / n_class_seg
            )  # initialize with simple ave
        elif self.agg == "sa_plain" or self.agg == "sa_plain_ln":
            with torch.no_grad():
                n_embd = image_encoder(torch.randn(1, 3, 224, 224)).shape[1]
            self.target_token = nn.Embedding(1, n_embd)
            # simialr to <cls> token in Transformer classifier.
            # use it as self.target_token.weight[0] to get the target token embedding
            # scaled dot product attention
            # this is basically taking average with image-dependent weight
            self.key = nn.Linear(n_embd, n_embd, bias=False)
            # query is just the target token
            # values are just image_eoncoder representation.
            if self.agg == "sa_plain_ln":
                self.ln_f = nn.LayerNorm(n_embd)

        self.apply(self._init_weights)
        self.image_encoder = image_encoder  # put this after self.apply(self._init_weights) to avoid re-initialization
        # NOTE: important to do this *after* the self.apply(self._init_weights). otherwise pretrained image_encoder weights will be re-initialized

    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
            if module.bias is not None:
                torch.nn.init.zeros_(module.bias)
        elif isinstance(module, nn.Embedding):
            torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)

    def forward(self, img, segmaskb, targets=None):
        # img (B, 3, H, W): Input RGB image
        # segmaskb (B, T, H, W): Binary segmentation masks. # T is the number of segmentation classes
        # T = 6 in this case

        # # for debug
        # from utils import utils_torch
        # torchvision.utils.save_image(utils_torch.denormalize(img), f"img_debug.png")

        if self.agg == "no":
            # no segmentation based encoding, but just use the image encoder on the whole image
            return self.image_encoder(img)

        x = []
        if self.also_whole_img:
            # include the whole image feat
            x.append(self.image_encoder(img))
        # segmentation based image eoncoding
        # extract features from the masked images corresponding to each segmentation class
        for i in range(6):
            mask_i = segmaskb[:, i, :, :].unsqueeze(1)  # (B, 1, H, W)
            # x is (B, 3, H, W) so channel dim will be broadcasted
            x_masked_i = img * mask_i  # (B, 3, H, W)
            # # for debug
            # # the below is to check if masking is correct by visualizing
            # torchvision.utils.save_image(utils_torch.denormalize(x_masked_i), f"img{i}_debug.png")
            feat_maski = self.image_encoder(x_masked_i)  # (B, 2048)
            x.append(feat_maski)
        x = torch.stack(x, dim=1)  # (B, T, 2048)

        # aggregation
        if self.agg == "concat":
            x = x.flatten(start_dim=1)  # (B, T*2048)
        elif self.agg == "max":
            x = x.max(dim=1)[0]  # (B, 2048)
        elif self.agg == "ave":
            x = x.mean(dim=1)  # (B, 2048)
        elif self.agg == "wave":
            w = self.weight_ave
            w = F.relu(w)  # make sure all the weights are positive
            w = w / w.sum()  # normalize
            # w = F.softmax(w, dim=0) # or this normalize may work
            x = (x * w.view(1, -1, 1)).sum(dim=1)
        elif self.agg == "sa_plain" or self.agg == "sa_plain_ln":
            # scaled dot product attention or source-to-target attention.
            # see https://deeplearning.hatenablog.com/entry/transformer
            # specifically, https://cdn-ak.f.st-hatena.com/images/fotolife/R/Ryobot/20171221/20171221164314.png
            # u is the target_token, and x is the source
            target_token = (
                self.target_token.weight[0].unsqueeze(0).unsqueeze(1)
            )  # (1, 1, 2048)
            q = target_token.expand(x.size(0), 1, x.size(2))  # (B, 1, 2048)
            k = self.key(x)  # (B, T, 2048)
            v = x  # (B, T, 2048)
            x = torch.nn.functional.scaled_dot_product_attention(
                q, k, v, attn_mask=None, dropout_p=0, is_causal=False
            ) # (B, 1, 2048)
            x = x.squeeze(1)  # (B, 2048)
            if self.agg == "sa_plain_ln":
                x = self.ln_f(x)
        return x

class AttributePredictorSeg(nn.Module):
    def __init__(self, attribute_sizes, image_encoder_output_dim, seg_image_encoder):
        super().__init__()
        self.seg_image_encoder = seg_image_encoder
        self.attribute_sizes = attribute_sizes
        # predict all of the attribtues as a single linear layer, and then split later.
        self.attribute_predictors = nn.Linear(
            image_encoder_output_dim, sum(attribute_sizes)
        )
        # nn.init.kaiming_normal_(self.attribute_predictors.weight, nonlinearity='relu')
        nn.init.normal_(self.attribute_predictors.weight, mean=0.0, std=0.02)
        nn.init.zeros_(self.attribute_predictors.bias)

    def predict_from_features(self, x):
        outputs = self.attribute_predictors(x)
        outputs = list(torch.split(outputs, self.attribute_sizes, dim=1))
        return outputs

    def extract_features(self, x, segmaskb):
        x = self.seg_image_encoder(x, segmaskb)
        x = x.view(x.size(0), -1)  # Flatten the image features
        return x

    def forward(self, x, segmaskb, apply_softmax=False):
        # x is (B, 3, H, W) RGB image
        # segmaskb is (B, T, H, W) binary segmentation masks, T is the number of segmentation classes
        x = self.extract_features(x, segmaskb)
        outputs = self.predict_from_features(x)
        if apply_softmax:
            outputs = [F.softmax(output, dim=1) for output in outputs]
        return outputs
