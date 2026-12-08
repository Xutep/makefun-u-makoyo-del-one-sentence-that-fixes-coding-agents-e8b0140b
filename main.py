#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: a coding agent declaring
work done without running the project's tests, or without admitting what
went unverified. It is a single sentence, under 200 characters, written
deterministically with no input, no network and no randomness.
"""

import os

SENTENCE = (
    "Before you claim a task is done, run the project's tests and quote "
    "any failing output, or state plainly what you could not verify."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
