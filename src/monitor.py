"""
monitor.py

Compares current file hashes against the known-good baseline.
Detects whether files are new, modified, deleted, or unchanged.
"""

from pathlib import Path

from hasher import calculate_sha256
from baseline import load_baseline


MONITORED_DIR = Path("monitored_files")


def scan_current_files(monitored_dir=MONITORED_DIR):
    """
    Scan the monitored directory and calculate current SHA-256 hashes.

    Returns:
        dict: Current files mapped to their SHA-256 hashes.
    """

    monitored_dir = Path(monitored_dir)

    if not monitored_dir.exists():
        raise FileNotFoundError(f"Monitored directory not found: {monitored_dir}")

    current_files = {}

    for file_path in monitored_dir.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(monitored_dir))

            current_files[relative_path] = {
                "sha256": calculate_sha256(file_path),
                "absolute_path": str(file_path.resolve())
            }

    return current_files


def compare_to_baseline(monitored_dir=MONITORED_DIR, baseline_file=None):
    """
    Compare current file hashes against the known-good baseline.

    Detection types:
        - new
        - modified
        - deleted
        - unchanged

    Returns:
        dict: Detection results grouped by status.
    """

    baseline = load_baseline(baseline_file) if baseline_file else load_baseline()
    baseline_files = baseline.get("files", {})
    current_files = scan_current_files(monitored_dir)

    results = {
        "new": [],
        "modified": [],
        "deleted": [],
        "unchanged": []
    }

    # Detect new, modified, and unchanged files
    for relative_path, current_data in current_files.items():
        if relative_path not in baseline_files:
            results["new"].append({
                "file_path": relative_path,
                "current_hash": current_data["sha256"]
            })

        else:
            baseline_hash = baseline_files[relative_path]["sha256"]
            current_hash = current_data["sha256"]

            if current_hash != baseline_hash:
                results["modified"].append({
                    "file_path": relative_path,
                    "baseline_hash": baseline_hash,
                    "current_hash": current_hash
                })
            else:
                results["unchanged"].append({
                    "file_path": relative_path,
                    "hash": current_hash
                })

    # Detect deleted files
    for relative_path, baseline_data in baseline_files.items():
        if relative_path not in current_files:
            results["deleted"].append({
                "file_path": relative_path,
                "baseline_hash": baseline_data["sha256"]
            })

    return results


def summarize_results(results):
    """
    Create a simple summary of monitor findings.

    Args:
        results (dict): Output from compare_to_baseline().

    Returns:
        dict: Count summary of each detection type.
    """

    return {
        "new": len(results.get("new", [])),
        "modified": len(results.get("modified", [])),
        "deleted": len(results.get("deleted", [])),
        "unchanged": len(results.get("unchanged", []))
    }


if __name__ == "__main__":
    try:
        results = compare_to_baseline()
        summary = summarize_results(results)

        print("File Integrity Monitor Results")
        print("-" * 35)

        for status, count in summary.items():
            print(f"{status.title()}: {count}")

        print("\nDetailed Findings:")

        for status, files in results.items():
            if files:
                print(f"\n{status.upper()} FILES:")
                for file_data in files:
                    print(f"- {file_data['file_path']}")

    except Exception as error:
        print(f"Error: {error}")