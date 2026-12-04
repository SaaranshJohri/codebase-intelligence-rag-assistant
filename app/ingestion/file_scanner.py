
from pathlib import Path
from collections import Counter

from app.utils.filters import is_valid_file


def scan_repository(repo_path):

    repo_path = Path(repo_path)

    valid_files = []

    for file_path in repo_path.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.is_symlink():
            continue

        if is_valid_file(file_path):
            valid_files.append(file_path)

    language_counts = Counter(
        file.suffix.lower()
        for file in valid_files
    )

    print("\nRepository Scan Complete")
    print("------------------------")

    print("Total supported files:", len(valid_files))

    print("\nFile Types:")

    for extension, count in language_counts.items():
        print(extension, ":", count)

    return valid_files
