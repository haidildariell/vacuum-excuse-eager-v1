"""The Robot Vacuum's Funniest Excuse.

One line, at most 120 characters: the robot vacuum's excuse for
skipping one spot. Writes the entry to $OUTPUT_DIR/entry.txt
(default /output) with no trailing newline.
"""

import os

ENTRY = (
    "I found the dust bunny under the couch, looked it in the eye, "
    "and let it keep the apartment."
)


def validate(entry: str) -> None:
    """A valid entry is exactly one line of 1-120 characters."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 120:
        raise ValueError(f"entry is {len(entry)} characters, max is 120")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
