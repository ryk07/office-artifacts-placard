#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes a single museum placard line for an ordinary office object,
recast as an ancient artifact, to /output/entry.txt.
Standard library only; no network, no environment secrets.
"""

import os

# The placard: a stapler, recast as the instrument of a binding rite.
# Catalogue date, material, provenance and donor sell the conceit.
PLACARD = (
    "Stapler, c. 1997. Steel, one staple jammed since 2003. Instrument "
    "of the Rite of Binding, by which two sheets were joined before "
    "witnesses and never parted. Gift of Accounts."
)


def main() -> None:
    text = PLACARD.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(
            "placard must be 1-180 characters, got %d" % len(text)
        )
    if "\n" in text:
        raise SystemExit("placard must be a single line")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
