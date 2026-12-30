# Password-Mutator

> **Authorization notice:** For personal use or testing with written authorization only. Do not use this tool against third-party systems or accounts without explicit written permission.

## 1. Purpose and Goal of the Script

The long-term goal of `password-mutator` is to support **authorized security testing** by generating predictable password variants from known information, entirely **locally**. It is built for security professionals who have written authorization and need quick, auditable candidate lists, for example when checking their own accounts or an engagement covered by a signed agreement.

The script must never be used to target other people's systems, accounts, or credentials without explicit authorization. To keep runs predictable and safe, it works offline with only the Python standard library, produces candidates in a deterministic order without duplicates, enforces input and output limits, and never persists the entered values.

## 2. Flowchart of the Script's Logic

```mermaid
flowchart TD
    A[Check the environment] --> B[Read and validate input]
    B --> C[Generate unique candidates within the limit]
    C --> D[Print results]
    D --> E{Save results?}
    E -->|No| F[Finish without saving]
    E -->|Yes| G[Ask for a file name]
    G -->|Blank| H[Cancel saving]
    G -->|Provided| I[Try to create a new file]
```

In text, the flow is:

1. **Start** — parse command-line flags and check the environment (Python 3.10+ on Linux, macOS, or Windows).
2. **Collect known words** — read space- or comma-separated values from stdin until an empty line (maximum 200 characters per line and 50 values).
3. **Generate variants** — for each value, combine lowercase, UPPERCASE, and Capitalized forms with the built-in suffixes (`""`, `1`, `123`, `1234`, `!`, `!!`, `2024`, `2025`, `2026`).
4. **Deduplicate and cap** — remove duplicates while keeping first-seen order, and stop at 1000 unique candidates.
5. **Print candidates** — write one candidate per line to stdout; if `--stats` was given, print the count to stderr.
6. **Optional save** — ask `Save these candidates to a text file? (Y/N):`. Answering `N` or pressing Enter writes nothing; answering `Y` asks for a file name/path and writes the same candidates to a **new** UTF-8 file (existing files are never overwritten, and a blank file name cancels). Entered values are never saved.
7. **End.**

## 3. System Requirements, Installation, and Usage

### Requirements

- **Operating system:** Linux, macOS, or Windows (checked at startup).
- **Python:** 3.10 or newer.
- **Dependencies:** none — only standard-library modules (`argparse`, `sys`, `pathlib`). No installation packages, no network access, and no subprocess calls.

### Installation

No installation is required. Download or clone this repository and run the single script `password-mutator.py`:

```bash
# Optional on Linux/macOS: make the script directly executable
chmod +x password-mutator.py
```

### Usage

```bash
# Interactive mode (default)
python3 password-mutator.py

# Directly on Linux/macOS after chmod +x
./password-mutator.py

# Show help and exit
python3 password-mutator.py --help

# Show the unique candidate count in addition to the candidates
python3 password-mutator.py --stats

# Generate candidates without printing them, then save to a file
python3 password-mutator.py --quiet
```

Enter known words separated by spaces or commas, one or more lines, and press Enter on an **empty line** to finish. Candidates are then printed to stdout, one per line. Example session:

```text
$ python3 password-mutator.py --stats
Write known information (press Enter on an empty line to finish):
> spring, 2026

spring
spring1
spring123
...
Total unique candidates: 36
Save these candidates to a text file? (Y/N): N
```

Input is bounded to 200 characters per line and 50 collected values; output is capped at 1000 unique candidates. If a limit is hit, a clear message is printed and the script continues gracefully. Saving to a text file is always opt-in via the prompt after generation.

## 4. Flags and Options

| Option | Description |
| --- | --- |
| `-h`, `--help` (also accepted as `-help`) | Print the usage message and available options, then exit immediately without reading any input. |
| `--stats` | After printing the candidates (or after generation in `--quiet` mode), write `Total unique candidates: N` to **stderr**. The number reflects the deduplicated, capped list and is not written into a saved file. |
| `--quiet` | Do not print candidate passwords to the terminal. Instead, after generation, prompt directly for a destination file name and save the candidates only if you provide one (press Enter to cancel). Entered values are never stored. |

There are no other command-line flags. All other choices are made through the interactive prompts: entering the known words, answering `Y/N` to the save question (when not using `--quiet`), and optionally providing a destination file name (press Enter to cancel). Nothing is written to disk unless you explicitly choose to save, and the entered values are never stored.

## 5. Screenshot or Video of the Script Running

![Password-Mutator running](password-mutator-test.png)

