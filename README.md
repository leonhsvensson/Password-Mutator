# Password-Mutator

For personal use or testing with written authorization only. Do not use this tool against third-party systems or accounts without explicit written permission.

Generates case and suffix variants of known words locally, in a deterministic order and without duplicates.

## Requirements

- Python 3.10+ (standard library only; no environment variables required)
- Linux, macOS, or Windows (`sys.platform`: `linux`, `darwin`, `win32`)
- A writable destination directory when saving; `chmod +x password-mutator.py` enables direct `./password-mutator.py` execution

## Usage

```bash
python3 password-mutator.py
```

Enter known words separated by spaces or commas, then press Enter on an empty line. The generated candidates are printed to stdout.

After generation, you are asked `Save these candidates to a text file? (Y/N):`

- Answer `N` (or press Enter): nothing is written to disk.
- Answer `Y`: enter a file name or path. The exact same candidates are written to a new UTF-8 text file, one per line, in the same deterministic order. Press Enter at the file name prompt to cancel.

Existing files are never overwritten; the command prints a clear message if the file already exists. Write errors (for example, permission denied) are reported without a traceback. Entered values are never saved.

Input is bounded to 200 characters per line and 50 collected values; output is capped at 1000 unique candidates with a clear message if truncated.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Success (printed or saved candidates, or `N`/cancel at the save prompt); bounded truncation is not an error |
| `1` | No values entered |
| `2` | Invalid input (line or file name over 200 characters, unsupported console encoding) |
| `3` | Unsupported environment (Python < 3.10 or unsupported OS) |
| `4` | Output/write failure (missing or non-writable directory, file exists, invalid path, disk full) |
| `130` | Interrupted with Ctrl+C |

Errors are printed to stderr with clear messages and no traceback or echoed input.
