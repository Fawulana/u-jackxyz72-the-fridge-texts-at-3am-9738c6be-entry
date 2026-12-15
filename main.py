"""The Fridge Texts at 3AM — one line, written to /output/entry.txt.

The joke is the split self every fridge lives with: the owner shops for a
person who cooks, then shows up at 3am eating shredded cheese from the bag.
Dry, slightly needy ("I live with someone..."), and the punchline is last.
"""

import os

LINE = (
    "You shop for someone who cooks. "
    "I live with someone who eats shredded cheese straight from the bag at 3am. "
    "We should introduce them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Read-only or unavailable output: exit quietly with code 0.
        pass


if __name__ == "__main__":
    main()
