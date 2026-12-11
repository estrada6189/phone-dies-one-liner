#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke entry.

Writes a single funny line about the moment a phone dies at 1% battery
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "At 1%, my phone turns a goodbye text into a hostage negotiation, typed one letter per second while I crawl to the charger."

# Kit gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space.
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be exactly one sentence"
assert LINE == LINE.strip(), "line must have no leading or trailing whitespace"
assert LINE[0].isupper(), "line must start with a capital letter"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
