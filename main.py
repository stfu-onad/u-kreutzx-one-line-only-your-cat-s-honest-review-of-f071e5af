#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes one line to /output/entry.txt: the cat's honest two-star
review — late food, a stolen laptop, and a human who still has not
learned the 3am zoomies schedule.
"""

import os

LINE = (
    "Two stars: the food arrives late, the laptop is mine now, and the "
    "human still has not learned the 3am zoomies schedule."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the review and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
