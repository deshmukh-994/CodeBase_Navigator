import os


def normalize_repo_path(path: str) -> str:
    return os.path.abspath(os.path.expanduser(path))
