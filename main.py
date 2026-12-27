#!/usr/bin/env python3
"""CoreCredit: core-charge recovery for auto repair shops.

Prints the live investor exchange verbatim; the exchange is the entry.
"""
from pathlib import Path


def main() -> None:
    entry = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    assert 0 < len(entry) <= 1000, len(entry)
    print(entry)


if __name__ == "__main__":
    main()
