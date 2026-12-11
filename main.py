#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Prints exactly one line: a brutally honest "Restart Required to
Install Updates" notification, arriving just as you have 40
unsaved tabs open. No arguments, no input, no network, no
randomness, no timestamps -- the same line on every run, so two
runs are byte-for-byte identical. Stdout holds that single line
and nothing else.
"""

LINE = (
    # One line of plain text, 166 characters: the popup itself.
    "Restart required to install updates. Your 40 unsaved tabs "
    "will not survive \u2014 including the one you actually needed, "
    "which you will only remember the second it's gone."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
