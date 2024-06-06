## Prepare Dataset


Get detectron2 format dataset

```bash
python datasets/prepare_medical_sem_seg.py
```



## Train the model

Download pre-trained mask2former model on ADE20k from [here](https://dl.fbaipublicfiles.com/maskformer/mask2former/ade20k/semantic/maskformer2_swin_tiny_bs16_160k/model_final_5274a6.pkl)

```bash
python train_net.py --config-file configs/ade20k/semantic-segmentation/swin/maskformer2_swin_tiny_bs16_160k.yaml --num-gpus 4 MODEL.WEIGHTS model_final_5274a6.pkl
```

