"""The Robot Vacuum's Funniest Excuse.

One line, at most 120 characters: the robot vacuum's excuse for
skipping one spot. Writes the entry to $OUTPUT_DIR/entry.txt
(default /output) with no trailing newline.
"""

import os

def build_entry() -> str:
    """Assemble the entry line from its two beats.

    Beat one sets the scene, beat two delivers the surrender.
    Keeping the beats separate makes the joke's structure visible
    without changing a single character of the final line.
    """
    first_beat = "I found the dust bunny under the couch, looked it in the eye, "
    second_beat = "and let it keep the apartment."
    return first_beat + second_beat


def validate_entry(entry: str) -> str:
    """A valid entry is exactly one line of 1-120 characters.

    Returns the entry unchanged so callers can chain build -> validate.
    """
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 120:
        raise ValueError(f"entry is {len(entry)} characters, max is 120")
    return entry


def main() -> None:
    entry = validate_entry(build_entry())
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
