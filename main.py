#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the compact, repeatable formula (279 chars) to /output/entry.txt.
Deterministic: fixed text, no input, no clock, no randomness, no network.
"""
from pathlib import Path

ENTRY = "0-2s: 06:00 alarm close-up, 'AI farmed while I slept'-loop: balance moved? CAP: word-by-word bold low; yellow $+times. BEATS: 0-5 alarm/balance, 6-12 02:00,03:30,05:00, 13-20 fail, 21-27 balance now, 28-30 'Tomorrow: recovered?' TOOLS: CapCut/TTS 1.1x 9:16 30fps. Repeat nightly."


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
