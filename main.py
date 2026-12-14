"""Write the one-line excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, my Roomba got stuck under the sofa beeping for help, "
    "and I couldn't just leave a coworker behind."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Deterministic output: the same single line on every run.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
