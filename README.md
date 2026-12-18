# One Line: The Fridge at Midnight

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/qingwaUU/fridge-at-midnight-0851-dec18/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/qingwaUU/fridge-at-midnight-0851-dec18/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-sentence entry for the make.fun bounty "One Line: The Fridge at
Midnight". A small Python program writes the sentence to
`/output/entry.txt`. That is the entire deliverable, deliberately:
one line, one file, and no dependencies beyond the Python standard
library.

## The entry

> I opened the fridge at midnight and found it running a tiny library: the milk was overdue, the eggs were reserved, and I was fined one carrot for browsing.

## The idea

The sentence is built in three moves: a literal scene, an absurd
reclassification, and a reversal that lands on the narrator.

It opens with the plainest possible version of the moment. Somebody
opens a fridge at midnight. There is no metaphor yet and no attitude,
so the reader is standing in a dark kitchen picturing the shelves.
That literal grounding matters, because everything after it is
nonsense, and nonsense reads funnier when it arrives inside a scene
the reader already believes.

The turn is the word "library". The fridge has not been waiting to
judge anyone; it has been running a tiny institution with its own
rules, opening hours, and penalties. Choosing an institution rather
than a mood is the core of the joke. A mood ("the fridge was
disappointed in me") can only repeat one feeling. An institution
comes with a whole rulebook that the sentence can borrow without
explaining, and every borrowed rule can be mapped onto a specific
food.

The colon sets up a list of three, and the list is ordered so that
the first two items train the reader to expect a third item about
food. The milk is "overdue": a library book is overdue, and old milk
is past its date, so the word is accurate in both worlds at once. The
eggs are "reserved": a popular book is reserved for another reader,
and a carton of eggs can be spoken for by tomorrow's breakfast.
Again the term fits both shelves. By the second beat the pattern
feels established, and the reader is quietly predicting something
like "the cheese was on loan".

The third beat breaks the pattern by changing the subject. It is not
another item; it is the narrator, and the narrator is being fined.
That is the surprise twist, and it is also a reversal of the whole
midnight-fridge transaction. The visitor came to take food out. The
fridge instead takes food from the visitor. The fine is denominated
in the fridge's own currency, one carrot, which is small, specific,
and visual. "One carrot" is funnier than "a fine" for the same reason
a library fine of eleven cents is funnier than a round number:
precision implies a whole bureaucracy behind it, with a ledger, a
tariff, and somebody who decided that browsing costs exactly one
carrot and not two.

The final two words, "for browsing", are the hinge that makes the
punishment feel earned. Browsing is what a person does among library
shelves, and it is also exactly what a person does in front of an
open fridge, scanning without committing. One verb covers both
worlds, so the offence is real in both. The narrator is not being
punished randomly; under library law, they were caught browsing
without borrowing, and the tariff is one carrot. Deadpan fairness is
the tone throughout: nobody in the sentence is surprised, and the
narrator reports the fine the way they would report the weather.

On word economy: the sentence is 155 characters, well inside the
280-character limit, and every clause earns its place. The opening
sets the scene, "tiny library" installs the rulebook, the two food
beats establish the mapping, and the fine delivers the reversal.
There is no second sentence and no tag after the payoff, because the
joke is finished the moment the carrot changes hands.

## How to run

Requires Python 3. There are no third-party dependencies.

```bash
python3 main.py
```

The program validates the line, creates the `/output` directory if it
does not exist, writes the entry, and prints a confirmation:

```text
Wrote 155 characters to /output/entry.txt
```

## Output specification

| Property | Value |
| --- | --- |
| Path | `/output/entry.txt` |
| Encoding | UTF-8 |
| Content | The single sentence quoted above |
| Length | 155 characters (limit: 280) |
| Terminator | One trailing newline after the sentence |
| Sentences | Exactly one, ending in a single period |

The sentence itself contains no newline. The trailing newline in the
file is a terminator, not part of the entry. Before writing, the
program checks that the line is between 1 and 280 characters and
contains no newline characters, and raises an error instead of
writing anything if an edit ever breaks those rules.

## Project layout

```text
.
├── main.py    # The entry line, its validation, and the file writer
├── README.md  # This document
└── LICENSE    # MIT license
```

`main.py` holds the sentence in a single `ENTRY_LINE` constant, a
`validate_entry` function that enforces the length and single-line
rules, and a `write_entry` function that creates parent directories
and writes the file as UTF-8. The module docstring records the joke
craft in detail: why the library framing was chosen, how the three
beats escalate, and which familiar angles were deliberately avoided.

## Why this angle

Midnight-fridge jokes have a set of well-worn lanes, and this entry
was written to stay out of all of them. There is no fridge light
acting as a spotlight of shame, and no leftovers passing judgement on
the person who opened the door. Nobody is betraying a diet or
insisting they are "just looking". There is no cold pizza eaten
standing in the glow, no sad shelf of condiments standing in for an
empty life, no expiry-date roulette, and no self-own about having
food at home.

Instead of shame, the engine here is bureaucracy. Reclassifying the
fridge as a tiny library turns a solitary, slightly guilty moment
into an encounter with an institution that has procedures the
narrator never agreed to. That shift changes the narrator's role:
not a sinner caught in the light, but a member of the public who has
wandered into a small, well-run establishment and broken a minor
rule. The humour comes from the mismatch of scale (a whole library,
with fines and reservations, operating between the milk and the eggs)
and from the final reversal, where the person who came for a snack
leaves owing the fridge a carrot.
