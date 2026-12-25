#!/usr/bin/env python3
"""Write the dying phone's last line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I'm dimming. Tell my charger I loved it, the 47 open tabs did "
    "this, and please—don't let 'update available' be my last words."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
