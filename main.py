"""A 3 PM text message from an empty coffee cup.

Instead of the default breakup-letter voice, the mug sends a
final overdue notice: a refill that was due at 9:04, a clock
that now says 3 PM, and a late fee that has quietly risen to
one full mug. The colder and more bureaucratic the billing
language, the funnier the contrast with a cup holding nothing
but a brown ring at the bottom.

The entry is written to /output/entry.txt when that directory
is available, and always echoed to stdout.
"""

import os

ENTRY = (
    "FINAL NOTICE: your refill was due at 9:04, it is now 3 PM, "
    "and the late fee has risen to one full mug, payable "
    "immediately at the machine."
)


def main() -> None:
    # One text message, at most 160 characters, mug-voiced.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    # Billing tone, not heartbreak: the fee is the punchline.
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
