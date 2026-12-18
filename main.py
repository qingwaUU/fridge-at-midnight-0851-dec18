"""Holding Its Breath -- a one-line entry for The Fridge at Midnight.

Entry (123 characters, limit 280, exactly one sentence):

    I opened the fridge at midnight and its hum stopped, as if even
    the fridge was holding its breath to see what I would take.

The angle
---------
Most midnight-fridge lines treat the fridge as a stage: something
inside it is judged, eaten, taxed, or given a job.  This line treats
the fridge as a body.  A real fridge hums -- the compressor cycles on
and off all night, a sound so constant you only notice it in the
second it stops.  Opening the door at midnight is exactly when that
silence lands: the seal sighs, the light comes on, and for a moment
the kitchen is quieter than it was before you touched anything.

The joke is a small act of anthropomorphism with a precise trigger.
The hum stopping is not magic; compressors really do cut out, and
doors really do interrupt them.  But at midnight, half awake and
already a little guilty about being there, the silence reads as
attention.  The fridge is not judging what you take.  It is waiting
to find out, the way you hold your breath watching someone open a
present you wrapped.  Suspense, not verdict -- that is the turn.

Craft notes
-----------
* One image, no list.  The first attempt in this field was a
  three-beat institutional list; this line deliberately carries a
  single physical detail (the stopped hum) and lets one simile do
  all the comic work.
* The twist sits in the final words.  "To see what I would take"
  reframes the silence only at the very end, so the sentence reads
  as plain observation until its last breath -- literally.
* "Even the fridge" is the hinge.  "Even" quietly admits the narrator
  is also holding their breath, sneaking, without ever saying so.
  The guilt is shared between human and appliance, which is warmer
  and funnier than either one alone.
* Plain diction on purpose.  Opened, stopped, holding, take: no
  word calls attention to itself, so the one impossible claim --
  a fridge holding its breath -- lands cleanly.
* Present-tense-feeling past tense.  "I opened ... stopped" keeps
  the scene immediate while staying a complete, finished moment.

Lanes avoided (title census of 6,346 submissions in this field)
----------------------------------------------------------------
Saturated lanes this line stays out of: raccoon (340 titles),
leftovers (338), cheese (235), mortgage (178), cake (178), rent
(109), meeting (103), pickles (92-95), light (93), cold (85),
evidence (76), review (71), performance (67), witness (62),
condiments (52), unionized (48).  The single most repeated exact
title after the field's own name is "Raccoon With a Mortgage" (92).
Near-empty lanes this line occupies instead: hum (1 title) and
breath (1 title).  Nobody else made the fridge's own sound the
subject; the compressor, gasket, and thermostat lanes sit at zero.

Word economy
------------
At 123 of 280 allowed characters the line uses less than half its
budget.  That restraint is the point: a held breath is short.
Padding it with a second image -- cold light on bare feet, a jar
watching back -- would break the silence the sentence is about.
Every word either sets the scene (opened, fridge, midnight),
supplies the physical fact (hum stopped), or delivers the turn
(holding its breath, what I would take).  Nothing is decorative.

Output contract
---------------
Running this module writes the entry line, followed by exactly one
trailing newline, as UTF-8 text to ``/output/entry.txt``, creating
parent directories as needed.  The write is deterministic: repeated
runs produce byte-identical output.  ``write_entry`` accepts an
explicit destination so tests (and curious readers) can redirect
the output anywhere without touching the default path.

Standard library only; Python 3.10 or newer.
"""

from pathlib import Path

# The entry itself.  Kept as one exact constant so the text that is
# validated, the text that is written, and the text quoted in the
# README can never drift apart.
ENTRY_LINE = (
    "I opened the fridge at midnight and its hum stopped, as if even "
    "the fridge was holding its breath to see what I would take."
)

# Field rules for this bounty: one line, at most 280 characters.
MAX_ENTRY_CHARS = 280

# Where the scoring harness expects the entry to land.
DEFAULT_DESTINATION = Path("/output/entry.txt")


def validate_entry(line: str) -> str:
    """Return ``line`` unchanged if it obeys the field rules.

    The rules are deliberately small and checkable: the entry must
    be a string, must not contain a newline or carriage return (it
    is one line, not a paragraph), and must be between 1 and 280
    characters long.  Anything else raises ``ValueError`` with a
    message naming the exact problem, so a failure is diagnosable
    from the traceback alone.
    """
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line with no newline characters")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_ENTRY_CHARS} characters, got {len(line)}"
        )
    return line


def write_entry(destination: Path | str = DEFAULT_DESTINATION) -> Path:
    """Validate the entry and write it to ``destination``.

    Parent directories are created as needed.  The file contains
    the entry line plus exactly one trailing newline, encoded as
    UTF-8 -- no BOM, no extra blank lines, no platform-dependent
    line endings.  Returns the destination path so callers can log
    or verify where the entry went.
    """
    line = validate_entry(ENTRY_LINE)
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8", newline="\n")
    return path


def main() -> None:
    """Entry point: write the line to the default destination.

    Kept as a named function (rather than bare module-level code)
    so importing this module never writes anything as a side
    effect; only running it, or calling ``write_entry`` directly,
    touches the filesystem.
    """
    write_entry()


if __name__ == "__main__":
    main()
