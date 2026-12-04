
import re
from pathlib import Path
from urllib.parse import urlparse

from git import Repo


REPOSITORY_DIR = Path("data/repositories")


def validate_github_url(url: str):
    parsed = urlparse(url.strip())

    if parsed.scheme != "https":
        raise ValueError("Only HTTPS GitHub URLs are allowed")

    if parsed.hostname != "github.com":
        raise ValueError("Only github.com repositories are supported")

    if parsed.username or parsed.password:
        raise ValueError("Credentials in repository URLs are not allowed")

    match = re.fullmatch(
        r"/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?:\.git)?/?",
        parsed.path
    )

    if not match:
        raise ValueError("Invalid GitHub repository URL")

    owner, name = match.groups()
    return owner, name


def clone_repository(url: str):
    owner, name = validate_github_url(url)

    target = REPOSITORY_DIR / f"{owner}_{name}"

    if target.exists():
        print("Repository already exists. Reusing local copy.")
        return target

    target.parent.mkdir(parents=True, exist_ok=True)

    print(f"Cloning {owner}/{name}...")

    Repo.clone_from(
        url,
        target,
        depth=1,
        single_branch=True,
        no_tags=True
    )

    print("Repository cloned successfully!")

    return target
