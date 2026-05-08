"""
reporter.py

Generates CLI, JSON, and text reports for File Integrity Monitor results.
"""

import json
from pathlib import Path
from datetime import datetime


OUTPUT_DIR = Path("output")


def generate_summary(results):
    """
    Generate count summary from monitor results.
    """

    return {
        "new": len(results.get("new", [])),
        "modified": len(results.get("modified", [])),
        "deleted": len(results.get("deleted", [])),
        "unchanged": len(results.get("unchanged", [])),
        "total_checked": sum(len(files) for files in results.values())
    }


def print_cli_report(results):
    """
    Print monitor results to the terminal.
    """

    summary = generate_summary(results)

    print("\nFile Integrity Monitor Report")
    print("=" * 40)
    print(f"Generated At: {datetime.now().isoformat(timespec='seconds')}")
    print("-" * 40)

    print(f"New Files:       {summary['new']}")
    print(f"Modified Files:  {summary['modified']}")
    print(f"Deleted Files:   {summary['deleted']}")
    print(f"Unchanged Files: {summary['unchanged']}")
    print(f"Total Checked:   {summary['total_checked']}")

    print("\nDetailed Findings")
    print("-" * 40)

    for status in ["new", "modified", "deleted", "unchanged"]:
        files = results.get(status, [])

        print(f"\n{status.upper()} FILES ({len(files)})")

        if not files:
            print("None")
            continue

        for file_data in files:
            print(f"- {file_data.get('file_path', 'Unknown file')}")

            if status == "modified":
                print(f"  Baseline Hash: {file_data.get('baseline_hash')}")
                print(f"  Current Hash:  {file_data.get('current_hash')}")

            elif status == "new":
                print(f"  Current Hash:  {file_data.get('current_hash')}")

            elif status == "deleted":
                print(f"  Baseline Hash: {file_data.get('baseline_hash')}")

            elif status == "unchanged":
                print(f"  Hash:          {file_data.get('hash')}")


def save_json_report(results, output_dir=OUTPUT_DIR):
    """
    Save monitor results as a JSON report.

    Returns:
        Path: Path to the saved JSON report.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = output_dir / f"fim_report_{timestamp}.json"

    report_data = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "summary": generate_summary(results),
        "findings": results
    }

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report_data, file, indent=4)

    return report_path


def save_text_report(results, output_dir=OUTPUT_DIR):
    """
    Save monitor results as a readable text report.

    Returns:
        Path: Path to the saved text report.
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = output_dir / f"fim_report_{timestamp}.txt"

    summary = generate_summary(results)

    with open(report_path, "w", encoding="utf-8") as file:
        file.write("File Integrity Monitor Report\n")
        file.write("=" * 40 + "\n")
        file.write(f"Generated At: {datetime.now().isoformat(timespec='seconds')}\n")
        file.write("-" * 40 + "\n\n")

        file.write(f"New Files:       {summary['new']}\n")
        file.write(f"Modified Files:  {summary['modified']}\n")
        file.write(f"Deleted Files:   {summary['deleted']}\n")
        file.write(f"Unchanged Files: {summary['unchanged']}\n")
        file.write(f"Total Checked:   {summary['total_checked']}\n")

        file.write("\nDetailed Findings\n")
        file.write("-" * 40 + "\n")

        for status in ["new", "modified", "deleted", "unchanged"]:
            files = results.get(status, [])

            file.write(f"\n{status.upper()} FILES ({len(files)})\n")

            if not files:
                file.write("None\n")
                continue

            for file_data in files:
                file.write(f"- {file_data.get('file_path', 'Unknown file')}\n")

                if status == "modified":
                    file.write(f"  Baseline Hash: {file_data.get('baseline_hash')}\n")
                    file.write(f"  Current Hash:  {file_data.get('current_hash')}\n")

                elif status == "new":
                    file.write(f"  Current Hash:  {file_data.get('current_hash')}\n")

                elif status == "deleted":
                    file.write(f"  Baseline Hash: {file_data.get('baseline_hash')}\n")

                elif status == "unchanged":
                    file.write(f"  Hash:          {file_data.get('hash')}\n")

    return report_path


def generate_reports(results, save_json=True, save_text=True, print_cli=True):
    """
    Generate selected report outputs.

    Returns:
        dict: Paths to saved reports.
    """

    report_paths = {}

    if print_cli:
        print_cli_report(results)

    if save_json:
        report_paths["json"] = str(save_json_report(results))

    if save_text:
        report_paths["text"] = str(save_text_report(results))

    return report_paths


if __name__ == "__main__":
    # Demo test data
    sample_results = {
        "new": [
            {
                "file_path": "logs/new_file.log",
                "current_hash": "abc123"
            }
        ],
        "modified": [
            {
                "file_path": "text/server_config.txt",
                "baseline_hash": "oldhash123",
                "current_hash": "newhash456"
            }
        ],
        "deleted": [
            {
                "file_path": "images/old_badge.png",
                "baseline_hash": "deletedhash789"
            }
        ],
        "unchanged": [
            {
                "file_path": "logs/auth.log",
                "hash": "samehash000"
            }
        ]
    }

    paths = generate_reports(sample_results)

    print("\nReports saved:")
    for report_type, path in paths.items():
        print(f"{report_type.upper()}: {path}")