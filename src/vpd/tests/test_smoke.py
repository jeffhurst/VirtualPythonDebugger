import shutil
import subprocess
import sys


def run_command(args: list[str]) -> subprocess.CompletedProcess[str]:
    """
    Run a CLI command and capture its output.

    We capture both stdout and stderr because different CLI libraries
    sometimes print help text to different streams.
    """
    return subprocess.run(
        args,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=10,
    )


def assert_command_succeeded(result: subprocess.CompletedProcess[str]) -> None:
    """
    Assert that a command exited successfully.

    If it failed, show stdout and stderr so the failure is easy to debug.
    """
    assert result.returncode == 0, (
        f"Command failed with exit code {result.returncode}\n\n"
        f"STDOUT:\n{result.stdout}\n\n"
        f"STDERR:\n{result.stderr}"
    )


def get_vpd_command() -> str:
    """
    Find the installed `vpd` command.

    This depends on running:
        python -m pip install -e .
    """
    command = shutil.which("vpd")

    assert command is not None, (
        "Could not find the `vpd` command.\n"
        "Run this from the project root first:\n\n"
        "    python -m pip install -e ."
    )

    return command


def test_vpd_help() -> None:
    command = get_vpd_command()

    result = run_command([command, "--help"])

    assert_command_succeeded(result)

    output = result.stdout + result.stderr

    assert "usage" in output.lower()
    assert "vpd" in output.lower()


def test_vpd_version() -> None:
    command = get_vpd_command()

    result = run_command([command, "version"])

    assert_command_succeeded(result)

    output = result.stdout + result.stderr

    assert output.strip() != ""
    assert "version" in output.lower() or any(char.isdigit() for char in output)


def test_python_module_help() -> None:
    result = run_command([sys.executable, "-m", "vpd", "--help"])

    assert_command_succeeded(result)

    output = result.stdout + result.stderr

    assert "usage" in output.lower()
    assert "vpd" in output.lower()
