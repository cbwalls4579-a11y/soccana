#!/usr/bin/env python3
"""
Image Organization Script
Helps organize downloaded SoccerNet images into the correct directory structure.
"""

import os
import shutil
from pathlib import Path

def organize_images(source_dir, target_base="data", dry_run=True):
    """
    Organize images from source directory into train/valid/test splits.
    
    Args:
        source_dir: Directory containing images (can be flat or nested)
        target_base: Base directory for organized dataset (default: "data")
        dry_run: If True, only show what would be done without actually moving files
    """
    source = Path(source_dir)
    target_base = Path(target_base)
    
    if not source.exists():
        print(f"❌ Source directory not found: {source_dir}")
        return
    
    # Find all images
    image_extensions = [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]
    all_images = []
    for ext in image_extensions:
        all_images.extend(source.rglob(f"*{ext}"))
    
    print(f"Found {len(all_images)} images in {source_dir}")
    
    if not all_images:
        print("⚠️  No images found!")
        return
    
    # Get label filenames to match against
    label_splits = {}
    for split in ["train", "valid", "test"]:
        label_dir = target_base / "labels" / split
        if label_dir.exists():
            label_files = {f.stem for f in label_dir.glob("*.txt")}
            label_splits[split] = label_files
            print(f"  {split}: {len(label_files)} labels")
        else:
            label_splits[split] = set()
    
    # Organize images
    organized = {"train": 0, "valid": 0, "test": 0}
    not_found = []
    
    for img_path in all_images:
        img_name = img_path.stem  # filename without extension
        
        # Try to find matching label
        found = False
        for split in ["train", "valid", "test"]:
            if img_name in label_splits[split]:
                target_dir = target_base / "images" / split
                target_dir.mkdir(parents=True, exist_ok=True)
                
                target_path = target_dir / img_path.name
                
                if dry_run:
                    print(f"  Would copy: {img_path.name} -> images/{split}/")
                else:
                    shutil.copy2(img_path, target_path)
                    print(f"  Copied: {img_path.name} -> images/{split}/")
                
                organized[split] += 1
                found = True
                break
        
        if not found:
            not_found.append(img_name)
    
    # Summary
    print("\n" + "=" * 60)
    print("Organization Summary:")
    print(f"  Train: {organized['train']} images")
    print(f"  Valid: {organized['valid']} images")
    print(f"  Test:  {organized['test']} images")
    
    if not_found:
        print(f"\n⚠️  {len(not_found)} images without matching labels:")
        print(f"   (first 10: {', '.join(not_found[:10])})")
    
    if dry_run:
        print("\n⚠️  DRY RUN MODE - No files were actually moved.")
        print("   Run with dry_run=False to actually copy files.")
    print("=" * 60)

def create_symlinks_from_labels(label_base="data/labels", image_source=None, image_target="data/images"):
    """
    Create symlinks for images based on label filenames.
    Useful when images are in a different location but have matching names.
    """
    label_base = Path(label_base)
    image_target = Path(image_target)
    
    if image_source:
        image_source = Path(image_source)
        if not image_source.exists():
            print(f"❌ Image source directory not found: {image_source}")
            return
    
    for split in ["train", "valid", "test"]:
        label_dir = label_base / split
        target_dir = image_target / split
        target_dir.mkdir(parents=True, exist_ok=True)
        
        if not label_dir.exists():
            continue
        
        label_files = list(label_dir.glob("*.txt"))
        print(f"\n{split.upper()}: Processing {len(label_files)} labels...")
        
        linked = 0
        for label_file in label_files:
            img_name = label_file.stem
            
            # Try different extensions
            for ext in [".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"]:
                if image_source:
                    source_img = image_source / f"{img_name}{ext}"
                else:
                    # Try common locations
                    possible_sources = [
                        Path("data_raw") / f"{img_name}{ext}",
                        Path(".") / f"{img_name}{ext}",
                    ]
                    source_img = None
                    for ps in possible_sources:
                        if ps.exists():
                            source_img = ps
                            break
                
                if source_img and source_img.exists():
                    target_img = target_dir / f"{img_name}{ext}"
                    if not target_img.exists():
                        if image_source:
                            os.symlink(os.path.relpath(source_img, target_dir), target_img)
                        else:
                            os.symlink(os.path.relpath(source_img, target_dir), target_img)
                        linked += 1
                    break
        
        print(f"  Created {linked} symlinks")

if __name__ == "__main__":
    import sys
    import argparse
    
    parser = argparse.ArgumentParser(description="Organize images for YOLO training")
    parser.add_argument("--source", "-s", help="Source directory with images", default=None)
    parser.add_argument("--target", "-t", help="Target base directory", default="data")
    parser.add_argument("--execute", "-e", action="store_true", help="Actually copy files (default is dry-run)")
    parser.add_argument("--symlink", action="store_true", help="Create symlinks instead of copying")
    
    args = parser.parse_args()
    
    if args.symlink:
        create_symlinks_from_labels(
            label_base=f"{args.target}/labels",
            image_source=args.source,
            image_target=f"{args.target}/images"
        )
    elif args.source:
        organize_images(args.source, args.target, dry_run=not args.execute)
    else:
        print("Usage:")
        print("  python organize_images.py --source <image_dir> [--execute]")
        print("  python organize_images.py --symlink [--source <image_dir>]")
        print("\nExample:")
        print("  python organize_images.py --source /path/to/soccernet/images --execute")
