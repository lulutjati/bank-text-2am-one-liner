"""Write the one-line 2 A.M. bank-account text to /output/entry.txt."""

import os

TEXT = (
    "2:07 a.m. It's your balance: $23.11. You just bought a $180 "
    "'silent' keyboard, so congratulations\u2014being broke is about "
    "to sound premium."
)


def main() -> None:
    # The gate accepts 1-179 characters of non-blank UTF-8 text.
    if not 1 <= len(TEXT) <= 179 or not TEXT.strip():
        raise ValueError("entry text must be 1-179 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
