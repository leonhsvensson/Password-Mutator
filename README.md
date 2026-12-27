# Password-Mutator

For personal use or testing with written authorization only. Do not use this tool against third-party systems or accounts without explicit written permission.

Generates case and suffix variants of known words locally, in a deterministic order and without duplicates.

## Requirements

Python 3.10+ on Linux, macOS, or Windows.

## Usage

Run `python3 password-mutator.py --help` (or `-h`) to show instructions and exit.
Run `python3 password-mutator.py --stats` to print the unique candidate count to stderr after deduplication and the output limit. The count is excluded from saved files.

```bash
python3 password-mutator.py
# or directly on Unix:
./password-mutator.py
```

Enter known words separated by spaces or commas, then press Enter on an empty line. The generated candidates are printed to stdout.

After generation, you are asked `Save these candidates to a text file? (Y/N):`

- Answer `N` (or press Enter): nothing is written to disk.
- Answer `Y`: enter a file name or path. The exact same candidates are written to a new UTF-8 text file, one per line, in the same deterministic order. Press Enter at the file name prompt to cancel.

Existing files are never overwritten; the command prints a clear message if the file already exists. Write errors (for example, permission denied) are reported without a traceback. Entered values are never saved.

Input is bounded to 200 characters per line and 50 collected values; output is capped at 1000 unique candidates with a clear message if truncated.
