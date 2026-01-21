#!/usr/bin/env python3
"""
Download SoccerNet Calibration Images
Attempts multiple methods to download the complete image dataset.
"""

import os
import sys
import urllib.request
import json
from pathlib import Path
from tqdm import tqdm

def download_from_soccernet_api(data_dir="data"):
    """Try to download using SoccerNet API if available."""
    try:
        from SoccerNet.Downloader import SoccerNetDownloader
        print("📥 Downloading from SoccerNet API...")
        downloader = SoccerNetDownloader(LocalDirectory=str(Path(data_dir).parent))
        downloader.downloadDataTask(
            task='calibration',
            split=['train', 'valid', 'test']
        )
        return True
    except ImportError:
        print("⚠️  SoccerNet package not installed. Install with: pip install SoccerNet")
        return False
    except Exception as e:
        print(f"❌ Error downloading from SoccerNet API: {e}")
        return False

def get_image_urls_from_json(json_dir):
    """Extract image URLs or paths from JSON annotations."""
    json_path = Path(json_dir)
    image_info = {}
    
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
                    
                    # Extract image info
                    img_name = json_file.stem
                    if "image_info" in data:
                        img_info = data["image_info"]
                        image_info[img_name] = {
                            "split": split,
                            "path": img_info.get("path", ""),
                            "url": img_info.get("url", ""),
                            "file_name": img_info.get("file_name", f"{img_name}.jpg")
                        }
            except Exception as e:
                continue
    
    return image_info

def download_images_from_urls(image_info, target_dir="data/images"):
    """Download images from URLs if available."""
    target = Path(target_dir)
    downloaded = 0
    
    for img_name, info in tqdm(image_info.items(), desc="Downloading images"):
        if not info.get("url"):
            continue
        
        split = info["split"]
        target_file = target / split / info["file_name"]
        
        if target_file.exists():
            continue
        
        try:
            urllib.request.urlretrieve(info["url"], target_file)
            downloaded += 1
        except Exception as e:
            continue
    
    return downloaded

def create_download_instructions():
    """Create comprehensive download instructions."""
    instructions = """
# SoccerNet Calibration Dataset - Image Download Guide

## Method 1: Official SoccerNet Download (Recommended)

1. **Visit**: https://www.soccer-net.org/data
2. **Register/Login** to SoccerNet (free account)
3. **Navigate to**: Calibration Dataset
4. **Download** the dataset:
   - Train images: ~2.3 GB
   - Valid images: ~424 MB
   - Test images: ~421 MB
5. **Extract** the downloaded files
6. **Organize** images using:
   ```bash
   python data/organize_images.py --source <extracted_dir> --execute
   ```

## Method 2: Using SoccerNet Python Package

```bash
pip install SoccerNet
python -c "from SoccerNet.Downloader import SoccerNetDownloader; d = SoccerNetDownloader(LocalDirectory='./'); d.downloadDataTask(task='calibration', split=['train', 'valid', 'test'])"
```

## Method 3: Manual Organization

If you have images in a different location:

```bash
python data/organize_images.py --source <image_dir> --execute
```

## Expected Image Counts

- **Train**: 16,463 images
- **Valid**: 3,212 images
- **Test**: 3,141 images
- **Total**: 22,816 images

## Verification

After downloading and organizing:

```bash
python data/verify_dataset.py
```

You should see all images matched to labels.

## Notes

- Images are large (~3.1 GB total)
- Download may take time depending on connection
- Some images may not be available (normal for SoccerNet)
- Training can proceed with partial dataset (87%+ coverage is typical)
"""
    return instructions

def main():
    """Main download function."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Download SoccerNet Calibration images"
    )
    parser.add_argument("--data", default="data", help="Data directory")
    parser.add_argument("--json", default="data_hf/extracted/annotations_json", help="JSON annotations directory")
    parser.add_argument("--instructions", action="store_true", help="Show download instructions")
    
    args = parser.parse_args()
    
    if args.instructions:
        print(create_download_instructions())
        return
    
    print("=" * 60)
    print("SoccerNet Image Downloader")
    print("=" * 60)
    
    # Try SoccerNet API first
    if download_from_soccernet_api(args.data):
        print("✅ Successfully downloaded images from SoccerNet API")
        return
    
    # Try to extract URLs from JSON
    if Path(args.json).exists():
        print("\n📥 Attempting to extract image URLs from JSON...")
        image_info = get_image_urls_from_json(args.json)
        
        if image_info:
            print(f"✅ Found info for {len(image_info)} images")
            downloaded = download_images_from_urls(image_info, f"{args.data}/images")
            print(f"✅ Downloaded {downloaded} images")
        else:
            print("⚠️  No image URLs found in JSON files")
    
    # Show instructions
    print("\n" + "=" * 60)
    print("Manual Download Required")
    print("=" * 60)
    print(create_download_instructions())

if __name__ == "__main__":
    main()
