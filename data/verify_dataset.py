#!/usr/bin/env python3
"""
Dataset Verification Script
Checks if the dataset is properly organized and ready for training.
"""

import os
from pathlib import Path

def verify_dataset(base_path="data"):
    """Verify dataset structure and completeness."""
    base = Path(base_path)
    
    print("=" * 60)
    print("Dataset Verification Report")
    print("=" * 60)
    
    # Check directory structure
    print("\n📁 Directory Structure:")
    required_dirs = [
        "images/train", "images/valid", "images/test",
        "labels/train", "labels/valid", "labels/test"
    ]
    
    all_good = True
    for dir_path in required_dirs:
        full_path = base / dir_path
        exists = full_path.exists() and full_path.is_dir()
        status = "✅" if exists else "❌"
        print(f"  {status} {dir_path}")
        if not exists:
            all_good = False
    
    # Check dataset.yaml
    print("\n📄 Configuration File:")
    yaml_path = base / "dataset.yaml"
    if yaml_path.exists():
        print(f"  ✅ dataset.yaml exists")
        with open(yaml_path) as f:
            content = f.read()
            if "kpt_shape: [29, 3]" in content:
                print(f"  ✅ Keypoint shape configured correctly")
            else:
                print(f"  ⚠️  Keypoint shape may be incorrect")
    else:
        print(f"  ❌ dataset.yaml missing")
        all_good = False
    
    # Count labels
    print("\n🏷️  Label Files:")
    for split in ["train", "valid", "test"]:
        label_dir = base / "labels" / split
        if label_dir.exists():
            label_files = list(label_dir.glob("*.txt"))
            count = len(label_files)
            print(f"  {split:6s}: {count:5d} labels")
        else:
            print(f"  {split:6s}: ❌ directory missing")
            all_good = False
    
    # Count images
    print("\n🖼️  Image Files:")
    total_images = 0
    total_labels = 0
    for split in ["train", "valid", "test"]:
        image_dir = base / "images" / split
        label_dir = base / "labels" / split
        
        if image_dir.exists():
            image_files = list(image_dir.glob("*.jpg")) + list(image_dir.glob("*.png"))
            img_count = len(image_files)
        else:
            img_count = 0
        
        if label_dir.exists():
            label_files = list(label_dir.glob("*.txt"))
            lbl_count = len(label_files)
        else:
            lbl_count = 0
        
        total_images += img_count
        total_labels += lbl_count
        
        status = "✅" if img_count == lbl_count else "⚠️"
        print(f"  {split:6s}: {img_count:5d} images | {lbl_count:5d} labels {status}")
        
        if img_count == 0 and lbl_count > 0:
            print(f"         ⚠️  Missing images for {lbl_count} labels!")
            all_good = False
    
    # Check label format
    print("\n🔍 Label Format Check:")
    train_labels = list((base / "labels" / "train").glob("*.txt"))
    if train_labels:
        sample_label = train_labels[0]
        with open(sample_label) as f:
            line = f.readline().strip()
            parts = line.split()
            if len(parts) >= 5:
                print(f"  ✅ Label format detected: {len(parts)} values per line")
                if len(parts) == 92:  # 1 class + 4 bbox + 29*3 keypoints
                    print(f"  ✅ Expected format: 1 class + 4 bbox + 29 keypoints (x,y,vis)")
                else:
                    print(f"  ⚠️  Unexpected format: expected 92 values, got {len(parts)}")
            else:
                print(f"  ❌ Invalid label format")
                all_good = False
    
    # Summary
    print("\n" + "=" * 60)
    if all_good and total_images > 0:
        print("✅ Dataset is READY for training!")
    elif all_good:
        print("⚠️  Dataset structure is correct, but IMAGES are missing.")
        print("   Download SoccerNet Calibration images to proceed.")
    else:
        print("❌ Dataset has issues. Please fix the errors above.")
    print("=" * 60)
    
    return all_good and total_images > 0

if __name__ == "__main__":
    import sys
    base_path = sys.argv[1] if len(sys.argv) > 1 else "data"
    verify_dataset(base_path)
