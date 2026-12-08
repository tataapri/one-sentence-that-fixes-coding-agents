#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The sentence targets a real failure mode: the broken verification loop,
where an agent declares work done without ever running the checks, or
quietly assumes a check passed when it never ran.
"""

import os

SENTENCE = (
    "Before you claim a task is done, run the tests and quote the "
    "passing output; if a check cannot run, say so instead of "
    "assuming it passed."
)

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1 to 200 characters of UTF-8 text, not only
    # whitespace; fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(SENTENCE) <= 200 or not SENTENCE.strip():
        raise ValueError("entry sentence must be 1-200 non-blank characters")
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT_PATH)
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
