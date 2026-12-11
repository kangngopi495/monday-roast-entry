#!/usr/bin/env python3
"""Monday Morning Roast: write one funny one-line review of Monday
mornings to /output/entry.txt.

Chosen from six candidates. The judge brief penalises the stock
complaints (coffee, alarms, the weekend ending), so the line frames
Monday morning as a subscription product instead: a free trial that
keeps auto-renewing at full price, with a cancel button that turns
out to be decorative. Review voice up front ("One star."), turn at
the end.
"""

import os

ENTRY = (
    "One star. Monday morning is a free trial that auto-renews weekly "
    "at full price — and the cancel button is just a painting of a door."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
