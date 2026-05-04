from __future__ import annotations

import json


def print_json(data: dict) -> None:
    """
    Print a dictionary as readable, indented JSON.

    This keeps CLI output consistent and easy for the future web frontend,
    tests, or other tools to consume.
    """
    print(json.dumps(data, indent=2))
