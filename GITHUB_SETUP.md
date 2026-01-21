# GitHub Setup Guide

## 📤 Pushing to GitHub

### Step 1: Initialize Git Repository

```bash
cd /root/soccana
git init
```

### Step 2: Add Remote Repository

```bash
# Create a new repository on GitHub first, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Or if using SSH:
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
```

### Step 3: Stage Files

```bash
# Check what will be committed (should NOT include data/images or data/labels)
git status

# Add all files (gitignore will exclude large files)
git add .
```

### Step 4: Verify What's Being Committed

```bash
# Check what files are staged
git status

# Should see:
# ✅ All .py files
# ✅ requirements.txt
# ✅ dataset.yaml
# ✅ README.md, BUILD_AND_TRAIN.md
# ✅ .gitignore
# ❌ NO data/images/*.jpg files
# ❌ NO data/labels/*.txt files
# ❌ NO large binary files
```

### Step 5: Commit

```bash
git commit -m "Initial commit: Soccana keypoint detection project"
```

### Step 6: Push to GitHub

```bash
# First time - set upstream
git branch -M main
git push -u origin main

# Future pushes
git push
```

## 📥 Setting Up on Another Device

### Step 1: Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Download Dataset

The dataset is NOT in the repository (too large). You need to download it:

**Option A: Download from SoccerNet**

```bash
pip install SoccerNet
python -c "from SoccerNet.Downloader import SoccerNetDownloader; d = SoccerNetDownloader(LocalDirectory='./SoccerNet'); d.downloadDataTask(task='calibration', split=['train', 'valid', 'test'])"
```

Then extract and organize:
```bash
# Extract zips
unzip SoccerNet/calibration/train.zip -d SoccerNet/calibration/
unzip SoccerNet/calibration/valid.zip -d SoccerNet/calibration/
unzip SoccerNet/calibration/test.zip -d SoccerNet/calibration/

# Organize images
python data/organize_images.py --source SoccerNet/calibration --execute
```

**Option B: Download from Original Source**

If you have access to the original dataset location, copy it:
```bash
# Copy images and labels from original source
cp -r /path/to/original/data/images data/
cp -r /path/to/original/data/labels data/
```

### Step 4: Verify Dataset

```bash
python data/verify_dataset.py
```

### Step 5: Train

```bash
python train.py
```

## 🔄 Updating Repository

### When to Commit

✅ **DO Commit:**
- Code changes (.py files)
- Configuration changes (dataset.yaml, train.py)
- Documentation updates
- New scripts

❌ **DON'T Commit:**
- Dataset images (too large)
- Trained model weights (.pt files)
- Training outputs (runs/ directory)
- Virtual environment files

### Update Workflow

```bash
# 1. Make changes
# 2. Check what changed
git status

# 3. Stage changes
git add .

# 4. Commit
git commit -m "Description of changes"

# 5. Push
git push
```

## 📦 What's Included in Repository

✅ **Included:**
- All Python source code
- Configuration files (dataset.yaml, train.py)
- Documentation (README.md, BUILD_AND_TRAIN.md)
- Requirements (requirements.txt)
- Dataset structure (empty directories with .gitkeep)

❌ **Excluded (via .gitignore):**
- Dataset images (~3GB)
- Dataset labels (~100MB)
- Trained models (.pt files)
- Training outputs (runs/)
- Virtual environment
- Cache files

## 🎯 Quick Checklist

Before pushing:
- [ ] Created .gitignore
- [ ] Verified no large files in staging (git status)
- [ ] Created README.md
- [ ] Committed all code files
- [ ] Pushed to GitHub

On new device:
- [ ] Cloned repository
- [ ] Installed dependencies
- [ ] Downloaded dataset separately
- [ ] Verified dataset
- [ ] Ready to train

## 💡 Tips

1. **Dataset Size**: The dataset is ~3GB, too large for GitHub. Always download separately.

2. **Model Weights**: Trained models (.pt files) can be large. Consider using Git LFS or storing them separately.

3. **Branch Strategy**: Consider using branches for experiments:
   ```bash
   git checkout -b experiment/new-model
   # Make changes
   git commit -m "Try yolov8s-pose"
   git push origin experiment/new-model
   ```

4. **Releases**: Tag stable versions:
   ```bash
   git tag -a v1.0 -m "Initial release"
   git push origin v1.0
   ```

---

**Ready to push? Follow the steps above!** 🚀
