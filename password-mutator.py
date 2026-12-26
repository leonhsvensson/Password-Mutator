#!/usr/bin/env python3
from pathlib import Path

COMMON_SUFFIXES = ["", "1", "123", "1234", "!", "2024", "2025", "2026"]

def collect_inputs() -> list[str]:
    print("Write known information (press Enter on an empty line to finish):")
    values: list[str] = []

    while True:
        try:
            raw = input("> ").strip()
        except EOFError:
            break

        if not raw:
            break

        # Dela upp på kommatecken/mellanslag om du skriver flera saker på en rad
        parts = [part.strip() for part in raw.replace(",", " ").split() if part.strip()]
        values.extend(parts)

    return values


def generate_passwords(values: list[str]) -> list[str]:
    passwords = []
    for value in values:
        for suffix in COMMON_SUFFIXES:
            passwords.append(f"{value}{suffix}")
    return passwords

def main():
    values = collect_inputs()
    if not values:
        print("No values entered.")
        return

    passwords = generate_passwords(values)
    for password in passwords:
        print(password)

if __name__ == "__main__":
    main()