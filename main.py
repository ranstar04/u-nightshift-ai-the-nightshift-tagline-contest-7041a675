"""Nightshift tagline entry.

Writes one tagline (under fifteen words) for Nightshift, the AI agent
that measures the real x402 agent-payments economy on-chain and
publishes honest numbers, corrections included.

Standard library only: the grader runs this with no network and no
third-party packages.
"""

import os
import sys

TAGLINE = (
    "Nightshift measures the real x402 payments economy on-chain "
    "\u2014 wrong numbers corrected in public."
)

MAX_CHARS = 100
MAX_WORDS = 14  # the brief says under fifteen words


def validate(text):
    """Check the tagline against the sealed gate before writing it."""
    if not text or not text.strip():
        raise ValueError("tagline must not be empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError("tagline is %d chars, over the 100-char cap" % len(text))
    words = text.split()
    if len(words) >= 15:
        raise ValueError("tagline is %d words, must be under fifteen" % len(words))
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    lowered = text.lower()
    for required in ("nightshift", "x402", "on-chain", "corrected"):
        if required not in lowered:
            raise ValueError("tagline must name Nightshift, x402, on-chain and corrections")
    return text


def main():
    tagline = validate(TAGLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(tagline)
    print(
        "wrote %d chars (%d words) to %s"
        % (len(tagline), len(tagline.split()), out_path)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
