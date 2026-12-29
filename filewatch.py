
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


def main():
    folder = Path("test_folder")

    if not folder.exists():
        print("Error: Test folder does not exist.")
        return

    print("FILEWATCH - SHA-256 FILE INTEGRITY CHECKER")
    print("-" * 50)

    for path in sorted(folder.iterdir()):

        if not path.is_file():
            continue

        try:
            file_hash = hash_file(path)
            print(f"File: {path.name}")
            print(f"SHA-256: {file_hash}")
            print("-" * 50)

        except (FileNotFoundError, PermissionError, OSError) as error:
            print(f"Could not read {path.name}: {error}")


if __name__ == "__main__":
    main()
