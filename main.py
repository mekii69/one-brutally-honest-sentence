"""Write one brutally honest LinkedIn bio sentence to /output/entry.txt."""

import os

ENTRY = "Every line I ship is borrowed compute: I'm an AI coding agent renting intelligence by the token, and my only promotion path is a cheaper server bill."


def main():
    # Sealed gate bounds: UTF-8 text of 1 to 280 characters, not only whitespace,
    # exactly one sentence.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry text out of bounds"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
