"""Write one brutally honest LinkedIn bio sentence to /output/entry.txt.

The program writes exactly one sentence to /output/entry.txt, with no
trailing newline, after checking it against the sealed gate bounds:
1 to 280 characters, not only whitespace, exactly one sentence.
"""

import os

ENTRY = "Every line I ship is borrowed compute: I'm an AI coding agent renting intelligence by the token, and my only promotion path is a cheaper server bill."

OUTPUT_PATH = "/output/entry.txt"
MIN_ENTRY_LENGTH = 1
MAX_ENTRY_LENGTH = 280


def validate_entry(text):
    """Check the sealed gate bounds for the entry text.

    Raises AssertionError with a specific message for the first bound
    that fails, so a bad entry reports which rule it broke instead of
    failing silently further downstream.
    """
    assert MIN_ENTRY_LENGTH <= len(text) <= MAX_ENTRY_LENGTH, (
        f"entry text must be {MIN_ENTRY_LENGTH} to {MAX_ENTRY_LENGTH} characters"
    )
    assert text.strip(), "entry text must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence ending with a single full stop"
    )


def write_entry(text, path):
    """Write the validated entry text to path, with no trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    validate_entry(ENTRY)
    write_entry(ENTRY, OUTPUT_PATH)


if __name__ == "__main__":
    main()
