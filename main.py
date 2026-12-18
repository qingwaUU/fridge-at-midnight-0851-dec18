#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

This program writes a single sentence to ``/output/entry.txt``.

The entry
---------
"I opened the fridge at midnight and found it running a tiny library:
the milk was overdue, the eggs were reserved, and I was fined one
carrot for browsing."

Why the joke is built this way
------------------------------
The first clause stays literal and specific: a person really does open
a fridge at midnight, which is the exact scene the line has to be
about. Nothing is abstract yet, so the reader pictures the familiar
moment before anything strange happens.

The turn is a reclassification rather than a judgement. The fridge is
not scolding anyone, the leftovers are not disappointed, and nobody is
caught betraying a diet. Instead the fridge has quietly been running
a tiny institution with its own rules: a library. That one word,
"library", gives the rest of the sentence a complete rulebook to
borrow from, so no further explanation is needed.

The colon then delivers three beats that escalate in a deliberate
order. First the milk is "overdue", which works twice at once: a
library book is overdue, and old milk is past its date. Next the eggs
are "reserved", again true in both worlds, because a popular book is
reserved for another reader and a carton of eggs can be spoken for.
Both beats are about the food, so the reader expects the third beat
to describe one more item on a shelf.

Instead the third beat lands on the narrator. The person who came
looking for a snack is fined, and the fine is payable in food: one
carrot. That reversal is the payoff. The visitor does not take
anything out of the fridge; the fridge takes something from the
visitor. The small, specific denomination matters. A vague penalty
would be weaker than "one carrot", which is exactly the sort of
vegetable that might already be in the crisper, so the fine feels
like it is being collected from the narrator's own supplies.

The last two words, "for browsing", close the logic loop. Browsing is
what a person does in a library, and it is also what a person does
while standing in front of open shelves deciding what to eat. The
same verb covers both worlds, which makes the punishment feel oddly
fair rather than random, and fairness delivered deadpan is funnier
than chaos.

Word economy
------------
The sentence is 155 characters, well inside the 280-character limit,
and it needs no more room than that. Every clause either sets the
scene, establishes the library, maps a library term onto a food, or
delivers the reversal. There is
no second sentence, no aside, and no explanation after the payoff,
because the joke ends the moment the fine is named.

Deliberately avoided angles
---------------------------
The line steers clear of the most familiar midnight-fridge material:
the fridge light as a spotlight of shame, leftovers passing judgement,
a dieter insisting they are "just looking", cold pizza eaten standing
up, a sad shelf of condiments, expiry-date roulette, and the
self-own of having food at home. The library framing keeps the scene
recognisable while giving it a fresh set of rules.

Output contract
---------------
Running this module writes the entry, followed by one trailing
newline, to ``/output/entry.txt`` encoded as UTF-8. Parent
directories are created if they do not exist yet. The line is
validated before writing so that an accidental edit cannot silently
produce an empty, over-long, or multi-line entry.
"""

from pathlib import Path

# The single sentence that constitutes the whole entry. It is kept as
# one plain constant, on one line, so that its exact wording and
# length are easy to audit at a glance.
ENTRY_LINE = "I opened the fridge at midnight and found it running a tiny library: the milk was overdue, the eggs were reserved, and I was fined one carrot for browsing."

# The destination required by the entry specification. Tests may pass
# a different path to write_entry() so they never touch this location.
DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

# Hard limits from the specification: at least one character, at most
# 280 characters, and no newline anywhere inside the line itself. The
# trailing newline added to the file is not part of the sentence.
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_entry(line):
    """Check that ``line`` is a legal entry and return it unchanged.

    A legal entry is a single line of between 1 and 280 characters.
    Raising here, before any file is touched, means a bad edit fails
    loudly instead of leaving a malformed entry on disk.
    """
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must not contain a newline")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry line must be between "
            f"{MIN_LENGTH} and {MAX_LENGTH} characters, got {len(line)}"
        )
    return line


def write_entry(output_path=DEFAULT_OUTPUT_PATH, line=ENTRY_LINE):
    """Write ``line`` plus a trailing newline to ``output_path``.

    Parent directories are created as needed. The file is written as
    UTF-8 so the encoding never depends on the host locale. Returns
    the path that was written, which keeps the function convenient to
    call from a small test harness with a temporary destination.
    """
    validated = validate_entry(line)
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validated + "\n", encoding="utf-8")
    return destination


def main():
    """Write the entry to the default location and confirm it."""
    destination = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} characters to {destination}")


if __name__ == "__main__":
    main()
