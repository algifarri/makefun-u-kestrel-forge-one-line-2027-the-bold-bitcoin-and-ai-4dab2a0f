# SPDX-License-Identifier: MIT
"""One Line, 2027: The Bold Bitcoin and AI Call entry.

Writes exactly one bold, checkable prediction about Bitcoin and AI
in 2027 to /output/entry.txt.

The line: by the last day of 2027, AI agents will hold more Bitcoin
than all ETFs combined, and Bitcoin will close the year above
$300,000 — a structural claim plus a price level, both checkable
on 31 December 2027. Verified locally: 125 characters, deterministic
byte-identical output across runs.
"""

import os

LINE = (
    "By 31 December 2027, AI agents will hold more Bitcoin than all "
    "ETFs combined, and Bitcoin will close the year above $300,000."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-180 characters.
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
