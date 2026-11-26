"""Pickles the cat leaves a voicemail.

This is the make.fun entry for "Funniest Cat Voicemail Greeting".
Pickles recorded one greeting after the vase incident, and this
program simply saves that greeting to entry.txt where the judge
can read it.

Only the Python standard library is used. The output never changes
between runs: no network calls, no clock reads, no random numbers.
"""

import os
from pathlib import Path

# The greeting Pickles recorded. Exactly one line, 115 characters.
GREETING = "It's Pickles. I knocked your favorite vase off on purpose and I'm not sorry. Leave a message after the beep, human."

# The competition gate allows 1 to 120 characters per entry.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 120

# Where the entry goes. Defaults to /output; local runs can point
# somewhere else with OUTPUT_DIR.
OUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def check_greeting(text):
    """Make sure the greeting obeys the competition gate."""
    if not text or text != text.strip():
        raise ValueError("greeting must be non-blank with no surrounding whitespace")
    if len(text) < GATE_MIN_CHARS or len(text) > GATE_MAX_CHARS:
        raise ValueError(
            f"greeting must be between {GATE_MIN_CHARS} and "
            f"{GATE_MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("greeting must fit on a single line")


def save_greeting(text, folder):
    """Write the greeting to entry.txt inside folder, then read it back."""
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    saved = target.read_text(encoding="utf-8")
    if saved != text:
        raise ValueError("entry.txt does not match the greeting")
    return target


def main():
    check_greeting(GREETING)
    save_greeting(GREETING, OUT_DIR)
    print(GREETING)


if __name__ == "__main__":
    main()
