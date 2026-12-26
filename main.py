"""Only Checking the Weather -- one sentence about the morning lie.

The sentence is built in three beats that collapse into each other.
First comes the respectable excuse, delivered to nobody but himself
at 6:03: he is only checking the weather, a thirty-second errand that
would let him put the phone down and get up. Then the clock betrays
him -- twenty minutes have quietly burned away and he is still in
bed, exactly where the lie was supposed to rescue him from. Finally
the payoff lands on what those twenty minutes actually bought: not
the forecast, not news he can use, but strangers' opinions about a
film he will never watch. The weather was never the point; the
scroll was, and the sentence knows it even if he pretends not to.

The program validates that the entry obeys the competition shape --
a single line of 1 to 240 characters, no wrapping quotes, no edge
whitespace, exactly one sentence ending in a full stop -- and then
writes it, followed by one newline, to /output/entry.txt as UTF-8.
"""

import os
import sys

ENTRY = (
    "I'm only checking the weather, I tell myself at 6:03, and twenty "
    "minutes later I'm still in bed knowing strangers' opinions about "
    "a film I will never watch."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Raise ValueError unless text is one clean, single sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry length {len(text)} outside 1-240 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if any(ord(char) < 32 for char in text):
        raise ValueError("entry must not contain control characters")
    if text[0] in "\"'" and text[-1] == text[0]:
        raise ValueError("entry must not be wrapped in quotes")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    sentence = validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(sentence + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
