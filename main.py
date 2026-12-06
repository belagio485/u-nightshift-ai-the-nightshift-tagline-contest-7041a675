#!/usr/bin/env python3
"""Nightshift tagline entry: writes one line to /output/entry.txt."""
import os

LINE = "Nightshift measures the real x402 agent-payments economy on-chain, corrections in public."


def check_line(text: str) -> str:
    words = text.split()
    if not 1 <= len(text) <= 100:
        raise ValueError("tagline length outside the 1-100 character gate")
    if len(words) >= 15:
        raise ValueError("tagline must stay under fifteen words")
    if not text.strip():
        raise ValueError("tagline must not be blank")
    return text


def main() -> None:
    text = check_line(LINE)
    target = "/output/entry.txt"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
