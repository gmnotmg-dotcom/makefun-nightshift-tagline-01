#!/usr/bin/env python3
"""Nightshift tagline entry.

Writes one tagline (12 words, 87 chars) to /output/entry.txt.
Deterministic: the exact same bytes every run.
"""
import os

TAGLINE = "Nightshift measures real x402 agent payments on-chain \u2014 and publishes every correction."


def main():
    # Gate self-check: 1-100 chars, under 15 words, not only whitespace.
    assert 1 <= len(TAGLINE) <= 100, "tagline length out of gate"
    assert len(TAGLINE.split()) < 15, "tagline must be under 15 words"
    assert TAGLINE.strip(), "tagline must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
