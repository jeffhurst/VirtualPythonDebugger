from __future__ import annotations

import argparse
from pathlib import Path


PROJECT_MARKERS = (
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    ".git",
)


def resolve_existing_path(path_str: str) -> Path:
    """
    Resolve a user-provided path string into an absolute Path.

    Raises argparse.ArgumentTypeError so argparse/CLI code can display
    clean, readable errors instead of Python tracebacks.
    """
    path = Path(path_str).expanduser()

    try:
        resolved = path.resolve(strict=True)
    except FileNotFoundError:
        raise argparse.ArgumentTypeError(
            f"path does not exist: {path_str}"
        ) from None
    except OSError as exc:
        raise argparse.ArgumentTypeError(
            f"could not resolve path '{path_str}': {exc}"
        ) from None

    return resolved


def resolve_project_root(path_str: str) -> Path:
    """
    Resolve a path and return the nearest project root.

    Rules:
    - If the path is a file, start searching from its parent directory.
    - If the path is a directory, start there.
    - Walk upward looking for common project markers.
    - If no marker is found, return the resolved starting directory.

    This keeps the helper useful now without being too strict.
    """
    resolved = resolve_existing_path(path_str)

    start_dir = resolved.parent if resolved.is_file() else resolved

    for current in (start_dir, *start_dir.parents):
        for marker in PROJECT_MARKERS:
            if (current / marker).exists():
                return current

    return start_dir
