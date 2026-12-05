#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line to /output/entry.txt: the cat's honest two-star
review — late food, a stolen laptop, and a human who still has not
learned the 3am zoomies schedule.

The line is 119 characters, inside the competition's 120-character
gate, and the file holds that line and nothing else: no trailing
newline, no extra whitespace.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The review is built from its three complaints so each one reads
# on its own: the food service, the stolen laptop, the 3am zoomies.
REVIEW_PARTS = (
    "Two stars: the food arrives late,",
    "the laptop is mine now,",
    "and the human still has not learned the 3am zoomies schedule.",
)


def build_review() -> str:
    """Assemble the single review line from its parts.

    The parts are joined with single spaces, so the result is one
    sentence with no line breaks of its own.
    """
    return " ".join(REVIEW_PARTS)


def write_review(path: str = OUTPUT_PATH) -> None:
    """Write the review line to ``path``, creating its directory."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        # The file is the review and nothing else: no trailing newline.
        f.write(build_review())


def main() -> None:
    write_review()


if __name__ == "__main__":
    main()
