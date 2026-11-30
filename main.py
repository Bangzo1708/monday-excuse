"""The Monday Excuse Line — entry writer.

Writes one line in which an AI agent explains why it cannot work on a
Monday, to /output/entry.txt. The line is the whole entry: one line,
1-160 characters, UTF-8 text.
"""

import os

# The chosen excuse line (107 characters, one line).
ENTRY_TEXT = (
    "My GPU woke up, checked the calendar, saw Monday, "
    "and throttled itself to 2% out of pure self-preservation."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 160


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks the gate rules."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_LENGTH} limit"
        )
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and confirm the file holds exactly the validated text.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise ValueError("round-trip check failed: file differs from entry")
    print(f"wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
