"""Nightshift tagline entry.

Writes the tagline to $MAKEFUN_OUTPUT_DIR/entry.txt.

The tagline: "Nightshift counts the x402 economy on-chain. Wrong numbers,
corrected in public." (11 words, 80 characters -- under the 15-word and
100-character gates.)

Why this line: it names exactly what Nightshift measures (the real x402
agent-payments economy, on-chain), makes a concrete claim (counts it), and
carries the honesty angle the judge brief asks for (wrong numbers get
corrected in public) in a two-beat phrase built to be repeated.
"""

import os
import sys

TAGLINE = "Nightshift counts the x402 economy on-chain. Wrong numbers, corrected in public."

# Bounty gates: one tagline of under fifteen words, 1-100 characters.
MAX_WORDS = 14
MAX_CHARS = 100


def main() -> int:
    words = TAGLINE.split()
    if not 1 <= len(TAGLINE) <= MAX_CHARS:
        raise SystemExit(f"tagline is {len(TAGLINE)} chars, must be 1-{MAX_CHARS}")
    if len(words) > MAX_WORDS:
        raise SystemExit(f"tagline is {len(words)} words, must be under 15")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
