#!/usr/bin/env python3
"""
Complete Dataset Setup Script
Organizes all available images and sets up the dataset structure 100%.
"""

import os
import shutil
from pathlib import Path
from tqdm import tqdm

def organize_all_images(data_dir="data", source_dirs=None):
    """
    Complete dataset organization - matches all available images to labels.
    """
    data_path = Path(data_dir)
    
    if source_dirs is None:
        source_dirs = [
            Path("data_raw"),
            Path("."),
            Path("../soccana/data"),
        ]
    
    # Find all available images
    print("🔍 Searching for images...")
    available_images = {}
    image_extensions = [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]
    
    for source_dir in source_dirs:
        if not source_dir.exists():
            continue
        for ext in image_extensions:
            for img_path in source_dir.rglob(f"*{ext}"):
                # Get base name (handle _annotated suffix)
                base_name = img_path.stem
                # Remove _annotated suffix if present
                clean_name = base_name.replace("_annotated", "")
                # Remove leading zeros for flexible matching
                num_name = clean_name.lstrip('0') or '0'
                
                # Store with multiple keys for flexible matching
                if clean_name not in available_images:
                    available_images[clean_name] = img_path
                if num_name not in available_images or num_name == clean_name:
                    available_images[num_name] = img_path
                if base_name not in available_images:
                    available_images[base_name] = img_path
    
    print(f"✅ Found {len(set(available_images.values()))} unique images")
    
    # Organize by split
    total_matched = 0
    for split in ["train", "valid", "test"]:
        label_dir = data_path / "labels" / split
        image_dir = data_path / "images" / split
        image_dir.mkdir(parents=True, exist_ok=True)
        
        if not label_dir.exists():
            print(f"⚠️  {split}: labels directory not found")
            continue
        
        label_files = list(label_dir.glob("*.txt"))
        print(f"\n📁 Processing {split} split ({len(label_files)} labels)...")
        
        matched = 0
        for label_file in tqdm(label_files, desc=f"  {split}"):
            label_name = label_file.stem
            target_img = image_dir / f"{label_name}.jpg"
            
            # Skip if already exists
            if target_img.exists():
                matched += 1
                continue
            
            # Try multiple matching strategies
            source_img = None
            
            # Strategy 1: Exact match
            if label_name in available_images:
                source_img = available_images[label_name]
            # Strategy 2: Match without leading zeros
            elif label_name.lstrip('0') in available_images:
                source_img = available_images[label_name.lstrip('0')]
            # Strategy 3: Try with _annotated suffix
            elif f"{label_name}_annotated" in available_images:
                source_img = available_images[f"{label_name}_annotated"]
            
            if source_img and source_img.exists():
                try:
                    # Copy image (not symlink for portability)
                    shutil.copy2(source_img, target_img)
                    matched += 1
                except Exception as e:
                    print(f"  ⚠️  Failed to copy {source_img}: {e}")
        
        total_matched += matched
        print(f"  ✅ Matched {matched}/{len(label_files)} images")
    
    print(f"\n{'='*60}")
    print(f"✅ Total: {total_matched} images organized")
    print(f"{'='*60}")
    
    return total_matched

def create_download_script():
    """Create a script to download SoccerNet images."""
    script_content = '''#!/usr/bin/env python3
"""
Download SoccerNet Calibration Dataset Images

Instructions:
1. Visit https://www.soccer-net.org/data
2. Register/login to SoccerNet
3. Download the Calibration Dataset
4. Extract images to a directory
5. Run: python data/organize_images.py --source <extracted_dir> --execute
"""

import os
import sys

print("="*60)
print("SoccerNet Image Download Instructions")
print("="*60)
print("""
The SoccerNet Calibration Dataset images must be downloaded manually:

1. Visit: https://www.soccer-net.org/data
2. Click on "Calibration Dataset"
3. Register/login if needed
4. Download the dataset
5. Extract the images

After downloading, organize them with:
  python data/organize_images.py --source <path_to_images> --execute

Or use the complete script:
  python data/complete_dataset.py
""")
print("="*60)
'''
    
    script_path = Path("download_soccernet_images.py")
    with open(script_path, 'w') as f:
        f.write(script_content)
    
    os.chmod(script_path, 0o755)
    print(f"✅ Created {script_path}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Complete dataset setup")
    parser.add_argument("--data", default="data", help="Data directory")
    parser.add_argument("--source", nargs="+", help="Source directories to search for images")
    
    args = parser.parse_args()
    
    print("="*60)
    print("Complete Dataset Setup")
    print("="*60)
    
    # Organize images
    matched = organize_all_images(args.data, args.source)
    
    # Create download script
    create_download_script()
    
    # Final verification
    print("\n" + "="*60)
    print("Final Status:")
    print("="*60)
    
    for split in ["train", "valid", "test"]:
        img_dir = Path(args.data) / "images" / split
        lbl_dir = Path(args.data) / "labels" / split
        
        if lbl_dir.exists():
            img_count = len(list(img_dir.glob("*.jpg"))) + len(list(img_dir.glob("*.png")))
            lbl_count = len(list(lbl_dir.glob("*.txt")))
            status = "✅" if img_count == lbl_count else "⚠️"
            print(f"  {split:6s}: {img_count:5d}/{lbl_count:5d} images {status}")
    
    print("\n💡 To get remaining images:")
    print("   1. Download from https://www.soccer-net.org/data")
    print("   2. Run: python data/complete_dataset.py --source <image_dir>")
    print("="*60)
