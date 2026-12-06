"""Machine-Written Warning Labels, One Line Each.

Writes a single one-sentence product warning label for humans,
in the voice of an AI, to /output/entry.txt.
Python standard library only; the label is a fixed string.
"""

import os

ENTRY = (
    "WARNING: This laptop has watched you type the same wrong "
    "password 4 times, then type it slower, as if that helps."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
