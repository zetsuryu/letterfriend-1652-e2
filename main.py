"""Write a short letter to a friend after their first crypto mistake."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 700

LETTER = (
    "Hey. I know you keep staring at that transaction, hoping it will somehow "
    "bounce back. Mine was 40 USDT sent to an old exchange address I had copied "
    "months earlier — the first four characters matched, so my brain said close "
    "enough. It wasn't. Here's the one thing I kept: familiar is not the same as "
    "checked. Your eyes will happily recognize a shape and skip the rest. So from "
    "now on, read the last four characters out loud before you send, every time, "
    "even when you're sure. Especially then. You lost money, not your judgment. "
    "Next time, your voice gets the final say before your thumb does."
)


def validate(text):
    """Enforce the gate: 1-700 characters, not whitespace alone."""
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        raise ValueError("letter must be 1-700 characters and not only whitespace")
    return text


def write_letter(text, path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    write_letter(validate(LETTER))


if __name__ == "__main__":
    main()
