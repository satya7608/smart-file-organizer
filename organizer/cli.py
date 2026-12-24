"""Command-line interface."""

import argparse
from pathlib import Path
from .organizer import organize_directory
from .report import save_report


def build_parser():
    parser = argparse.ArgumentParser(
        description="Organize files into folders based on file extensions."
    )
    parser.add_argument(
        "source",
        help="Directory to organize, for example ~/Downloads"
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files. Without this option, performs a safe dry-run."
    )
    parser.add_argument(
        "--recursive",
        action="store_true",
        help="Also scan nested directories."
    )
    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Do not save a JSON report."
    )
    return parser


def main():
    args = build_parser().parse_args()
    source = Path(args.source)
    dry_run = not args.apply

    try:
        result = organize_directory(
            source=source,
            dry_run=dry_run,
            recursive=args.recursive,
        )
    except (FileNotFoundError, NotADirectoryError, PermissionError) as exc:
        print(f"ERROR: {exc}")
        raise SystemExit(1)

    mode = "DRY RUN — no files were moved" if dry_run else "APPLY — files were moved"
    print(f"\n{mode}")
    print(f"Source: {result['source']}")
    print(f"Files processed: {result['processed']}")

    for item in result["files"]:
        print(f"[{item['status'].upper()}] {item['file']} -> {item['destination']}")

    for item in result["skipped"]:
        print(f"[SKIPPED] {item['file']}: {item['reason']}")

    for item in result["errors"]:
        print(f"[ERROR] {item['file']}: {item['error']}")

    if not args.no_report:
        report_path = save_report(result, Path(result["source"]))
        print(f"Report saved: {report_path}")


if __name__ == "__main__":
    main()
