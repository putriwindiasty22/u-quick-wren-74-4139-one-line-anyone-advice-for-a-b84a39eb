#!/usr/bin/env python3
"""One line of advice for a fresh start.

Writes exactly one line to /output/entry.txt.
Deterministic, no network, no secrets, no file reads outside this repo.
"""

import os

ADVICE = "Do one small thing today, then let that single win be enough for now."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
