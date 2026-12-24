# Smart File Organizer

A Python command-line tool that sorts files into category folders based on file extensions.

## Features
- Categories: Documents, Images, Videos, Audio, Spreadsheets, Presentations, Archives, Code, Other.
- Safe dry-run is the default: nothing is moved unless `--apply` is provided.
- Collision-safe naming: existing files are never overwritten (`file_1.ext`, `file_2.ext`, ...).
- Optional recursive scanning.
- JSON activity reports.
- Unit tests using Python's standard library.
- No third-party packages required.

## Requirements
- Python 3.9+
- Linux, macOS, or Windows
- No pip installation required

## Project structure

```text
smart_file_organizer/
├── organizer/
│   ├── __init__.py
│   ├── config.py
│   ├── organizer.py
│   ├── report.py
│   └── cli.py
├── tests/
│   └── test_organizer.py
├── main.py
└── README.md
```

## Run on RHEL 10

```bash
python3 --version
mkdir -p ~/python-projects
cd ~/python-projects
# Extract the project ZIP here, then:
cd smart_file_organizer
python3 main.py --help
```

Preview Downloads without moving anything:

```bash
python3 main.py ~/Downloads
```

Actually organize files:

```bash
python3 main.py ~/Downloads --apply
```

Include nested folders (review the dry-run first):

```bash
python3 main.py ~/Downloads --recursive
python3 main.py ~/Downloads --recursive --apply
```

Skip JSON report:

```bash
python3 main.py ~/Downloads --apply --no-report
```

## Test

From the project root:

```bash
python3 -m unittest discover -s tests -v
```

## Architecture diagram

```mermaid
flowchart TD
    A[User runs main.py] --> B[CLI: parse arguments]
    B --> C[Organizer: validate source directory]
    C --> D[Scan files with pathlib]
    D --> E[Config: detect extension category]
    E --> F[Choose collision-safe destination]
    F --> G{Dry run or apply?}
    G -->|Dry run| H[Print planned moves]
    G -->|Apply| I[shutil.move file]
    H --> J[Save JSON report]
    I --> J
    J --> K[Show summary]
```

## Important safety notes
1. Run without `--apply` first. This is a preview only.
2. Test on a temporary folder before using your real Downloads folder.
3. Do not run this on system directories such as `/`, `/etc`, `/usr`, or your home directory.
4. Recursive mode can move files from nested folders into category folders at the selected source root. Inspect the dry-run output before applying.
5. Keep a backup of important files.

## Learning tasks
1. Add a `--min-size` option to skip small files.
2. Add a `--date-wise` option to create year/month folders.
3. Add a `--exclude` option for file patterns.
4. Add a CSV report.
5. Add a log file with timestamps.
6. Add a `--undo` feature using a move-history file.
7. Add a configuration JSON so users can define their own extensions.

## CV description

**Smart File Organizer | Python, OS, shutil, pathlib**
- Built a command-line utility to automatically classify and organize files by extension.
- Implemented safe preview mode, duplicate-name protection, recursive scanning, and JSON activity reports.
- Used modular Python design and unit tests to improve maintainability and reliability.
