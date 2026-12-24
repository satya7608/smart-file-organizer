"""Core file-organizing logic."""

from pathlib import Path
import shutil
from .config import category_for


def unique_destination(destination: Path) -> Path:
    """Avoid overwriting by adding _1, _2, ... before the extension."""
    if not destination.exists():
        return destination

    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organize_directory(source: Path, dry_run: bool = True, recursive: bool = False):
    """
    Organize files from source into category folders.

    By default only the top-level directory is scanned. With recursive=True,
    nested files are scanned too, but files already inside category folders
    created by this program are skipped.
    """
    source = source.expanduser().resolve()

    if not source.exists():
        raise FileNotFoundError(f"Source directory does not exist: {source}")
    if not source.is_dir():
        raise NotADirectoryError(f"Source is not a directory: {source}")

    created_categories = set()
    moved = []
    skipped = []
    errors = []

    # Never re-process the organizer's own output folders.
    output_names = {
        "Documents", "Images", "Videos", "Audio", "Spreadsheets",
        "Presentations", "Archives", "Code", "Other"
    }

    candidates = source.rglob("*") if recursive else source.iterdir()

    for item in candidates:
        try:
            if not item.is_file():
                continue

            # In recursive mode, do not move files already inside output folders.
            if recursive and any(part in output_names for part in item.relative_to(source).parts[:-1]):
                skipped.append({"file": str(item), "reason": "already in an output folder"})
                continue

            category = category_for(item)
            target_dir = source / category
            destination = unique_destination(target_dir / item.name)

            record = {
                "file": str(item),
                "destination": str(destination),
                "category": category,
            }

            if dry_run:
                moved.append({**record, "status": "planned"})
            else:
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(str(item), str(destination))
                moved.append({**record, "status": "moved"})

        except (PermissionError, OSError, shutil.Error) as exc:
            errors.append({"file": str(item), "error": str(exc)})

    return {
        "source": str(source),
        "dry_run": dry_run,
        "recursive": recursive,
        "processed": len(moved),
        "skipped": skipped,
        "errors": errors,
        "files": moved,
    }
