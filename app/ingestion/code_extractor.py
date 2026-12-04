
from pathlib import Path


def extract_code(files, repo_path):

    repo_path = Path(repo_path)

    extracted_data = []

    for file_path in files:

        try:
            content = file_path.read_text(
                encoding="utf-8"
            )

            if "\x00" in content:
                continue

            relative_path = file_path.relative_to(repo_path)

            file_data = {
                "file_path": str(relative_path),
                "extension": file_path.suffix.lower(),
                "line_count": len(content.splitlines()),
                "content": content
            }

            extracted_data.append(file_data)

        except (UnicodeDecodeError, OSError):
            print(f"Skipping unreadable file: {file_path}")

    print("\nCode Extraction Complete")
    print("Files extracted:", len(extracted_data))

    return extracted_data
