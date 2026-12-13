#!/usr/bin/env python3
"""Print the one-line excuse entry and save it to /output/entry.txt.

Stdlib-only and deterministic; no network access. If /output cannot be
created or written (e.g. during a local test run), the entry is written to
./output/entry.txt next to the working directory instead.
"""

import os

ENTRY = "Hello world asked for one line; I gave it a 400-line config with a dressing room, a rider, and plausible deniability."

MIN_CHARS = 1
MAX_CHARS = 300


def validate(entry):
    """Enforce the entry gate: 1-300 characters, not whitespace-only, one line."""
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
        )
    return entry


OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def write_entry(entry, path=OUTPUT_PATH):
    """Write the entry as a single UTF-8 line, creating parent dirs.

    Returns the path actually written. Falls back to ./output/entry.txt
    when the primary location is not writable.
    """
    for candidate in (path, FALLBACK_PATH):
        try:
            parent = os.path.dirname(candidate)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(candidate, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(entry + "\n")
            return candidate
        except OSError:
            continue
    raise OSError(f"could not write entry to {path} or {FALLBACK_PATH}")


def main():
    entry = validate(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
