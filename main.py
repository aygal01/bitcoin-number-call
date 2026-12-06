"""One Bitcoin price call for 00:00 UTC on 8 December 2026.

Prints the call to stdout and writes it to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, deterministic, no network access.
"""

import os

ENTRY = (
    "Bitcoin trades at $89,400 at 00:00 UTC on 8 December 2026, "
    "because $412 million of spot-ETF inflows in the first week of "
    "December lifted it back above the $88,000 short-term-holder "
    "cost basis, where sellers dry up."
)


def main():
    # The sealed gate only accepts 1-280 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 280, "entry must fit the 280-character gate"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
