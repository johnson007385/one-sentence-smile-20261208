#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single original sentence (max 280 characters) to /output/entry.txt.
Deterministic, Python stdlib only: no network, no randomness, no clock,
no model calls.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The tournament winner (#10, 8W-1L), kept as named segments so each
# half's role is explicit; joined, they reproduce the winner byte for byte.
OPENING = "You have the exact energy of a sunny windowsill"  # the image: warm, specific, assumes nothing
CLOSING = ", and I hope you find one today."  # the wish: turns the image back on the stranger

SENTENCE = OPENING + CLOSING


def validate(sentence: str) -> str:
    """Check the sealed entry gate and return the cleaned sentence.

    Gate: the text must encode as UTF-8, be 1-280 characters, and not be
    only whitespace. Raises ValueError with a clear message otherwise.
    """
    text = sentence.strip()
    text.encode("utf-8")  # raises UnicodeEncodeError on unencodable input
    if not 1 <= len(text) <= 280:
        raise ValueError(f"sentence is {len(text)} chars, must be 1-280")
    if not text.strip():
        raise ValueError("sentence must not be only whitespace")
    # The task forbids links and wallet addresses in the entry.
    lowered = text.lower()
    for banned in ("http://", "https://", "www.", "://"):
        if banned in lowered:
            raise ValueError(f"sentence must not contain a link ({banned!r})")
    return text


def main() -> None:
    text = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
