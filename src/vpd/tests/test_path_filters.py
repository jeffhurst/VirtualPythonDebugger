from pathlib import Path
from vpd.utils.path_filters import is_ignored_dir, should_skip_path

assert is_ignored_dir(Path(".venv")) is True
assert is_ignored_dir(Path("__pycache__")) is True
assert is_ignored_dir(Path("src")) is False
assert is_ignored_dir(Path("app")) is False
assert is_ignored_dir(Path("tests")) is False

assert should_skip_path(Path(".venv")) is True
assert should_skip_path(Path(".venv/lib/foo.py")) is True
assert should_skip_path(Path("project/.git/config")) is True
assert should_skip_path(Path("src/__pycache__/main.py")) is True

assert should_skip_path(Path("src/main.py")) is False
assert should_skip_path(Path("app/service.py")) is False
assert should_skip_path(Path("tests/test_cli.py")) is False
