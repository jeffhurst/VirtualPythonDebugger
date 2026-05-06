from pathlib import Path


IGNORED_DIR_NAMES: frozenset[str] = frozenset(
    {
        ".venv",
        "venv",
        "env",
        "__pycache__",
        ".git",
        ".pytest_cache",
        "build",
        "dist",
        ".mypy_cache",
        ".ruff_cache",
    }
)


def is_ignored_dir(path: Path) -> bool:
    """
    Return True if this Path's final directory name is one we ignore.

    Examples:
        Path(".venv")      -> True
        Path("src")        -> False
        Path("app")        -> False
        Path("__pycache__")-> True
    """
    return path.name in IGNORED_DIR_NAMES


def should_skip_path(path: Path) -> bool:
    """
    Return True if this path is inside any ignored directory.

    This catches both:

        .venv/
        .venv/lib/site-packages/foo.py

    and:

        project/.git/config
        project/src/__pycache__/module.py
    """
    return any(part in IGNORED_DIR_NAMES for part in path.parts)
