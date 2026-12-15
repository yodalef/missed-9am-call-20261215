"""Entry for the missed 9 AM call excuse contest.

Writes a single apologetic line to entry.txt inside the output folder.
"""

import os
import sys

# The excuse itself: short enough to actually send, specific enough to sting.
# A toddler treating the phone as a seat is the kind of small domestic
# disaster nobody invents, which is exactly why it sounds true.
APOLOGY = (
    "Sorry I missed the 9 AM call - my toddler hid my phone in the "
    "laundry basket and sat on it like it owed her money."
)

# The gate allows at most this many characters.
CEILING = 120


def deliver() -> int:
    """Check the line fits, then drop it where the grader looks."""
    if not 1 <= len(APOLOGY) <= CEILING:
        print(f"line is {len(APOLOGY)} chars, outside 1..{CEILING}", file=sys.stderr)
        return 1
    if "\n" in APOLOGY:
        print("the excuse must stay on one line", file=sys.stderr)
        return 1

    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(APOLOGY)

    print(f"wrote {len(APOLOGY)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
