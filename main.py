#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (or $ENTRY_OUTPUT).

The line makes one falsifiable call — a price threshold for Bitcoin and a
share of on-chain volume settled by AI agents — with a single honest
hedge: one major agent exploit freezing autonomous wallets would break it.
By the end of 2027 anyone can check both numbers against public data:
the Bitcoin price against any market feed, and the agents' volume share
against on-chain analytics that tag autonomous-wallet flows.
"""

import os
import sys

# The prediction: 170 characters, one line, no trailing newline in the file.
LINE = (
    "By the end of 2027, Bitcoin trades above $250,000 while AI agents "
    "settle at least 5% of on-chain volume \u2014 unless one major agent "
    "exploit freezes autonomous wallets first."
)

MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: prediction is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: prediction is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
