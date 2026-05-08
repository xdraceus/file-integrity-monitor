"""
main.py

Main entry point for the File Integrity Monitor.
Allows users to create a known-good baseline and run integrity checks.
"""

from baseline import create_baseline, baseline_exists
from monitor import compare_to_baseline
from reporter import generate_reports


def display_menu():
    print("\nFile Integrity Monitor")
    print("=" * 30)
    print("1. Create new baseline")
    print("2. Run integrity check")
    print("3. Exit")


def run_create_baseline():
    try:
        if baseline_exists():
            confirm = input(
                "A baseline already exists. Overwrite it? (y/n): "
            ).strip().lower()

            if confirm != "y":
                print("Baseline creation cancelled.")
                return

        baseline = create_baseline()

        print("\nBaseline created successfully.")
        print(f"Files baselined: {len(baseline['files'])}")
        print("Saved to: output/baseline.json")

    except Exception as error:
        print(f"\nError creating baseline: {error}")


def run_integrity_check():
    try:
        if not baseline_exists():
            print("\nNo baseline found.")
            print("Create a baseline before running an integrity check.")
            return

        results = compare_to_baseline()
        report_paths = generate_reports(
            results,
            save_json=True,
            save_text=True,
            print_cli=True
        )

        print("\nReports saved:")
        for report_type, path in report_paths.items():
            print(f"- {report_type.upper()}: {path}")

    except Exception as error:
        print(f"\nError running integrity check: {error}")


def main():
    while True:
        display_menu()

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_create_baseline()

        elif choice == "2":
            run_integrity_check()

        elif choice == "3":
            print("\nExiting File Integrity Monitor.")
            break

        else:
            print("\nInvalid option. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()