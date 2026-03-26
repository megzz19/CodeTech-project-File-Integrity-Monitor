# 🔐 File Integrity Monitor (FIM)

A lightweight Python-based **File Integrity Monitoring** tool that detects unauthorized changes to files within a directory. It works by creating a cryptographic baseline of file hashes and then comparing the current state against that baseline to identify **new**, **modified**, or **deleted** files.

---

## 📌 Features

- **SHA-256 Hashing** — Uses industry-standard SHA-256 to generate secure file fingerprints.
- **Baseline Creation** — Scans a target directory and stores file hashes in a JSON baseline file.
- **Change Detection** — Compares the current file state against the baseline to detect:
  - `[NEW]` — Newly added files
  - `[MODIFIED]` — Files whose content has changed
  - `[DELETED]` — Files that have been removed
- **Recursive Scanning** — Monitors all files within nested subdirectories.
- **Graceful Error Handling** — Skips files with permission issues without crashing.

---

## 🛠️ Tech Stack

| Component  | Technology  |
|------------|-------------|
| Language   | Python 3.x  |
| Hashing    | SHA-256 (`hashlib`) |
| Storage    | JSON (`json`) |
| File I/O   | `os` module  |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.6+** installed on your system.
- No external dependencies — uses only Python standard libraries.

### Installation

Clone the repository:

```bash
git clone https://github.com/your-username/file-integrity-monitor.git
cd file-integrity-monitor
```

---

## 📖 Usage

The tool operates in two modes: **baseline** and **monitor**.

### 1. Create a Baseline

Scan a directory and save the initial hash snapshot:

```bash
python fim.py baseline <directory_path>
```

**Example:**

```bash
python fim.py baseline ./test_folder
```

This generates a `baseline.json` file containing SHA-256 hashes of all files in the target directory.

### 2. Monitor for Changes

Compare the current state of the directory against the saved baseline:

```bash
python fim.py monitor <directory_path>
```

**Example:**

```bash
python fim.py monitor ./test_folder
```

### Sample Output

```
[*] Monitoring ./test_folder for changes...

[NEW]      ./test_folder/new_file.txt
[MODIFIED] ./test_folder/config.ini
[DELETED]  ./test_folder/old_notes.txt
```

---

## 📁 Project Structure

```
Intership Cyber Security project 1/
├── fim.py           # Main script — baseline creation & change monitoring
├── baseline.json    # Auto-generated baseline file (created after first run)
└── README.md        # Project documentation
```

---

## ⚙️ How It Works

```
┌─────────────────────────────────┐
│     1. Create Baseline          │
│  Scan directory → Hash files    │
│  → Save hashes to baseline.json│
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│     2. Monitor Changes          │
│  Re-scan directory → Hash files │
│  → Compare with baseline.json   │
└──────────────┬──────────────────┘
               │
     ┌─────────┼─────────┐
     ▼         ▼         ▼
  [NEW]   [MODIFIED]  [DELETED]
```

1. **Baseline Mode** — Walks through the target directory, computes SHA-256 hashes for every file, and stores the results in `baseline.json`.
2. **Monitor Mode** — Re-scans the directory, computes fresh hashes, and compares them against the stored baseline to flag any changes.

---

## 🔒 Use Cases

- **Cybersecurity Auditing** — Detect unauthorized file modifications on servers.
- **Malware Detection** — Identify files tampered with by malicious software.
- **Configuration Management** — Ensure critical config files haven't been altered.
- **Compliance Monitoring** — Meet regulatory requirements for file integrity checks (e.g., PCI-DSS).

---

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Meghana**
*Cyber Security Internship — Project 1*
