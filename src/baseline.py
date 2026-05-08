"""
baseline.py

Creates and loads a known-good file integrity baseline.
The baseline stores SHA-256 hashes for monitored files.
"""

import json
from pathlib import Path
from datetime import datetime

from hasher import calculate_sha256


BASELINE_FILE = Path("output/baseline.json")
MONITORED_DIR = Path("monitored_files")


def create_baseline(monitored_dir=MONITORED_DIR, baseline_file=BASELINE_FILE):
    """
    Create a known-good baseline of all files in the monitored directory.

    Args:
        monitored_dir (str or Path): Directory containing files to monitor.
        baseline_file (str or Path): Location where baseline JSON will be saved.

    Returns:
        dict: Baseline data containing file paths and hashes.
    """

    monitored_dir = Path(monitored_dir)
    baseline_file = Path(baseline_file)

    if not monitored_dir.exists():
        raise FileNotFoundError(f"Monitored directory not found: {monitored_dir}")

    baseline = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "algorithm": "SHA-256",
        "files": {}
    }

    for file_path in monitored_dir.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(monitored_dir))

            baseline["files"][relative_path] = {
                "sha256": calculate_sha256(file_path),
                "absolute_path": str(file_path.resolve())
            }

    baseline_file.parent.mkdir(parents=True, exist_ok=True)

    with open(baseline_file, "w", encoding="utf-8") as file:
        json.dump(baseline, file, indent=4)

    return baseline


def load_baseline(baseline_file=BASELINE_FILE):
    """
    Load an existing known-good baseline.

    Args:
        baseline_file (str or Path): Path to the baseline JSON file.

    Returns:
        dict: Loaded baseline data.
    """

    baseline_file = Path(baseline_file)

    if not baseline_file.exists():
        raise FileNotFoundError(f"Baseline file not found: {baseline_file}")

    with open(baseline_file, "r", encoding="utf-8") as file:
        return json.load(file)


def baseline_exists(baseline_file=BASELINE_FILE):
    """
    Check whether a baseline file already exists.

    Args:
        baseline_file (str or Path): Path to the baseline JSON file.

    Returns:
        bool: True if baseline exists, otherwise False.
    """

    return Path(baseline_file).exists()


if __name__ == "__main__":
    try:
        baseline = create_baseline()
        print("Baseline created successfully.")
        print(f"Files baselined: {len(baseline['files'])}")
        print(f"Baseline saved to: {BASELINE_FILE}")

    except Exception as error:
        print(f"Error: {error}")