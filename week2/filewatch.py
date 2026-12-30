import  json
import hashlib
from pathlib import Path


def hash_file(path):
    """Calculate the SHA-256 hash of a file."""

    sha256 = hashlib.sha256()

    with open(path, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            sha256.update(chunk)

    return sha256.hexdigest()

def build_snapshot(folder):
    """Build a dictionary of relative file paths and SHA-256 hashes."""

    snapshot = {}

    for path in folder.rglob("*"):

        if not path.is_file():
            continue

        relative_path = path.relative_to(folder).as_posix()

        try:
            file_hash = hash_file(path)
            snapshot[relative_path] = file_hash

        except (FileNotFoundError, PermissionError, OSError) as error:
            print(f"Could not read {relative_path}: {error}")

    return snapshot

def save_baseline(snapshot, baseline_path):
    """Save the file snapshot into a JSON baseline file."""

    with open(baseline_path, "w") as file:
        json.dump(snapshot, file, indent=4)

    print(f"Baseline saved successfully: {baseline_path}")

def load_baseline(baseline_path):
    """Load the saved file snapshot from a JSON file."""

    with open(baseline_path, "r") as file:
        snapshot = json.load(file)

    return snapshot

def compare_snapshots(baseline, current):
    """Compare two snapshots and identify file changes."""

    added = current.keys() - baseline.keys()

    deleted = baseline.keys() - current.keys()

    modified = {
        path
        for path in current.keys() & baseline.keys()
        if current[path] != baseline[path]
    }

    return added, modified, deleted

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="FileWatch - File Integrity Monitor"
    )

    parser.add_argument(
        "command",
        choices=["baseline", "check"],
        help="Choose baseline or check"
    )

    args = parser.parse_args()

    folder = Path("test_folder")
    baseline_path = Path("baseline.json")

    if not folder.exists():
        print("Error: Test folder does not exist.")
        return

    print("FILEWATCH - SHA-256 FILE INTEGRITY CHECKER")
    print("-" * 50)

    if args.command == "baseline":

        snapshot = build_snapshot(folder)
        save_baseline(snapshot, baseline_path)

    elif args.command == "check":

        if not baseline_path.exists():
            print("Error: Baseline not found. Run baseline first.")
            return

        baseline = load_baseline(baseline_path)
        current = build_snapshot(folder)

        added, modified, deleted = compare_snapshots(
            baseline, current
        )

        print("\nADDED FILES:")
        for path in sorted(added):
            print(f"+ {path}")

        print("\nMODIFIED FILES:")
        for path in sorted(modified):
            print(f"* {path}")

        print("\nDELETED FILES:")
        for path in sorted(deleted):
            print(f"- {path}")

        if not added and not modified and not deleted:
            print("\nNo changes detected.")

        print("\nIntegrity check completed.")


if __name__ == "__main__":
    main()
