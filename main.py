#!/usr/bin/env python3
"""Write one deterministic product review of being human.

The grader runs this file and reads /output/entry.txt. The review is a
single sentence of 22 words (the star rating counts as the last word),
closes with a four-star rating, and the missing star is the joke: the
sentence lists exactly why that one star was lost, ending on the most
relatable social malfunction in everyday life.
"""

from pathlib import Path

REVIEW = (
    "Being human loses one star for passwords, flossing, small talk, "
    "and saying 'you too' when the waiter says 'enjoy your meal': "
    "\u2605\u2605\u2605\u2605\u2606"
)


def main() -> None:
    """Write the review to /output/entry.txt, falling back to ./entry.txt."""
    text = REVIEW + "\n"
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text, encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
