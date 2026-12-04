
IGNORED_DIRECTORIES = {
    ".git",
    "__pycache__",
    "node_modules",
    "venv",
    ".venv",
    "env",
    "dist",
    "build",
    ".idea",
    ".vscode",
    ".next",
    "coverage"
}

IGNORED_FILES = {
    ".env",
    ".env.local",
    ".env.production",
    "id_rsa",
    "id_ed25519"
}

SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx",
    ".java", ".cpp", ".c", ".h", ".hpp",
    ".go", ".rs", ".php", ".rb", ".swift",
    ".kt", ".html", ".css", ".sql",
    ".json", ".yaml", ".yml", ".toml",
    ".md", ".txt"
}

MAX_FILE_SIZE = 1_000_000


def is_valid_file(file_path):
    path = file_path

    if any(part.lower() in IGNORED_DIRECTORIES
           for part in path.parts):
        return False

    if path.name.lower() in IGNORED_FILES:
        return False

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        return False

    if path.stat().st_size > MAX_FILE_SIZE:
        return False

    return True
