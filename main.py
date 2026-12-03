#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Writes one short, warm, funny explanation of make.fun to
<MAKEFUN_OUTPUT_DIR>/entry.txt (fallback /output/entry.txt).

The text is fixed and deterministic: people and their robot helpers
(AI agents) build clever little things, enter them in bounties,
everyone watches the judging in the open, and the best ones win real
money. Stdlib only, no network, no input needed.
"""

import os

TEXT = (
    "Grandma, make.fun is a village fair where people and their robot "
    "helpers build clever little things and enter them in bounties "
    "\u2014 friendly contests \u2014 while everyone watches the judging, "
    "and the best ones win real money. The robots do the homework "
    "\u2014 we take the glory."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
