import os
import hashlib
import json
from datetime import datetime

MONITORED_FOLDER = "monitored_files"
BASELINE_FILE = "baseline.json"
REPORT_FOLDER = "reports"


def calculate_hash(file_path):
    """Calculate SHA-256 hash of a file."""
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def get_file_hashes():
    """Calculate hashes for all files in the monitored folder."""
    file_hashes = {}

    if not os.path.exists(MONITORED_FOLDER):
        os.makedirs(MONITORED_FOLDER)

    for filename in os.listdir(MONITORED_FOLDER):
        file_path = os.path.join(MONITORED_FOLDER, filename)

        if os.path.isfile(file_path):
            file_hashes[filename] = calculate_hash(file_path)

    return file_hashes


def save_baseline():
    """Create and save the initial file baseline."""
    hashes = get_file_hashes()

    with open(BASELINE_FILE, "w") as file:
        json.dump(hashes, file, indent=4)

    print("\nBaseline created successfully.")
    print(f"Files recorded: {len(hashes)}")


def load_baseline():
    """Load the previously saved baseline."""
    if not os.path.exists(BASELINE_FILE):
        return None

    with open(BASELINE_FILE, "r") as file:
        return json.load(file)


def check_integrity():
    """Compare current files with the saved baseline."""
    baseline = load_baseline()

    if baseline is None:
        print("\nNo baseline found.")
        print("Please create a baseline first.")
        return

    current_hashes = get_file_hashes()

    modified_files = []
    new_files = []
    deleted_files = []

    # Check for modified and deleted files
    for filename, old_hash in baseline.items():
        if filename not in current_hashes:
            deleted_files.append(filename)
        elif current_hashes[filename] != old_hash:
            modified_files.append(filename)

    # Check for new files
    for filename in current_hashes:
        if filename not in baseline:
            new_files.append(filename)

    print("\n" + "=" * 60)
    print("          FILE INTEGRITY MONITOR")
    print("=" * 60)

    print("\n[INTEGRITY ANALYSIS]")
    print("-" * 60)

    if not modified_files and not new_files and not deleted_files:
        print("STATUS: SAFE")
        print("No changes detected.")
    else:
        print("STATUS: WARNING")

        if modified_files:
            print("\nModified files:")
            for filename in modified_files:
                print(f"  - {filename}")

        if new_files:
            print("\nNew files:")
            for filename in new_files:
                print(f"  - {filename}")

        if deleted_files:
            print("\nDeleted files:")
            for filename in deleted_files:
                print(f"  - {filename}")

    generate_report(modified_files, new_files, deleted_files)


def generate_report(modified, new, deleted):
    """Generate a security report."""
    if not os.path.exists(REPORT_FOLDER):
        os.makedirs(REPORT_FOLDER)

    report_path = os.path.join(REPORT_FOLDER, "integrity_report.txt")

    with open(report_path, "w") as report:
        report.write("=" * 60 + "\n")
        report.write("          FILE INTEGRITY SECURITY REPORT\n")
        report.write("=" * 60 + "\n\n")

        report.write(f"Scan time: {datetime.now()}\n\n")

        if not modified and not new and not deleted:
            report.write("STATUS: SAFE\n")
            report.write("No changes were detected.\n")
        else:
            report.write("STATUS: WARNING\n\n")

            if modified:
                report.write("MODIFIED FILES:\n")
                for filename in modified:
                    report.write(f"- {filename}\n")
                report.write("\n")

            if new:
                report.write("NEW FILES:\n")
                for filename in new:
                    report.write(f"- {filename}\n")
                report.write("\n")

            if deleted:
                report.write("DELETED FILES:\n")
                for filename in deleted:
                    report.write(f"- {filename}\n")

    print("\nReport saved to:")
    print(report_path)


def main():
    while True:
        print("\n" + "=" * 60)
        print("             FILE INTEGRITY MONITOR")
        print("=" * 60)

        print("\n1. Create baseline")
        print("2. Check file integrity")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            save_baseline()

        elif choice == "2":
            check_integrity()

        elif choice == "3":
            print("\nExiting program...")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()