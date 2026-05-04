from __future__ import annotations

import argparse
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path


def get_version() -> str:
    """
    Return the installed package version.

    This reads from pyproject.toml metadata after the package is installed.
    If the package is not installed yet, we fall back to a dev version.
    """
    try:
        return version("vpd")
    except PackageNotFoundError:
        return "0.0.0-dev"


def handle_version(args: argparse.Namespace) -> int:
    print(f"vpd {get_version()}")
    return 0


def handle_index(args: argparse.Namespace) -> int:
    target = args.path.resolve()

    print(f"[vpd] indexing project: {target}")

    # TODO: Later this will call the real indexer.
    # Example:
    # from vpd.indexer import index_project
    # index_project(target)

    return 0


def handle_trace(args: argparse.Namespace) -> int:
    target = args.file.resolve()

    print(f"[vpd] tracing file: {target}")

    # TODO: Later this will call the real tracer.
    # Example:
    # from vpd.tracer import trace_file
    # trace_file(target)

    return 0


def handle_inspect(args: argparse.Namespace) -> int:
    target = args.path.resolve()

    print(f"[vpd] inspecting project: {target}")

    # TODO: Later this will call the real inspector.
    # Example:
    # from vpd.inspector import inspect_project
    # inspect_project(target)

    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vpd",
        description="Visual Project Debugger CLI",
    )

    subparsers = parser.add_subparsers(
        dest="command",
        metavar="command",
        required=True,
    )

    # vpd version
    version_parser = subparsers.add_parser(
        "version",
        help="Show the installed VPD version.",
    )
    version_parser.set_defaults(func=handle_version)

    # vpd index .
    index_parser = subparsers.add_parser(
        "index",
        help="Index a project directory.",
    )
    index_parser.add_argument(
        "path",
        type=Path,
        help="Path to the project directory to index.",
    )
    index_parser.set_defaults(func=handle_index)

    # vpd trace main.py
    trace_parser = subparsers.add_parser(
        "trace",
        help="Trace a Python file.",
    )
    trace_parser.add_argument(
        "file",
        type=Path,
        help="Python file to trace.",
    )
    trace_parser.set_defaults(func=handle_trace)

    # vpd inspect .
    inspect_parser = subparsers.add_parser(
        "inspect",
        help="Inspect a project directory.",
    )
    inspect_parser.add_argument(
        "path",
        type=Path,
        help="Path to the project directory to inspect.",
    )
    inspect_parser.set_defaults(func=handle_inspect)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
