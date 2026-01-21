# Dataset Directory

This directory contains the organized SoccerNet Keypoint Detection dataset for YOLOv8-Pose training.

## Directory Structure

```
data/
├── dataset.yaml          # YOLO dataset configuration
├── images/                # Image files (JPG/PNG)
│   ├── train/            # Training images
│   ├── valid/            # Validation images
│   └── test/             # Test images
└── labels/               # YOLO format label files (.txt)
    ├── train/            # Training labels
    ├── valid/            # Validation labels
    └── test/             # Test labels
```

## Current Status

✅ **Labels**: Ready (16,463 train, 3,212 valid, 3,141 test)  
⚠️ **Images**: Need to be downloaded from SoccerNet Calibration Dataset

## Dataset Configuration

- **Classes**: 1 (pitch)
- **Keypoints**: 29 field keypoints per image
- **Format**: YOLOv8-Pose compatible
- **Coordinate System**: Normalized (0-1 range)

## Getting Started

### 1. Verify Current Setup

```bash
cd /root/soccana_keypoint/Soccana_Keypoint_detection_v1
python data/verify_dataset.py
```

This will check:
- Directory structure
- Label files
- Image files
- Dataset configuration

### 2. Download Images

You need to download the SoccerNet Calibration Dataset images:

**Option A: Official SoccerNet Download**
1. Visit: https://www.soccer-net.org/data
2. Download the Calibration Dataset
3. Extract images

**Option B: Using Provided Script**
```bash
# Check if download script exists
python download_dataset.py
```

### 3. Organize Images

Once you have images, organize them:

```bash
# Dry run (see what would happen)
python data/organize_images.py --source /path/to/soccernet/images

# Actually copy images
python data/organize_images.py --source /path/to/soccernet/images --execute

# Or create symlinks (if images are elsewhere)
python data/organize_images.py --symlink --source /path/to/images
```

### 4. Verify Complete Dataset

```bash
python data/verify_dataset.py
```

You should see:
- ✅ All directories exist
- ✅ Image counts match label counts
- ✅ Dataset is READY for training

## Label Format

Each `.txt` file contains one line with:
```
<class> <center_x> <center_y> <width> <height> <kp1_x> <kp1_y> <kp1_vis> ... <kp29_x> <kp29_y> <kp29_vis>
```

- **Class**: 0 (pitch)
- **Bounding Box**: Normalized center coordinates and dimensions
- **Keypoints**: 29 keypoints, each with (x, y, visibility)
  - Visibility: `2` = visible, `0` = not visible

## Image Naming

Images should be named to match labels:
- Label: `00000.txt` → Image: `00000.jpg`
- Label: `01244.txt` → Image: `01244.jpg`
- etc.

## Training

Once images are in place, you can train:

```python
from ultralytics import YOLO

model = YOLO('yolov8n-pose.pt')
model.train(
    data='data/dataset.yaml',
    epochs=100,
    imgsz=640,
    batch=16,
    name='soccernet_keypoints'
)
```

## Keypoint Definitions

The 29 keypoints represent:
- **4**: Field boundaries (corners)
- **8**: Penalty areas (big rectangles)
- **8**: Goal areas (small rectangles)
- **6**: Center line and circle
- **2**: Semicircles
- **1**: Field center

See `data_raw/README.md` for detailed keypoint descriptions.

## Troubleshooting

### Images Missing
- Run `python data/verify_dataset.py` to see what's missing
- Use `python data/organize_images.py` to organize downloaded images

### Label Format Issues
- Labels should have 92 values (1 class + 4 bbox + 29*3 keypoints)
- Check a sample: `head -1 data/labels/train/00000.txt`

### Path Issues
- Ensure `dataset.yaml` uses relative paths: `images/train` not `/absolute/path`
- Run scripts from the project root directory

## Files

- `dataset.yaml`: YOLO configuration file
- `verify_dataset.py`: Dataset verification script
- `organize_images.py`: Image organization helper
- `README.md`: This file
