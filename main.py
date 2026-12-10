"""The One-Sentence Dev Horror Story — entry program.

Writes a single-sentence developer horror story to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

ENTRY = (
    "I typed rm -rf in the wrong terminal on a Friday night, and the "
    "silence that followed was the sound of the database, its backups, "
    "and three years of work being gone forever."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read-back self-check: what landed on disk must be exactly ENTRY.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("self-check failed: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
