#!/usr/bin/env python3
"""Generate password candidates from known information for authorized security testing.

For personal use or testing with written authorization only. Do not use this tool
against third-party systems or accounts without explicit written permission.
Requires Python 3.10+ on Linux, macOS, or Windows; standard library only.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

SUPPORTED_PLATFORMS = frozenset({"linux", "darwin", "win32"})
COMMON_SUFFIXES = ["", "1", "123", "1234", "!", "!!", "2024", "2025", "2026"]
MAX_LINE_LENGTH = 200
MAX_VALUES = 50
MAX_PASSWORDS = 1000

EXIT_MISSING_INPUT = 1
EXIT_INVALID_INPUT = 2
EXIT_ENVIRONMENT = 3
EXIT_WRITE_FAILURE = 4
EXIT_INTERRUPTED = 130


def error(message: str, code: int) -> int:
    """Print an ASCII-safe error message to stderr and return its exit code."""
    print(f"Error: {message}", file=sys.stderr)
    return code


def check_environment() -> int:
    """Verify Python version and OS before reading any input."""
    if sys.version_info < (3, 10):
        return error("Python 3.10 or newer is required.", EXIT_ENVIRONMENT)
    if sys.platform not in SUPPORTED_PLATFORMS:
        supported = ", ".join(sorted(SUPPORTED_PLATFORMS))
        return error(f"unsupported OS {sys.platform!a}; supported: {supported}.", EXIT_ENVIRONMENT)
    return 0


def collect_inputs() -> list[str]:
    """Read known words from stdin until an empty line, enforcing input limits.

    Splits each line on commas/spaces and returns values in the order entered.
    Raises ValueError if a line is too long; stops at MAX_VALUES otherwise.
    """
    print("Write known information (press Enter on an empty line to finish):")
    values: list[str] = []

    while True:
        try:
            raw = input("> ").strip()
        except EOFError:
            break

        if not raw:
            break

        if len(raw) > MAX_LINE_LENGTH:
            raise ValueError(f"input line exceeds {MAX_LINE_LENGTH} characters.")

        # Dela upp på kommatecken/mellanslag om du skriver flera saker på en rad
        parts = [part.strip() for part in raw.replace(",", " ").split() if part.strip()]
        if len(values) + len(parts) > MAX_VALUES:
            remaining = MAX_VALUES - len(values)
            if remaining > 0:
                values.extend(parts[:remaining])
            print(f"Limit reached: at most {MAX_VALUES} values are collected.")
            break

        values.extend(parts)

    return values


def case_variants(word: str) -> list[str]:
    """Return lowercase, uppercase, and capitalized forms without duplicates."""
    variants = [
        word.lower(),
        word.upper(),
        word.capitalize(),
    ]
    # Bevara ordningen och ta bort dubbletter (t.ex. om "123" eller "LEON" redan matchar)
    return list(dict.fromkeys(variants))


def generate_passwords(values: list[str]) -> tuple[list[str], bool]:
    """Build unique case/suffix candidates in deterministic order, capped at MAX_PASSWORDS.

    Returns the candidate list and a flag telling whether the cap truncated it.
    """
    passwords: list[str] = []

    for value in values:
        for variant in case_variants(value):
            for suffix in COMMON_SUFFIXES:
                passwords.append(f"{variant}{suffix}")

    # dict.fromkeys removes duplicates while preserving first-seen order.
    passwords = list(dict.fromkeys(passwords))
    truncated = len(passwords) > MAX_PASSWORDS
    return passwords[:MAX_PASSWORDS], truncated


def ask_yes_no(prompt: str) -> bool:
    """Ask for a Y/N answer, returning True for yes.

    Re-prompts on anything else; empty input or EOF is treated as no.
    """
    while True:
        try:
            answer = input(prompt).strip().lower()
        except EOFError:
            return False

        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no", ""):
            return False
        print("Please answer Y or N.")


def ask_output_path() -> Path | None:
    """Ask for the destination file name, or return None to cancel / on EOF."""
    try:
        raw = input("File name (press Enter to cancel): ").strip()
    except EOFError:
        return None

    if not raw:
        return None
    if len(raw) > MAX_LINE_LENGTH:
        raise ValueError(f"file name exceeds {MAX_LINE_LENGTH} characters.")
    return Path(raw)


def write_passwords(output: Path, passwords: list[str]) -> int:
    """Write candidates to a new UTF-8 file, one per line, without overwriting.

    Reports errors (existing file, permissions, invalid path, encoding) to stderr
    and returns 0 on success or EXIT_WRITE_FAILURE on failure.
    """
    parent = output.parent
    try:
        if not parent.is_dir():
            return error(f"destination directory does not exist: {str(parent)!a}", EXIT_WRITE_FAILURE)
        if not os.access(parent, os.W_OK):
            return error(f"permission denied for destination directory: {str(parent)!a}", EXIT_WRITE_FAILURE)
        if output.is_dir():
            return error(f"invalid output path: {str(output)!a}", EXIT_WRITE_FAILURE)
        # Mode "x" creates the file only if it does not already exist.
        with output.open("x", encoding="utf-8", newline="\n") as handle:
            for password in passwords:
                handle.write(f"{password}\n")
    except FileExistsError:
        return error(f"output file already exists: {str(output)!a}", EXIT_WRITE_FAILURE)
    except PermissionError:
        return error(f"permission denied: {str(output)!a}", EXIT_WRITE_FAILURE)
    except (IsADirectoryError, NotADirectoryError, ValueError):
        return error(f"invalid output path: {str(output)!a}", EXIT_WRITE_FAILURE)
    except (OSError, UnicodeError) as exc:
        detail = getattr(exc, "strerror", None) or "encoding or write failed"
        return error(f"could not write output file: {detail}", EXIT_WRITE_FAILURE)
    print(f"Wrote {len(passwords)} candidates to {str(output)!a}.")
    return 0


def main() -> int:
    """Verify environment, collect inputs, print candidates, optionally save."""
    status = check_environment()
    if status:
        return status
    try:
        values = collect_inputs()
        if not values:
            return error("no values entered.", EXIT_MISSING_INPUT)

        passwords, truncated = generate_passwords(values)
        if truncated:
            print(f"Limit reached: keeping first {MAX_PASSWORDS} unique candidates.")

        for password in passwords:
            print(password)

        if ask_yes_no("Save these candidates to a text file? (Y/N): "):
            output = ask_output_path()
            if output is not None:
                return write_passwords(output, passwords)
        return 0
    except UnicodeError:
        return error("input/output encoding is not supported; use UTF-8.", EXIT_INVALID_INPUT)
    except ValueError as exc:
        return error(str(exc), EXIT_INVALID_INPUT)
    except KeyboardInterrupt:
        return error("interrupted.", EXIT_INTERRUPTED)


if __name__ == "__main__":
    sys.exit(main())
