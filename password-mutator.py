#!/usr/bin/env python3
from pathlib import Path

COMMON_SUFFIXES = ["", "1", "123", "1234", "!", "2024", "2025", "2026"]

def collect_inputs() -> list[str]:
    print("Write known information.")
    prompts = [
        "First name",
        "Last name",
    ]

    values = []
    for label in prompts:
        word = input(f"{label}: ").strip()

        if word:
            values.append(word)
    return values

def main():
    values = collect_inputs()
    print(values)

if __name__ == "__main__":
    main()