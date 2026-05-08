"""
hasher.py

Calculates SHA-256 hashes for files in a binary-safe way.
Used by the File Integrity Monitor to establish baselines
and detect file modifications.
"""

import hashlib
from pathlib import Path


def calculate_sha256(file_path):
    """
    Calculate the SHA-256 hash of a file.

    Args:
        file_path (str or Path): Path to the file being hashed.

    Returns:
        str: SHA-256 hash value as a hexadecimal string.

    Raises:
        FileNotFoundError: If the file does not exist.
        IsADirectoryError: If the path points to a directory.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.is_dir():
        raise IsADirectoryError(f"Expected a file, but got a directory: {file_path}")

    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


def hash_file(file_path):
    """
    Wrapper function that returns file path and hash together.

    Args:
        file_path (str or Path): Path to the file.

    Returns:
        dict: File integrity data.
    """

    file_path = Path(file_path)

    return {
        "file_path": str(file_path),
        "sha256": calculate_sha256(file_path)
    }


if __name__ == "__main__":
    # Simple manual test
    test_file = input("Enter file path to hash: ")

    try:
        result = hash_file(test_file)
        print(f"\nFile: {result['file_path']}")
        print(f"SHA-256: {result['sha256']}")

    except Exception as error:
        print(f"Error: {error}")