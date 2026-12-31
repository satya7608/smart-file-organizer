# Smart File Organizer

### Python-Based File Organization & Automation Tool

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows-green)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-success)
![Testing](https://img.shields.io/badge/Tests-4%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0-blueviolet)

**Smart File Organizer** is a Python command-line application that automatically organizes files into category-based directories according to their file extensions.

The project demonstrates practical Python automation, filesystem management, safe file operations, command-line development, JSON reporting, and automated unit testing.

Developed and tested in a Linux RHEL 10 environment.

---

## 1. Project Overview

Managing multiple file types in a single directory can make file management difficult and time-consuming.

Smart File Organizer solves this problem by automatically identifying file extensions and organizing files into appropriate category folders.

Instead of manually moving files, users can execute a single Python command to organize their directories.

### Before Organization

```text
organizer_test/
├── test.pdf
├── test.jpg
└── test.py
```

### After Organization

```text
organizer_test/
├── Documents/
│   └── test_2.pdf
│
├── Images/
│   └── test_2.jpg
│
├── Code/
│   └── test_2.py
│
└── .organizer_reports/
    └── report_YYYYMMDD_HHMMSS.json
```

*Example structure based on the demonstrated execution. The `_2` suffix reflects collision-safe naming in the test environment.*

---

## 2. Problem Statement

Files downloaded or created during everyday computer usage frequently accumulate in unorganized directories.

This creates several problems:

- Difficulty locating important files.
- Mixed file types in the same directory.
- Repetitive manual organization.
- Unnecessary time spent managing files.
- Risk of overwriting existing files.

### Proposed Solution

A lightweight Python automation tool that identifies file extensions and organizes files into category-based directories while providing a safe preview before actual file movement.

---

## 3. Implemented Features – Version 1.0

### 3.1 Automatic File Categorization

Identifies file extensions and organizes files into appropriate folders.

Demonstrated categories include:

| File type | Destination |
|---|---|
| PDF | Documents |
| JPG | Images |
| PY | Code |

Other configured categories include Videos, Audio, Spreadsheets, Presentations, Archives, and Other.

### 3.2 Safe Dry-Run Mode

The default execution mode previews file movements without changing the original files.

```bash
python3 main.py ~/organizer_test
```

### 3.3 Actual File Movement

The `--apply` option executes the planned file movements.

```bash
python3 main.py ~/organizer_test --apply
```

### 3.4 Collision-Safe File Naming

Protects existing destination files from being overwritten by generating alternative filenames.

### 3.5 Recursive Directory Scanning

Supports nested directory scanning through the `--recursive` option.

### 3.6 JSON Activity Reporting

Generates JSON reports containing information about file organization operations.

Reports are stored in:

```text
.organizer_reports/
```

### 3.7 Command-Line Interface

Uses Python argparse to provide command-line options.

### 3.8 Automated Unit Testing

Uses Python's built-in unittest framework to validate important application functionality.

### 3.9 No Third-Party Dependencies

Uses Python standard-library modules for its core functionality.

---

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| pathlib | Filesystem path management |
| shutil | File movement |
| argparse | CLI argument handling |
| JSON | Activity reporting |
| unittest | Automated testing |
| RHEL 10 | Linux development environment |
| Git | Version control |
| GitHub | Source code hosting |

---

## 5. Project Architecture

```mermaid
flowchart TD
    A[User] --> B[main.py]
    B --> C[CLI Argument Parser]
    C --> D[Source Directory]
    D --> E[File Scanning]
    E --> F[Extension Detection]
    F --> G[Category Selection]
    G --> H[Destination Selection]
    H --> I[Filename Collision Check]
    I --> J{Execution Mode}
    J -->|Dry Run| K[Preview File Movement]
    J -->|Apply| L[Move Files]
    K --> M[JSON Report]
    L --> M
    M --> N[Execution Summary]
```

---

## 6. Command-Line Options

The application provides the following options:

| Command | Description |
|---|---|
| `-h`, `--help` | Display help information |
| `--apply` | Actually move files |
| `--recursive` | Scan nested directories |
| `--no-report` | Disable JSON report generation |
| `source` | Directory to organize |

---

## 7. Installation and Setup

### Requirements

- Python 3.9 or newer.
- Linux, Windows, or macOS.
- No external Python packages required.

### Clone Repository

```bash
git clone https://github.com/satya7608/smart-file-organizer.git
```

### Enter Project Directory

```bash
cd smart-file-organizer
```

### Check Python Version

```bash
python3 --version
```

### Display Application Help

```bash
python3 main.py --help
```

---

## 8. Practical Execution Guide

### Step 1: Create a Test Directory

```bash
mkdir -p ~/organizer_test
```

### Step 2: Create Sample Files

```bash
touch ~/organizer_test/test.pdf
touch ~/organizer_test/test.jpg
touch ~/organizer_test/test.py
```

### Step 3: Preview Organization

```bash
python3 main.py ~/organizer_test
```

Expected execution pattern:

```text
DRY RUN — no files were moved
Source: /home/satya/organizer_test
Files processed: 3

[PLANNED] test.pdf -> Documents/test_2.pdf
[PLANNED] test.jpg -> Images/test_2.jpg
[PLANNED] test.py -> Code/test_2.py

Report saved: .organizer_reports/report_YYYYMMDD_HHMMSS.json
```

The exact filename suffix and report timestamp depend on the execution environment.

### Step 4: Apply File Organization

```bash
python3 main.py ~/organizer_test --apply
```

Expected execution pattern:

```text
APPLY — files were moved

Source: /home/satya/organizer_test
Files processed: 3

[MOVED] test.pdf -> Documents/test_2.pdf
[MOVED] test.jpg -> Images/test_2.jpg
[MOVED] test.py -> Code/test_2.py

Report saved: .organizer_reports/report_YYYYMMDD_HHMMSS.json
```

### Step 5: Verify Organized Files

```bash
find ~/organizer_test -type f
```

---

## 9. Recursive Scanning

Preview nested directory organization:

```bash
python3 main.py ~/organizer_test --recursive
```

Apply recursive organization:

```bash
python3 main.py ~/organizer_test --recursive --apply
```

Always inspect the preview before applying recursive operations.

---

## 10. JSON Reporting

The application generates activity reports in:

```text
~/organizer_test/.organizer_reports/
```

Example report filename:

```text
report_20261231_084120.json
```

The report provides a record of the organization operation.

---

## 11. Testing and Validation

The project uses Python's built-in unittest framework.

### Execute Tests

```bash
python3 -m unittest discover -s tests -v
```

### Implemented Test Cases

| Test Case | Purpose |
|---|---|
| `test_apply_moves_file` | Validates actual file movement |
| `test_category_detection` | Validates file categorization |
| `test_dry_run_does_not_move_files` | Checks that preview mode does not move files |
| `test_duplicate_name_is_not_overwritten` | Validates duplicate filename protection |

### Actual Test Result

```text
test_apply_moves_file ... ok
test_category_detection ... ok
test_dry_run_does_not_move_files ... ok
test_duplicate_name_is_not_overwritten ... ok

Ran 4 tests

OK
```

**Validation:** All four displayed unit tests passed successfully.

---

## 12. Safety and Reliability

The application includes the following safety mechanisms:

- Preview-first execution.
- Explicit `--apply` requirement for file movement.
- Collision-safe filename handling.
- Optional recursive scanning.
- JSON activity reporting.

Recommended practices:

1. Test with a temporary directory.
2. Review the dry-run output.
3. Keep backups of important files.
4. Avoid critical system directories.
5. Review recursive operations before applying them.

---

## 13. Real-World Applications

**IT Support:** Automating repetitive file organization tasks.

**Linux Administration:** Maintaining structured directories.

**Software Development:** Separating code, documents, and project resources.

**Office Automation:** Organizing reports, documents, and spreadsheets.

**Personal Productivity:** Maintaining clean Downloads and working directories.

---

## 14. Skills Demonstrated

- Python programming and automation.
- Linux filesystem management.
- File and directory operations.
- Command-line application development.
- Python standard-library modules.
- JSON reporting.
- Modular programming.
- Automated unit testing.
- Git and GitHub version control.

---

## 15. Future Enhancements

The following features are planned for future development. They are not included in the current Version 1.0 implementation.

### Version 2.0 – Advanced Automation

- [ ] GUI using Tkinter.
- [ ] Duplicate file detection using SHA-256.
- [ ] File movement history.
- [ ] Undo file organization.
- [ ] CSV activity reporting.
- [ ] Timestamp-based logging.
- [ ] Custom file extension configuration.
- [ ] File exclusion patterns.
- [ ] Minimum file size filtering.
- [ ] Scheduled file organization.
- [ ] Backup and recovery functionality.

### Version 3.0 – Intelligent File Management

- [ ] AI-based document classification.
- [ ] Content-based file categorization.
- [ ] Intelligent file search.
- [ ] File activity monitoring.
- [ ] Analytics dashboard.
- [ ] Docker integration.
- [ ] Cloud storage integration.
- [ ] Advanced automation workflows.

---

## 16. Project Roadmap

| Version | Focus |
|---|---|
| v1.0 | File categorization, safe preview, movement, JSON reports and unit tests |
| v2.0 | Advanced automation and graphical interface |
| v3.0 | Intelligent classification and cloud integration |

---

## 17. CV Description

**Smart File Organizer | Python, Linux, Filesystem Automation**

- Developed a Python command-line application to automatically organize files based on file extensions.
- Implemented safe dry-run execution, recursive directory scanning, collision-safe naming, and JSON activity reporting.
- Validated application functionality using Python's unittest framework.
- Developed and tested the application in a Linux RHEL 10 environment.

---

## 18. Author

**Satyaprasad Mohanty**

Computer Science and Engineering Graduate | 2026

**Technical Interests:**
- Python Automation
- Linux Administration
- Computer Networking
- Cloud Computing
- DevOps Engineering

GitHub: [satya7608](https://github.com/satya7608)

Project Repository: [Smart File Organizer](https://github.com/satya7608/smart-file-organizer)

---

## License

This project is intended for educational and learning purposes.

A formal open-source license may be added in a future release.

---

**Built with Python | Developed on Linux | Focused on Automation**
