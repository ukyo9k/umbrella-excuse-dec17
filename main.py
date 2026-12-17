"""Writes one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I ghosted you before the rain did: two broken ribs, one night forgotten "
    "in a taxi, and a forecast that said 'wind' \u2014 even an umbrella has a "
    "breaking point, and mine is literally a rib."
)


def main() -> None:
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
