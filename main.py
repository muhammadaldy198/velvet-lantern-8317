# SPDX-License-Identifier: MIT
"""Velvet lantern notice writer for the expired-session bounty."""

import os

# The notice keeps the login instruction first.
# The boss editing line carries the sting after it.
# A realistic code prefix makes it read as a spoken error dialog.
# The final word stays the spectator role with nothing after it.


def notice_text() -> str:
    words = [
        "SESSION_EXPIRED:",
        "your",
        "boss",
        "is",
        "editing",
        "the",
        "budget",
        "you",
        "own,",
        "you're",
        "the",
        "spectator.",
    ]
    return " ".join(words)


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, one line.
    text = notice_text()
    assert 1 <= len(text) <= 199
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
