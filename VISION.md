# Vision

> **Authorization notice:** For personal use or testing with written authorization only. Do not use this tool against third-party systems or accounts without explicit written permission.

## Long-term vision

The long-term goal of password-mutator is to support authorized security testing by generating predictable password variants from known information locally. It is built for security professionals working with written authorization who need quick, auditable candidate lists. It must never target other people's systems, accounts, or credentials without explicit authorization.

## Target state (målbild)

A compact, offline tool that turns known words into a deterministic, deduplicated list of plausible password candidates within bounded input and output limits. Every run is predictable and auditable: it uses only the Python standard library, never persists entered values, and saves generated candidates to a text file only when the user explicitly chooses to do so.

## Problem area

In authorized security testing, passwords are often built from a small set of known words using predictable case changes and appended characters. Assembling those candidates by hand is repetitive, error-prone, and hard to audit. The project solves this by generating the list locally and deterministically, without network access, third-party dependencies, or hidden storage of sensitive input.

## Future development and direction

Password generation should become progressively more complex, while remaining strictly scoped to personal use or testing with written authorization:

- Combine **multiple words** from the input (for example, ordered pairs or longer combinations) instead of mutating one word at a time.
- Support configurable **prefixes and suffixes**, including combining a prefix and a suffix with the same word or word combination, alongside existing case variations and built-in suffixes.
- Keep deterministic output order, deduplication, input and output limits, and the prohibition on persisting entered values as generation grows richer.
- Continue to keep the tool local, offline, and standard-library-only so that expanded generation cannot be used to target third-party systems or accounts.
