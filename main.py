"""Write the alarm clock's excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry is the excuse itself, spoken by the clock in the first person:
it blames the owner, inverts the complaint, and lands the punch
("against you") in the first clause.
"""

import os

ENTRY = "I filed a noise complaint against you — your snoring drowned my alarm."

# The gate requires 1 to 100 characters of UTF-8 text, a single line.
assert 1 <= len(ENTRY) <= 100, len(ENTRY)
assert "\n" not in ENTRY


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file holds exactly the one-line excuse.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and confirm what was written is exactly the entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
