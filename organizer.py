"""
Smart Folder Organizer & Duplicate File Reporter

Safe by default: preview planned moves. Use --apply to actually move files.
Duplicate files are detected by SHA-256 and reported; they are NOT deleted.
"""
from pathlib import Path
import argparse
import hashlib
import shutil

CATEGORIES = {
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".txt": "Documents", ".rtf": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".bmp": "Images", ".webp": "Images",
    ".csv": "Data", ".xlsx": "Data", ".xls": "Data",
    ".json": "Data", ".xml": "Data",
    ".py": "Code", ".java": "Code", ".html": "Code",
    ".css": "Code", ".js": "Code",
    ".mp3": "Audio", ".wav": "Audio",
    ".mp4": "Videos", ".mov": "Videos",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives",
}

def sha256_file(path: Path) -> str:
    """Return a SHA-256 checksum, reading the file in small chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def unique_destination(folder: Path, filename: str) -> Path:
    """Avoid overwriting an existing file by adding a numbered suffix."""
    destination = folder / filename
    stem, suffix = destination.stem, destination.suffix
    counter = 1
    while destination.exists():
        destination = folder / f"{stem}_{counter}{suffix}"
        counter += 1
    return destination

def organize(folder: Path, apply_changes: bool = False) -> None:
    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Folder does not exist or is not a directory: {folder}")

    files = [item for item in folder.iterdir() if item.is_file()]
    print(f"\nScanning: {folder.resolve()}")
    print(f"Files found: {len(files)}")

    # Find duplicates by content, not by filename.
    hashes = {}
    print("\nDuplicate-file report:")
    duplicate_found = False
    for file in files:
        checksum = sha256_file(file)
        if checksum in hashes:
            print(f"  Duplicate: {file.name} matches {hashes[checksum].name}")
            duplicate_found = True
        else:
            hashes[checksum] = file
    if not duplicate_found:
        print("  No duplicate files found.")

    print("\nOrganization plan:")
    for file in files:
        category = CATEGORIES.get(file.suffix.lower(), "Others")
        target_folder = folder / category
        destination = unique_destination(target_folder, file.name)
        print(f"  {file.name} -> {category}/{destination.name}")
        if apply_changes:
            target_folder.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))

    if apply_changes:
        print("\nDone. Files were moved. Duplicate files were only reported, not deleted.")
    else:
        print("\nPreview only: no files were changed. Re-run with --apply to move files.")

def main():
    parser = argparse.ArgumentParser(
        description="Sort files by extension and report duplicate content safely."
    )
    parser.add_argument("folder", help="Path to the folder you want to organize")
    parser.add_argument(
        "--apply", action="store_true",
        help="Actually move files. Without this flag, only preview the changes."
    )
    args = parser.parse_args()
    organize(Path(args.folder).expanduser(), args.apply)

if __name__ == "__main__":
    main()
