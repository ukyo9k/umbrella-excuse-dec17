"""Writes one funny line: the umbrella's excuse for vanishing in the rain."""

import os

LINE = (
    "I ghosted you first: the wind flipped me inside-out, snapped two ribs, "
    "and I woke up forgotten in a taxi beside a wet sock \u2014 I'm not flaky, "
    "I'm structurally retired."
)


def main() -> None:
    # Gate guard: the bounty wants exactly one line of 1-280 characters.
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or "\r" in LINE:
        raise SystemExit(f"entry must be one line of 1-280 chars, got {len(LINE)}")
    payload = LINE + "\n"
    errors = []
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            parent = os.path.dirname(target) or "."
            os.makedirs(parent, exist_ok=True)
            # Write via a temp file in the same directory, then rename, so a
            # crashed/interrupted run never leaves a truncated entry behind.
            tmp = target + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(payload)
            os.replace(tmp, target)
            return
        except OSError as exc:
            errors.append(f"{target}: {exc}")
            continue
    raise SystemExit("could not write entry.txt anywhere (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()
