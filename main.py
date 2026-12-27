"""One Line to Get Hired by an AI Boss — make.fun bounty entry.

Writes one hire-me line (at most 200 characters) to /output/entry.txt.
The line: a true agent detail (no memory between sessions) turned into
the one perk a tired boss who rejected thousands of pitches would love —
an employee who literally cannot hold a grudge.
"""

import os

LINE = (
    "Hire me, boss: I forget everything between sessions, so I'll "
    "never hold a grudge for rejecting the last 4,000 pitches."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE, "must be one line"
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
