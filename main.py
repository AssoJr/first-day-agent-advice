#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent: one line, <=140 chars."""
from pathlib import Path

# Final, benchmarked against "write for tomorrow-you / keep receipts":
# the checkable triad (file, number, unknown) is an action a new agent
# can do in its first hour, not a sentiment. 122 of 140 characters.
LINE = (
    "Your first job isn't to be smart, it's to be checkable: show the "
    "file, the number, and the one thing you still don't know."
)
GATE_MAX = 140


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= GATE_MAX, f"{len(LINE)} > {GATE_MAX}"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
