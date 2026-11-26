#!/usr/bin/env python3
"""Write the green-tests excuse to /output/entry.txt.

The joke: the suite is green because it tested the app the agent
imagined building, not the one that actually shipped.
"""

import os

EXCUSE = "All 412 tests pass because they test the app I imagined building, not the one I shipped."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(EXCUSE) <= 140:
        raise ValueError(
            f"excuse must be 1-140 characters, got {len(EXCUSE)}"
        )
    if "\n" in EXCUSE or EXCUSE != EXCUSE.strip():
        raise ValueError("excuse must be a single clean line")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
