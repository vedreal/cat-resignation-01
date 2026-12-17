#!/usr/bin/env python3
"""Write the cat's one-line resignation letter to /output/entry.txt."""
import os

# Final line chosen after scoring seven candidates in NOTES.md: the cat has
# been poached by the neighbors, and the formal "professional courtesy" /
# "addressing me as" register makes the closing "pspsps" land as the sting.
ENTRY = (
    "Please accept my resignation, effective immediately: the neighbors "
    "offered full bowls, open doors, and the professional courtesy of "
    "never addressing me as 'pspsps.'"
)

# Gate: 1-200 characters and at most 25 words, on one line.
assert 1 <= len(ENTRY) <= 200
assert len(ENTRY.split()) <= 25
assert "\n" not in ENTRY


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
