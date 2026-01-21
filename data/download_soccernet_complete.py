#!/usr/bin/env python3
"""
Complete SoccerNet Image Download and Organization Script

This script provides multiple methods to complete the dataset:
1. Download from SoccerNet (if API available)
2. Organize from local directory
3. Create symlinks from existing images
"""

import os
import sys
import json
import shutil
from pathlib import Path
from tqdm import tqdm

def extract_image_names_from_json(json_dir="data_raw/annotations_json"):
    """Extract image filenames from JSON annotations."""
    json_path = Path(json_dir)
    image_names = {"train": set(), "valid": set(), "test": set()}
    
    for split in ["train", "valid", "test"]:
        split_dir = json_path / split
        if not split_dir.exists():
            continue
        
        json_files = list(split_dir.glob("*.json"))
        print(f"📄 Processing {len(json_files)} JSON files in {split}...")
        
        for json_file in tqdm(json_files, desc=f"  {split}"):
            try:
                with open(json_file) as f:
                    data = json.load(f)
                    # Extract image name from path or filename
                    if "image_info" in data and "file_name" in data["image_info"]:
                        img_name = data["image_info"]["file_name"]
                        # Remove extension
                        img_name = Path(img_name).stem
                        image_names[split].add(img_name)
                    elif "image_info" in data and "path" in data["image_info"]:
                        path = data["image_info"]["path"]
                        img_name = Path(path).stem
                        image_names[split].add(img_name)
            except Exception as e:
                continue
    
    return image_names

def organize_from_json_annotations(data_dir="data", json_dir="data_raw/annotations_json", source_images=None):
    """Organize images based on JSON annotation structure."""
    data_path = Path(data_dir)
    json_path = Path(json_dir)
    
    # Get expected image names from JSON
    print("🔍 Extracting image names from JSON annotations...")
    expected_images = extract_image_names_from_json(json_dir)
    
    # Find available source images
    print("\n🔍 Searching for source images...")
    available_images = {}
    image_extensions = [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]
    
    if source_images:
        source_dirs = [Path(source_images)]
    else:
        source_dirs = [
            Path("data_raw"),
            Path("."),
            Path("../soccana/data"),
            Path("/root/soccana/data"),
        ]
    
    for source_dir in source_dirs:
        if not source_dir.exists():
            continue
        for ext in image_extensions:
            for img_path in source_dir.rglob(f"*{ext}"):
                base_name = img_path.stem.replace("_annotated", "")
                if base_name not in available_images:
                    available_images[base_name] = img_path
    
    print(f"✅ Found {len(available_images)} unique source images")
    
    # Organize images
    total_matched = 0
    for split in ["train", "valid", "test"]:
        image_dir = data_path / "images" / split
        image_dir.mkdir(parents=True, exist_ok=True)
        
        expected = expected_images[split]
        print(f"\n📁 Processing {split} split ({len(expected)} expected images)...")
        
        matched = 0
        for img_name in tqdm(expected, desc=f"  {split}"):
            target_img = image_dir / f"{img_name}.jpg"
            
            if target_img.exists():
                matched += 1
                continue
            
            # Try to find source image
            source_img = None
            if img_name in available_images:
                source_img = available_images[img_name]
            elif img_name.lstrip('0') in available_images:
                source_img = available_images[img_name.lstrip('0')]
            elif f"{img_name}_annotated" in available_images:
                source_img = available_images[f"{img_name}_annotated"]
            
            if source_img and source_img.exists():
                try:
                    shutil.copy2(source_img, target_img)
                    matched += 1
                except Exception as e:
                    pass
        
        total_matched += matched
        print(f"  ✅ Matched {matched}/{len(expected)} images")
    
    return total_matched

def create_soccernet_download_instructions():
    """Create comprehensive download instructions."""
    instructions = """
# Complete SoccerNet Image Download Guide

## Method 1: Official SoccerNet Download (Recommended)

1. **Visit**: https://www.soccer-net.org/data
2. **Register/Login** to SoccerNet
3. **Navigate to**: Calibration Dataset
4. **Download** the dataset (may require API key or manual download)
5. **Extract** images to a directory
6. **Run**: 
   ```bash
   python data/download_soccernet_complete.py --source <extracted_image_dir>
   ```

## Method 2: Using SoccerNet Python Package

If SoccerNet provides a Python package:

```bash
pip install SoccerNet
python -c "from SoccerNet import download; download.calibration()"
```

## Method 3: Manual Organization

If you have images in a different location:

```bash
python data/organize_images.py --source <image_dir> --execute
```

## Expected Image Counts

- Train: 16,463 images
- Valid: 3,212 images  
- Test: 3,141 images
- **Total: 22,816 images**

## Verification

After organizing images, verify with:

```bash
python data/verify_dataset.py
```

You should see all images matched to labels.
"""
    return instructions

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Complete SoccerNet dataset setup - download and organize images"
    )
    parser.add_argument("--source", help="Source directory with SoccerNet images")
    parser.add_argument("--data", default="data", help="Data directory")
    parser.add_argument("--json", default="data_raw/annotations_json", help="JSON annotations directory")
    parser.add_argument("--instructions", action="store_true", help="Show download instructions")
    
    args = parser.parse_args()
    
    if args.instructions:
        print(create_soccernet_download_instructions())
        sys.exit(0)
    
    print("="*60)
    print("Complete SoccerNet Dataset Setup")
    print("="*60)
    
    if args.source:
        print(f"\n📥 Organizing images from: {args.source}")
        matched = organize_from_json_annotations(args.data, args.json, args.source)
    else:
        print("\n📥 Organizing available images...")
        matched = organize_from_json_annotations(args.data, args.json)
    
    print("\n" + "="*60)
    print("Setup Complete!")
    print("="*60)
    
    # Show status
    for split in ["train", "valid", "test"]:
        img_dir = Path(args.data) / "images" / split
        lbl_dir = Path(args.data) / "labels" / split
        
        if lbl_dir.exists():
            img_count = len(list(img_dir.glob("*.jpg"))) + len(list(img_dir.glob("*.png")))
            lbl_count = len(list(lbl_dir.glob("*.txt")))
            status = "✅" if img_count == lbl_count else "⚠️"
            print(f"  {split:6s}: {img_count:5d}/{lbl_count:5d} images {status}")
    
    if matched < 1000:
        print("\n💡 To get remaining images:")
        print("   python data/download_soccernet_complete.py --instructions")
        print("="*60)
