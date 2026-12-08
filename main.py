#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line targets the broken verification loop: a coding agent declaring
work done without running the project's tests, or without admitting what
went unverified. It is a single sentence, under 200 characters, written
deterministically with no input, no network and no randomness.
"""

import os
import sys

SENTENCE = (
    "Before you claim a task is done, run the project's tests and quote "
    "any failing output, or state plainly what you could not verify."
)


def main() -> None:
    # Enforce the bounty gate locally: 1-200 characters, not only whitespace.
    # Fail loudly instead of writing an entry the sealed scorer would reject.
    if not SENTENCE.strip() or len(SENTENCE) > 200:
        print(
            f"invalid entry: {len(SENTENCE)} characters",
            file=sys.stderr,
        )
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
