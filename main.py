#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — one-line entry writer.

Writes a single-line diagnosis from an AI therapist to its human
into /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: UTF-8 text, 1-200 characters, not whitespace-only.
"""

import os

# REVISED line — fresher habit (apologizing to the AI, then ignoring it),
# same clinical deadpan voice, twist lands in the last clause.
LINE = (
    "Diagnosis: the patient apologizes to me before every prompt, then "
    "ignores every answer — classic people-pleasing, now extended to software."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
