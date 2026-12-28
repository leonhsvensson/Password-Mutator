# AGENTS.md

Instructions for agents working in this repository.

## Project

- password-mutator.py` is a single-file Python script that reads known words from user inputs and prints case/suffix password variants for authorized security testing. `README.md` holds brief project notes.

## Coding rules

- Target Python 3.10+ and use only standard-library modules; no third-party dependencies.
- Keep the implementation in the single file `password-mutator.py`; do not split it into packages or add helper modules.
- Add type hints to every function signature, including parameters and return types.
- Preserve deterministic output order and deduplication of generated candidates.
- Keep the code small and readable; prefer plain functions over classes or abstractions.

## Security checks

- **No secret persistence:** never write entered values or generated passwords to files, logs, environment variables, caches, or git, except for an explicit, user-initiated option that saves generated candidates to a text file for later use. Print results to stdout by default and do not echo raw input back. Entered values must never be persisted.
- **No network or subprocess:** do not import or use `socket`, `urllib`, `http`, `requests`, `subprocess`, `os.system`, or any other outbound/execution mechanism. The script must stay purely local and offline.
- **Input and output limits:** enforce bounded input (line length, number of collected values) and bounded output (maximum generated candidates) so malformed or oversized input cannot exhaust memory or flood stdout. Fail or truncate gracefully with a clear message.
- **Explicit authorization note:** keep a visible notice in the script header and `README.md` stating that the tool is for personal use or testing with written authorization only. When adding features, ensure they cannot be used to target third-party systems or accounts.

## Git workflow

- **No direct pushes to `main`:** agents must never commit or push directly to `main` (or force-push any branch). Work on a dedicated feature/fix branch instead.
- **Pull requests are mandatory:** every change must be submitted through a pull request into `main` for review before merging. Do not merge your own pull request unless explicitly instructed by the user.

## Verification checklist

Before finishing a change:

1. `python3 -m py\_compile password-mutator.py` succeeds.
2. All imports are from the Python standard library, and no new files or modules are added.
3. All functions have type hints.
4. No implicit file writes, network calls, subprocess calls, or logging of secrets exist; the only permitted file write is explicit, user-initiated output of generated candidates to a text file, and entered values are never persisted.
5. Input and output limits are enforced and tested with oversized input.
6. Authorization notice remains present in the script and README.
