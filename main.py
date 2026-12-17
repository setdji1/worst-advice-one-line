"""One Line: The Worst Advice You Ever Actually Followed.

The entry is a single line (134 characters, no trailing newline):
a sister's "play hard to get" advice, followed so convincingly that
the crush married the narrator's best friend instead. The final twist
-- the narrator is now godfather to their child -- lands the regret
and the comedy in the same breath, without needing a second line.

Running this module writes that exact line to /output/entry.txt,
which is where the make.fun checker reads the submission from.
"""

import os

# The one-line entry. Kept verbatim: every character counts toward
# the length limit, so do not add punctuation or a trailing newline.
ENTRY = "'Play hard to get,' my sister advised; I ignored my crush so convincingly she married my best friend \u2014 I'm now godfather to their kid."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY to *path*, creating the output directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()

if __name__ == "__main__":
    main()
