INTERN ID : CITS8522
# File Integrity Monitor

## 📌 Project Overview

The File Integrity Monitor is a Python-based cybersecurity tool that monitors files for unauthorized or unexpected changes.

The tool uses SHA-256 cryptographic hashing to create a baseline of monitored files. During subsequent scans, the current file hashes are compared with the stored baseline to detect modified, new, or deleted files.

This project demonstrates a basic file integrity monitoring system that can help identify potential file tampering.

## 🎯 Objectives

- Create a baseline of monitored files
- Generate SHA-256 hashes for files
- Compare current files against the baseline
- Detect modified files
- Detect new files
- Detect deleted files
- Generate a security report
- Provide a simple command-line interface

## 🚀 Features

- SHA-256 file hashing
- Baseline creation
- File integrity checking
- Modified file detection
- New file detection
- Deleted file detection
- Automatic security report generation
- Simple command-line interface
- Uses only Python Standard Library modules

## 🛠️ Technologies Used

- Python
- SHA-256
- JSON
- Python Standard Library

## 📁 Project Structure

```text
File-Integrity-Monitor/
│
├── monitored_files/
│   └── test.txt
│
├── reports/
│   └── integrity_report.txt
│
├── .gitignore
├── baseline.json
├── main.py
├── README.md
└── requirements.txt
 ```
## 📄 File Description

| File/Folder | Description |
|---|---|
| `main.py` | Main File Integrity Monitor program |
| `monitored_files/` | Contains files being monitored |
| `reports/` | Stores generated security reports |
| `baseline.json` | Stores the SHA-256 hashes of files in the baseline |
| `integrity_report.txt` | Generated report containing integrity scan results |
| `.gitignore` | Prevents unnecessary files from being uploaded |
| `requirements.txt` | Dependency file; no external packages are required |
| `README.md` | Project documentation |

## ⚙️ Installation

### 1. Install Python

Make sure Python is installed on your system.

Check the Python version:
python --version

2. Clone or download the project

Open the project directory in a terminal.

3. No external packages are required

This project uses only Python Standard Library modules:

os
hashlib
json
datetime

Therefore, no pip install command is required.

▶️ How to Run

Run the program using:

python main.py

The program displays:
```bash
============================================================
             FILE INTEGRITY MONITOR
============================================================
```


1. Create baseline
2. Check file integrity
3. Exit


Enter your choice:
Option 1 — Create Baseline

Select:

1

The program calculates the SHA-256 hash of each file in the monitored_files folder and stores the hashes in:

baseline.json

Example:

Baseline created successfully.
Files recorded: 1
Option 2 — Check File Integrity

Select:

2

The program compares the current files with the stored baseline.

If no changes are detected:

STATUS: SAFE
No changes detected.

A report is also generated in:

reports/integrity_report.txt
Option 3 — Exit

Select:

3

to exit the program.

🔐 How File Integrity Monitoring Works

The system uses SHA-256 hashing.

Step 1 — Baseline

When a baseline is created, the program calculates a SHA-256 hash for each monitored file.

For example:

test.txt → SHA-256 hash

The hash is stored in baseline.json.

Step 2 — Integrity Scan

During a later scan, the program calculates the current hash again.

If the new hash is different from the stored hash, the file has changed.

Original Hash
      ↓
Current Hash
      ↓
Compare
      ↓
Different → Modified File

The system also compares file names to detect newly added and deleted files.

🧪 Security Testing

The project was tested using multiple scenarios.

Test 1 — No Changes

A baseline was created and the files were checked without modification.

Expected result:

STATUS: SAFE
No changes detected.

Result:

PASS ✅
Test 2 — Modified File

The contents of test.txt were changed after creating the baseline.

Expected result:

STATUS: WARNING


Modified files:
  - test.txt

Result:

PASS ✅
Test 3 — New File

A new file was added to the monitored folder after creating the baseline.

Expected result:

STATUS: WARNING


New files:
  - new_file.txt

Result:

PASS ✅
Test 4 — Deleted File

A file that was included in the baseline was deleted.

Expected result:

STATUS: WARNING


Deleted files:
  - test.txt

Result:

PASS ✅

📄 Report Generation

After every integrity scan, the program generates:

reports/integrity_report.txt

The report includes:

Scan time
Integrity status
Modified files
New files
Deleted files

Example:
```bash
============================================================
          FILE INTEGRITY SECURITY REPORT
============================================================
```


Scan time: 2026-08-17 ...


STATUS: WARNING


MODIFIED FILES:
- test.txt


NEW FILES:
- new_file.txt
🛡️ Security Applications

File integrity monitoring can be useful for:

Detecting unauthorized file modifications
Monitoring important configuration files
Identifying unexpected changes
Supporting security investigations
Detecting possible file tampering

This project is a simplified educational implementation of a file integrity monitoring system.

📚 Learning Outcomes

This project demonstrates:

Python programming
File handling
Cryptographic hashing
SHA-256
JSON data storage
File comparison
Security monitoring
Change detection
Report generation
Command-line application development
📊 Project Status

Status: Completed ✅

The File Integrity Monitor was tested for:

No file changes
Modified files
New files
Deleted files

All major detection scenarios were successfully demonstrated.

🔗 GitHub Repository

Add your GitHub repository link here after uploading the project.

👩‍💻 Project Category

Cybersecurity / File Integrity Monitoring

Programming Language: Python
