import hashlib
import os
import json
import sys

# Configuration
BASELINE_FILE = "baseline.json"

def calculate_hash(file_path):
    """Generates a SHA-256 hash for a given file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(file_path, "rb") as f:
            # Read in 4KB chunks
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except (PermissionError, FileNotFoundError):
        return None

def create_baseline(directory):
    """Scans a directory and saves file hashes to a JSON file."""
    print(f"[*] Creating baseline for: {directory}...")
    baseline = {}
    
    for root, _, files in os.walk(directory):
        for name in files:
            full_path = os.path.join(root, name)
            file_hash = calculate_hash(full_path)
            if file_hash:
                baseline[full_path] = file_hash
                
    with open(BASELINE_FILE, "w") as f:
        json.dump(baseline, f, indent=4)
    print(f"[+] Baseline saved to {BASELINE_FILE}")

def monitor_changes(directory):
    """Compares current file states against the saved baseline."""
    if not os.path.exists(BASELINE_FILE):
        print("[!] Error: No baseline found. Run with --baseline first.")
        return

    with open(BASELINE_FILE, "r") as f:
        baseline = json.load(f)

    current_files = {}
    print(f"[*] Monitoring {directory} for changes...\n")

    # Scan current state
    for root, _, files in os.walk(directory):
        for name in files:
            full_path = os.path.join(root, name)
            file_hash = calculate_hash(full_path)
            if file_hash:
                current_files[full_path] = file_hash

    # Check for Modified and New files
    for path, current_hash in current_files.items():
        if path not in baseline:
            print(f"[NEW]      {path}")
        elif baseline[path] != current_hash:
            print(f"[MODIFIED] {path}")

    # Check for Deleted files
    for path in baseline:
        if path not in current_files:
            print(f"[DELETED]  {path}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python fim.py [monitor/baseline] [directory_path]")
        sys.exit(1)

    mode = sys.argv[1].lower()
    target_dir = sys.argv[2]

    if mode == "baseline":
        create_baseline(target_dir)
    elif mode == "monitor":
        monitor_changes(target_dir)
    else:
        print("Invalid mode. Use 'baseline' or 'monitor'.")