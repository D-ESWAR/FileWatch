
# FileWatch - File Integrity Monitor

## 1. Project Overview

FileWatch is a beginner-friendly Python cybersecurity
project that calculates SHA-256 hashes of files to
demonstrate file integrity verification.

It helps identify changes in files by comparing their
cryptographic hash values.

## 2. Objectives

- Calculate SHA-256 hashes of files.
- Understand cryptographic hashing.
- Demonstrate how small file modifications change hashes.
- Process files efficiently using chunks.
- Handle missing and unreadable files.

## 3. Technologies Used

- Python 3
- hashlib
- pathlib
- Linux (WSL Ubuntu)

## 4. Project Structure

    filewatch/
    ├── test_folder/
    │   ├── file1.txt
    │   ├── file2.txt
    │   ├── file3.txt
    │   ├── file4.txt
    │   └── file5.txt
    ├── filewatch.py
    ├── README.md
    └── .gitignore

## 5. How It Works

1. The program scans the test_folder.
2. Each file is opened in binary read mode.
3. File contents are read in 4096-byte chunks.
4. hashlib calculates the SHA-256 digest.
5. The program displays the filename and hash.
6. Errors are handled without stopping the entire scan.

## 6. Installation and Execution

Clone the repository:

    git clone YOUR_GITHUB_REPOSITORY_URL

Navigate into the project:

    cd filewatch

Run the program:

    python3 filewatch.py

No external Python packages are required.

## 7. Testing and Results

The following tests were performed:

- Successfully calculated hashes for five files.
- Verified Python output against Linux sha256sum.
- Confirmed identical hashes for unchanged files.
- Modified one character and observed a different hash.
- Tested unreadable file handling using Linux permissions.
- Confirmed the program continued processing other files
  after encountering an unreadable file.

## 8. Understanding SHA-256

SHA-256 is a cryptographic hash function that produces
a 256-bit digest, represented as 64 hexadecimal characters.

It is deterministic: the same input produces the same
hash when using the same algorithm.

Even a small input modification produces a significantly
different digest. This behaviour is known as the
avalanche effect.

Hashing is not encryption because it is not designed
to be reversed to recover the original content.

## 9. Ethical and Legal Considerations

Scanning or attacking systems you do not own or have
written permission to test is illegal.

This tool is designed only to monitor files in your
own test folder or locations for which you have
explicit authorization.

### Chunk-Based File Reading

FileWatch reads files in binary mode (`rb`) and processes them in chunks of 4096 bytes (4 KB) instead of loading the entire file into memory.

**Why use chunks?**

- Reduces memory usage when processing large files.
- Allows files to be processed progressively.
- Makes file hashing more memory-efficient.
- SHA-256 maintains its internal hash state as each chunk is processed.

**How it works:**

1. Open the file in binary mode.
2. Read 4096 bytes at a time.
3. Pass each chunk to `sha256.update()`.
4. Continue until no more data is available.
5. Generate the final hash using `sha256.hexdigest()`.

This approach produces the same SHA-256 hash as reading the complete file at once, while avoiding the need to load the entire file into memory.## 10. Limitations

- The current version calculates hashes but does not
  maintain a trusted baseline automatically.
- It does not continuously monitor files.
- It does not generate real-time security alerts.
- Hash comparisons require a trusted reference hash.

## 11. Future Improvements

- Baseline creation and change detection.
- Continuous file monitoring.
- Automated security alerts.
- Integrity reports and dashboard.

## Author

Eswar D

Cybersecurity Internship - SkillMe
