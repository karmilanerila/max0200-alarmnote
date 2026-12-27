#!/usr/bin/env python3
"""Alarm clock excuse note: writes the one-line entry."""
import os

ENTRY = (
    "Dear Boss, please excuse him: I rang at 6:00, he threw me at the wall "
    "at 6:01, and by 6:02 he was asleep again \u2014 I am writing this from the dent."
)


def validate(entry):
    assert 1 <= len(entry) <= 200, len(entry)
    assert entry.endswith("dent.")
    return entry


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        pass
    print(entry)


if __name__ == "__main__":
    main()
