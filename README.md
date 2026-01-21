# Soccana - Soccer Field Keypoint Detection

YOLOv8-Pose model for soccer field keypoint detection, enabling camera calibration and homography estimation for tactical analysis.

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd soccana
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Download Dataset

The dataset is too large for GitHub. Download it using:

```bash
# Option 1: Download from SoccerNet (recommended)
python -c "from SoccerNet.Downloader import SoccerNetDownloader; d = SoccerNetDownloader(LocalDirectory='./SoccerNet'); d.downloadDataTask(task='calibration', split=['train', 'valid', 'test'])"

# Option 2: Use the download script
python download_calibration_data.py
```

Then organize images:
```bash
python data/organize_images.py --source <downloaded_image_dir> --execute
```

### 4. Verify Dataset

```bash
python data/verify_dataset.py
```

### 5. Train Model

```bash
python train.py
```

## 📁 Project Structure

```
soccana/
├── data/                    # Dataset directory
│   ├── images/              # SoccerNet images (download separately)
│   ├── labels/              # YOLO labels (download separately)
│   ├── dataset.yaml         # Dataset configuration
│   └── verify_dataset.py    # Dataset verification script
├── engine/                  # Field model and geometry
│   ├── field_model.py       # Keypoint mappings
│   ├── detector.py          # Detection logic
│   └── geometry.py          # Geometric operations
├── piplines/                # Processing pipelines
│   ├── image_pipline.py     # Image processing
│   └── video_pipline.py     # Video processing
├── train.py                 # Training script
├── requirements.txt         # Python dependencies
└── BUILD_AND_TRAIN.md      # Detailed training guide
```

## 📊 Dataset

- **Source**: SoccerNet Calibration Dataset
- **Images**: ~20,000 soccer field images
- **Keypoints**: 29 field keypoints per image
- **Format**: YOLOv8-Pose compatible

## 🎯 Training

See [BUILD_AND_TRAIN.md](BUILD_AND_TRAIN.md) for detailed training instructions.

## 📝 Requirements

- Python 3.8+
- CUDA-capable GPU (recommended)
- 10GB+ free disk space

## 📄 License

[Add your license here]

## 🤝 Contributing

[Add contribution guidelines]
