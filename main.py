#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Design notes, written before the excuse was locked:

The judge brief is explicit about what loses: the usual traffic,
oversleeping and the broken alarm. It rewards an excuse that is
unexpected, memorable enough to repeat the same day, vivid and
specific, and tight enough to land by the end of one sentence. So the
scene here is a small domestic negotiation rather than a commute
failure, and every detail is chosen to be pictured instantly: a
neighbour's 4-year-old, keys hidden in the dog's bed, a ransom of two
biscuits.

The arithmetic of the ransom is the punchline and it has to balance:
two biscuits total, one for the child who hid the keys and one as the
dog's cut for providing the hiding place. That split is what makes
the line quotable — the dog is not a prop, it is a partner in the
scheme with a negotiated share, and the adult telling the story paid
both parties without argument. The age does quiet work too: old
enough to run a ransom, young enough that biscuits are legal tender.

Nothing in the line needs setup or a follow-up explanation, and the
excuse is offered plainly as today's reason, which is what the first
judging criterion checks.

Gate contract (from the kit RULES): /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space. The constant below
is 149 characters, validated before writing so an edit that breaks
the gate fails here instead of at the sealed scorer.
"""

# The entry itself: one excuse, 149 of the 200 characters allowed.
ENTRY = (
    "Sorry I'm late: the neighbor's 4-year-old hid my keys in the "
    "dog's bed, then ransomed them back for two biscuits — one for "
    "her, one as the dog's cut."
)

# The ransom, as data, so validate() can keep the split honest:
# two biscuits paid, one to the child, one to the dog.
BISCUITS_PAID = 2
BISCUITS_TO_CHILD = 1
BISCUITS_TO_DOG = 1

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def check_ransom():
    """Prove the biscuit split quoted in ENTRY adds up."""
    if BISCUITS_TO_CHILD + BISCUITS_TO_DOG != BISCUITS_PAID:
        raise ValueError("the ransom split does not add up")
    if "two biscuits" not in ENTRY or "dog's cut" not in ENTRY:
        raise ValueError("ENTRY no longer states the ransom terms")


def validate(text):
    """Return text unchanged if it satisfies the gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d to %d"
            % (count, MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(path=DEFAULT_OUTPUT):
    """Check the ransom, validate ENTRY, write it, return length."""
    check_ransom()
    text = validate(ENTRY)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(text)


def main(argv=None):
    """Entry point: optional argv[1] overrides the output path.

    The override exists only for local testing; the harness runs the
    program with no arguments and reads /output/entry.txt.
    """
    import sys

    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        raise SystemExit("usage: main.py [output_path]")
    target = args[0] if args else DEFAULT_OUTPUT
    count = write_entry(target)
    print("wrote %d characters to %s" % (count, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
