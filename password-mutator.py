#!/usr/bin/env python3
from pathlib import Path

COMMON_SUFFIXES = ["", "1", "123", "1234", "!", "!!", "2024", "2025", "2026"]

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


def case_variants(word: str) -> list[str]:
    variants = [
        word.lower(),
        word.upper(),
        word.capitalize(),
    ]
    # Bevara ordningen och ta bort dubbletter (t.ex. om "123" eller "LEON" redan matchar)
    return list(dict.fromkeys(variants))


def generate_passwords(values: list[str]) -> list[str]:
    passwords: list[str] = []

    for value in values:
        for variant in case_variants(value):
            for suffix in COMMON_SUFFIXES:
                passwords.append(f"{variant}{suffix}")

    return list(dict.fromkeys(passwords))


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