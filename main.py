"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt, the exact path the competition contract
specifies. Pure standard library, deterministic, no network access.

The prediction stakes one specific claim: by the end of 2027, at least
one public service will let an AI agent pay for a real job in bitcoin
with no human approving that payment. That is an event the end of 2027
can show right or wrong, and the confidence is stated plainly (about
60%) instead of hyped as a certainty.
"""

from __future__ import annotations

import os

# The entry: one line, an honest forecast with its confidence made plain.
ENTRY = (
    "By the end of 2027, at least one public service will let an AI agent "
    "pay for a real job in bitcoin with no human approving the payment "
    "-- I would put it at about 60% likely."
)

# Gate from the competition rules: /output/entry.txt must be UTF-8 text
# of 1 to 200 characters, not only white space.
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Fail loudly if the entry would fail the competition gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate_entry(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT_PATH", OUTPUT_PATH)
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-character entry to {output_path}")


if __name__ == "__main__":
    main()
