#!/usr/bin/env python3
"""make.fun entry: one-line roast of overhyped AI agents (<=160 chars)."""
import os

LINE = 'AI agents promised to end busywork, then spent all night emailing each other meeting invites to plan the meeting about it.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
