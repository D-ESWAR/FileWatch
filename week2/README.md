# FileWatch – File Integrity Monitor (Week 2)

## 1. Project Overview

FileWatch is a Python-based cybersecurity project that monitors file integrity using SHA-256 cryptographic hashes.

In Week 2, the project was extended to create a file baseline and automatically detect changes by comparing the current state of files against the saved baseline.

It identifies:

- **Added files:** Files that exist now but were not present in the baseline.
- **Modified files:** Files whose contents have changed.
- **Deleted files:** Files that existed in the baseline but are now missing.
- **No changes:** Files and their contents remain unchanged.

The project recursively scans folders, including nested subfolders.

## 2. Objectives

- Calculate SHA-256 hashes for files.
- Scan folders and subfolders recursively.
- Create and save a file-integrity baseline.
- Store baseline information in JSON format.
- Compare current file hashes with saved hashes.
- Detect added, modified and deleted files.
- Report when no changes are detected.
- Write automated tests using pytest.

## 3. Technologies Used and Why

| Technology | Purpose |
|---|---|
| Python 3 | Implements the file-integrity tool. |
| hashlib | Calculates SHA-256 hashes. |
| pathlib | Handles file and folder paths. |
| json | Stores and loads the baseline. |
| argparse | Provides command-line options. |
| pytest | Runs automated tests. |
| Linux / Kali WSL | Development and testing environment. |

**Why SHA-256?**

SHA-256 produces a 256-bit hash, usually displayed as 64 hexadecimal characters. The same file contents produce the same hash. When the contents change, the resulting hash will normally change.

Hashing is not encryption. It is used here to verify file integrity, not to recover original file contents.

## 4. Project Structure

```text
week2/
├── filewatch.py
├── baseline.json
├── README.md
├── test_folder/
│   ├── file1.txt
│   ├── file3.txt
│   ├── file4.txt
│   ├── file5.txt
│   ├── newfile.txt
│   └── documents/
│       └── report.txt
└── tests/
    └── test_filewatch.py
```

The exact files inside `test_folder` can change during testing.

- `filewatch.py` – Main application.
- `baseline.json` – Stores the saved file paths and hashes.
- `test_folder/` – Sample directory being monitored.
- `tests/` – Automated test cases.
- `README.md` – Project documentation.

## 5. How the Application Works

### Step 1: Calculate file hashes

The program uses SHA-256 to calculate a unique digest for each file's contents.

Files are opened in binary mode (`rb`) and read in 4096-byte chunks.

**Why use chunks?**

- Avoids loading an entire large file into memory.
- Makes processing more memory-efficient.
- Allows the hash to be updated progressively.

The `sha256.update()` method processes each chunk, and `hexdigest()` returns the final hexadecimal hash.

### Step 2: Scan folders recursively

The program uses `Path.rglob("*")` to discover files inside the main folder and its subfolders.

Relative paths are stored instead of absolute paths. For example:

```text
documents/report.txt
```

This makes the baseline independent of the absolute location of the project folder.

### Step 3: Create a baseline

The `baseline` command scans the monitored folder and saves a dictionary of relative file paths and their SHA-256 hashes into `baseline.json`.

```bash
python3 filewatch.py baseline
```

**Why save a baseline?**

The baseline represents the known file state. Without it, the program has no earlier state against which to identify changes.

Running this command again replaces the previous baseline with the current state. Therefore, only create a new baseline when you intentionally want to accept the current files as the new reference.

### Step 4: Check for changes

Run:

```bash
python3 filewatch.py check
```

The program:

1. Loads the saved baseline.
2. Scans the current folder.
3. Calculates the current SHA-256 hashes.
4. Compares the current snapshot with the baseline.
5. Displays added, modified and deleted files separately.

### Step 5: Understand the comparison logic

The program uses Python dictionary keys and set operations.

- Added: `current.keys() - baseline.keys()`
- Deleted: `baseline.keys() - current.keys()`
- Modified: Files present in both snapshots whose hash values differ.

This approach identifies file changes without comparing entire file contents directly.

## 6. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/D-ESWAR/FileWatch.git
cd FileWatch/week2
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install pytest:

```bash
python -m pip install pytest
```

**Why use a virtual environment?**

It keeps project dependencies separate from the system Python installation and helps avoid conflicts with other Python projects.

## 7. Running FileWatch

First, create the baseline:

```bash
python3 filewatch.py baseline
```

Then check the folder:

```bash
python3 filewatch.py check
```

To test the detection features, create a new file:

```bash
echo "New file test" > test_folder/newfile.txt
```

Modify an existing file:

```bash
echo "Modified content" >> test_folder/file1.txt
```

Delete an existing file:

```bash
rm test_folder/file3.txt
```

Now run:

```bash
python3 filewatch.py check
```

The output should identify the added, modified and deleted files.

To test the unchanged state, create a fresh baseline after accepting the current test-folder state:

```bash
python3 filewatch.py baseline
python3 filewatch.py check
```

The check should report:

```text
No changes detected.
```

**Note:** Creating a fresh baseline replaces the previous reference, so perform any desired change-detection demonstration before resetting it.

## 8. Automated Testing

The project uses pytest to test its main functionality.

Run all tests:

```bash
python -m pytest -v
```

Seven automated tests were implemented:

1. `test_hash_file` – Verifies SHA-256 hash generation.
2. `test_build_snapshot_includes_nested_files` – Checks recursive scanning.
3. `test_save_and_load_baseline` – Verifies JSON baseline storage and loading.
4. `test_compare_snapshots_detects_added_files` – Tests added-file detection.
5. `test_compare_snapshots_detects_modified_files` – Tests modified-file detection.
6. `test_compare_snapshots_detects_deleted_files` – Tests deleted-file detection.
7. `test_compare_snapshots_detects_no_changes` – Checks the unchanged state.

The tests use pytest's `tmp_path` fixture where temporary filesystem data is required. This prevents those tests from depending on or changing the actual project test folder.

**Test result: 7 passed.**

## 9. What I Learned

Through this project, I learned:

- How SHA-256 hashing helps verify file integrity.
- How to scan nested directories using Python.
- How to store structured data using JSON.
- How to create a baseline for integrity verification.
- How to compare two file snapshots using Python dictionaries and sets.
- How to identify added, modified and deleted files.
- How to write automated tests using pytest and temporary directories.
- How to use Linux commands and Python virtual environments during development.

## 10. Limitations and Future Improvements

Current limitations:

- The check command must be run manually; real-time monitoring is not implemented.
- The baseline JSON file must be protected because an attacker who can alter it could affect the comparison.
- The program does not yet generate notifications or security alerts.
- It does not yet produce a detailed integrity report.

Possible future improvements:

- Continuous file monitoring.
- Automated alerts when changes are detected.
- Integrity reports with timestamps.
- A dashboard to display file-integrity status.
- Stronger protection and verification of the saved baseline.

## 11. Ethical and Legal Considerations

FileWatch is intended for learning and authorized file-integrity monitoring.

Only monitor files and systems that you own or have explicit permission to inspect.

## Author

**Eswar D**

Cybersecurity Internship – SkillMe

GitHub: https://github.com/D-ESWAR/FileWatch
