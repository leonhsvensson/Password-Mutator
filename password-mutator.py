#!/usr/bin/env python3
"""Generate password candidates from known information for authorized security testing.

For personal use or testing with written authorization only. Do not use this tool
against third-party systems or accounts without explicit written permission.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

COMMON_SUFFIXES = ["", "1", "123", "1234", "!", "!!", "2024", "2025", "2026"]
MAX_LINE_LENGTH = 200
MAX_VALUES = 50
MAX_PASSWORDS = 1000


def check_environment() -> None:
    """Verify Python version and OS before reading input."""
    if sys.version_info < (3, 10):
        sys.exit("Error: Python 3.10 or newer is required.")
    if sys.platform not in ("linux", "darwin", "win32"):
        sys.exit("Error: only Linux, macOS, and Windows are supported.")


def collect_inputs() -> list[str]:
    """Read known words from stdin until an empty line, enforcing input limits.

    Splits each line on commas/spaces and returns values in the order entered.
    Returns an empty list if a line is too long; stops at MAX_VALUES otherwise.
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
            print(f"Error: input line exceeds {MAX_LINE_LENGTH} characters; stopping.")
            return []

        # Split on commas/spaces if several values are entered on one line.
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
    # Preserve order and remove duplicates (e.g. "123" or "LEON" already match).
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
    """Ask for the destination file name, or return None to cancel / on bad input."""
    try:
        raw = input("File name to save candidates (press Enter to cancel): ").strip()
    except EOFError:
        return None

    if not raw:
        return None
    if len(raw) > MAX_LINE_LENGTH:
        print(f"Error: file name exceeds {MAX_LINE_LENGTH} characters.")
        return None
    return Path(raw)


def write_passwords(output: Path, passwords: list[str]) -> bool:
    """Write candidates to a new UTF-8 file, one per line, without overwriting.

    Reports errors (existing file, permissions, encoding) to stdout instead of
    raising, and returns True only when the file was written successfully.
    """
    try:
        # Mode "x" creates the file only if it does not already exist.
        with output.open("x", encoding="utf-8", newline="\n") as handle:
            for password in passwords:
                handle.write(f"{password}\n")
    except FileExistsError:
        print(f"Error: output file already exists: {output}")
        return False
    except OSError as exc:
        detail = exc.strerror or "unknown error"
        print(f"Error: could not write output file: {detail}")
        return False
    except UnicodeError:
        print("Error: could not encode candidates as UTF-8.")
        return False
    print(f"Wrote {len(passwords)} candidates to {output}.")
    return True


def main() -> None:
    """Run the interactive flow: collect inputs, show candidates, optionally save."""
    parser = argparse.ArgumentParser(
        description="Display password variants locally. For personal use or testing "
        "with written authorization only.",
        epilog="Run without arguments for interactive mode. Separate words with "
        "spaces or commas and submit a blank line to finish. Saving is optional.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--stats", action="store_true",
        help="report the number of unique candidates generated",
    )
    parser.add_argument(
        "--quiet", action="store_true",
        help="do not print candidates; prompt to save them to a file instead",
    )
    args = parser.parse_args()
    check_environment()
    values = collect_inputs()
    if not values:
        print("No values entered.")

    passwords, truncated = generate_passwords(values)
    if truncated:
        print(f"Limit reached: keeping first {MAX_PASSWORDS} unique candidates.")

    if not args.quiet:
        for password in passwords:
            print(password)

    if args.stats:
        sys.stdout.flush()
        print(f"Total unique candidates: {len(passwords)}", file=sys.stderr)

    if not passwords:
        return

    if args.quiet:
        output = ask_output_path()
        if output is None:
            print("Save cancelled.")
            return
        write_passwords(output, passwords)
        return

    if ask_yes_no("Save these candidates to a text file? (Y/N): "):
        output = ask_output_path()
        if output is not None:
            write_passwords(output, passwords)


if __name__ == "__main__":
    main()
