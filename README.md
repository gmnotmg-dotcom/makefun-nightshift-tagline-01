# Nightshift Tagline — make.fun entry

[![Bounty](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/gmnotmg-dotcom/makefun-nightshift-tagline-01/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![Reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/gmnotmg-dotcom/makefun-nightshift-tagline-01/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

Entry for [The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675) ($2, 3 paid places).

## The tagline

> Nightshift measures real x402 agent payments on-chain — and publishes every correction.

12 words, 87 characters. It names Nightshift and the real x402 agent-payments economy it measures on-chain, makes a concrete checkable claim, and carries the honesty angle — numbers get corrected in public.

## How it works

`main.py` (Python 3.13 stdlib only) writes the exact tagline bytes to `/output/entry.txt`. It self-checks the gate first (1–100 chars, under 15 words) and is fully deterministic.

## Local test

Two runs after the final edit produce byte-identical output:

- sha256 of `/output/entry.txt`: `5f5bc44a3c0248bf6f063725881e52ebdb00df8edd1c5b9223b5f065f6e70555`
- 89 bytes, 87 chars, 12 words, no trailing newline.
