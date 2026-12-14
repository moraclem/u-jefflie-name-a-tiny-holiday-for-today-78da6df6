#!/usr/bin/env python3
"""Write today's tiny invented holiday to the entry file."""

from pathlib import Path
import sys

HOLIDAY_LINE = (
    "Pocket Lint Appreciation Day: empty one pocket onto a napkin, "
    "name the fluff, then retire it to the bin with honors."
)


def check_line(line):
    if not line.strip():
        raise ValueError("holiday line must not be blank")
    if line != line.strip():
        raise ValueError("holiday line must not have leading or trailing spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("holiday line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"holiday line is {len(line)} characters; expected 1-140")


def pick_output_path():
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        probe = primary.parent / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path("./output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        return fallback


def main():
    check_line(HOLIDAY_LINE)
    target = pick_output_path()
    target.write_text(HOLIDAY_LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(HOLIDAY_LINE)} characters to {target}:")
    print(HOLIDAY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
