# Soccana Project - Build and Training Guide

## 📋 Project Overview

This project trains a YOLOv8-Pose model for soccer field keypoint detection, enabling camera calibration and homography estimation for tactical analysis.

## 🏗️ Project Structure

```
soccana/
├── data/                    # Dataset (images, labels, config)
│   ├── images/              # SoccerNet calibration images
│   ├── labels/              # YOLO format labels
│   └── dataset.yaml         # Dataset configuration
├── engine/                  # Field model definitions
│   └── field_model.py       # Keypoint mappings
├── piplines/                # Processing pipelines
│   └── video_pipline.py     # Video processing
├── train.py                 # Training script
└── requirements.txt         # Dependencies
```

## 🚀 Step 1: Setup Environment

### Install Dependencies

```bash
cd /root/soccana
pip install -r requirements.txt
```

**Required packages:**
- `ultralytics` - YOLOv8 framework
- `opencv-python` - Image/video processing
- `numpy` - Numerical operations
- `shapely` - Geometric operations
- `tqdm` - Progress bars

### Verify Dataset

```bash
python data/verify_dataset.py
```

Expected output:
```
✅ Dataset is READY for training!
  train : 14513 images | 16463 labels ✅
  valid :  2796 images |  3212 labels ✅
  test  :  2719 images |  3141 labels ✅
```

## 🎯 Step 2: Training Configuration

### Current Training Settings (`train.py`)

```python
- Model: yolov8n-pose.pt (nano - fastest, smallest)
- Image Size: 960x960
- Epochs: 120
- Batch Size: 8
- Output Name: soccana_engine
```

### Model Options

You can change the model in `train.py`:
- `yolov8n-pose.pt` - Nano (fastest, smallest)
- `yolov8s-pose.pt` - Small (balanced)
- `yolov8m-pose.pt` - Medium (better accuracy)
- `yolov8l-pose.pt` - Large (high accuracy)
- `yolov8x-pose.pt` - Extra Large (best accuracy, slowest)

## 🏋️ Step 3: Start Training

### Basic Training

```bash
cd /root/soccana
python train.py
```

### Training with Custom Parameters

Edit `train.py` to customize:

```python
from ultralytics import YOLO

model = YOLO("yolov8n-pose.pt")  # Change model here

model.train(
    data="data/dataset.yaml",
    imgsz=960,              # Image size (640, 960, 1280)
    epochs=120,              # Number of epochs
    batch=8,                 # Batch size (adjust based on GPU memory)
    name="soccana_engine",   # Experiment name
    device=0,                # GPU device (0, 1, or 'cpu')
    patience=50,             # Early stopping patience
    save=True,               # Save checkpoints
    plots=True,              # Generate training plots
)
```

### Training Output

Training will create:
```
runs/pose/soccana_engine/
├── weights/
│   ├── best.pt          # Best model weights
│   └── last.pt          # Latest checkpoint
├── results.png          # Training curves
├── confusion_matrix.png # Confusion matrix
└── args.yaml            # Training arguments
```

## 📊 Step 4: Monitor Training

### View Training Progress

Training shows:
- Loss curves (box, pose, classification)
- Validation metrics (mAP, precision, recall)
- Keypoint accuracy
- Training time per epoch

### TensorBoard (Optional)

```bash
tensorboard --logdir runs/pose
```

## 🔧 Step 5: Advanced Training Options

### Multi-GPU Training

```python
model.train(
    data="data/dataset.yaml",
    device=[0, 1],  # Use multiple GPUs
    ...
)
```

### Resume Training

```python
model = YOLO("runs/pose/soccana_engine/weights/last.pt")
model.train(resume=True)
```

### Transfer Learning

```python
# Start from your own pretrained weights
model = YOLO("path/to/your/weights.pt")
model.train(data="data/dataset.yaml", epochs=50)
```

## 📈 Step 6: Evaluate Model

### Validation

After training, validation runs automatically. Check:
- `runs/pose/soccana_engine/results.png` - Training curves
- `runs/pose/soccana_engine/confusion_matrix.png` - Confusion matrix

### Manual Evaluation

```python
from ultralytics import YOLO

model = YOLO("runs/pose/soccana_engine/weights/best.pt")
results = model.val(data="data/dataset.yaml")
```

## 🎬 Step 7: Use Trained Model

### Inference on Images

```python
from ultralytics import YOLO

model = YOLO("runs/pose/soccana_engine/weights/best.pt")
results = model("path/to/image.jpg")
results[0].show()  # Display results
```

### Inference on Video

```python
from ultralytics import YOLO

model = YOLO("runs/pose/soccana_engine/weights/best.pt")
results = model("path/to/video.mp4")
results[0].save("output.mp4")
```

## ⚙️ Hardware Requirements

### Minimum
- GPU: 4GB VRAM (batch=4, imgsz=640)
- RAM: 8GB
- Storage: 10GB free

### Recommended
- GPU: 8GB+ VRAM (batch=8, imgsz=960)
- RAM: 16GB+
- Storage: 20GB+ free

### GPU Memory Tips

If you get CUDA out of memory:
- Reduce `batch` size (8 → 4 → 2)
- Reduce `imgsz` (960 → 640)
- Use smaller model (yolov8m → yolov8s → yolov8n)

## 🐛 Troubleshooting

### Dataset Not Found

```bash
# Verify dataset path
python data/verify_dataset.py

# Check dataset.yaml path is correct
cat data/dataset.yaml
```

### CUDA Out of Memory

```python
# Reduce batch size
batch=4  # or batch=2

# Reduce image size
imgsz=640  # instead of 960
```

### Training Too Slow

- Use smaller model (`yolov8n-pose.pt`)
- Reduce image size (`imgsz=640`)
- Reduce batch size
- Use GPU instead of CPU

## 📝 Quick Start Commands

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Verify dataset
python data/verify_dataset.py

# 3. Start training
python train.py

# 4. Monitor (in another terminal)
watch -n 1 ls -lh runs/pose/soccana_engine/weights/
```

## 🎯 Expected Training Time

- **yolov8n-pose**: ~2-4 hours (120 epochs, GPU)
- **yolov8s-pose**: ~4-6 hours
- **yolov8m-pose**: ~6-10 hours
- **yolov8l-pose**: ~10-15 hours
- **yolov8x-pose**: ~15-20 hours

*Times vary based on GPU and batch size*

## ✅ Success Indicators

Training is successful if you see:
- ✅ Loss decreasing over epochs
- ✅ Validation mAP increasing
- ✅ Keypoint accuracy improving
- ✅ No errors or crashes
- ✅ Best weights saved in `runs/pose/soccana_engine/weights/best.pt`

---

**Ready to train? Run: `python train.py`** 🚀⚽
