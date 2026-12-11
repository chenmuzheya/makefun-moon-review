"""One Line: The Moon's Review of Earth.

Writes the single entry line (116 characters, within the 140 limit)
to /output/entry.txt, or to $OUTPUT_PATH when that variable is set.
"""

import os

ENTRY = "Four billion years of tides, and the species that finally looked back mostly uses my light to check if it's raining."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
