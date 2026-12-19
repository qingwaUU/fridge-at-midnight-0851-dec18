"""A Beach Holiday I Could Afford — one-line entry writer.

Construction of the joke:

1. Exact scene, first words: the line opens on the required image itself —
   a fridge opened at midnight — so the premise is established instantly,
   with no setup wasted getting there.

2. Mechanism change: this is not a personified or judging fridge, and it is
   not a snack raid either. Instead the narrator furnishes the scene,
   pulling up a chair and settling in on purpose. The fridge stops being
   an appliance being raided and becomes a holiday destination being
   visited deliberately.

3. Three escalating beats: open the fridge, sit down in front of it, then
   reframe the whole thing as a holiday. Each beat raises the commitment —
   a glance becomes a stay, and a stay becomes a vacation.

4. Concrete specifics: chair, jam, and cold air do the visual work. Jam
   and chair are also near-empty lanes in a census of 9,466 public titles,
   unlike the crowded cheese (372), cake (258), and raccoon (496) lanes,
   so the props themselves help the line stand apart.

5. Punch saved for the final words: "a beach holiday I could finally
   afford" lands last, reframing the cold air as a sea breeze and turning
   the scene into a self-deprecating cost-of-living truth. The laugh and
   the small sting arrive in the same breath, at the very end.

6. Gate: the entry is written to /output/entry.txt as UTF-8, must run
   1-280 characters, and must be one sentence; this line is 131
   characters. The text is a constant on purpose — the script writes
   exactly that line, byte for byte, with no extra newline.
"""

import os

ENTRY = (
    "I opened the fridge at midnight, pulled up a chair, and ate jam "
    "in the cold air like it was a beach holiday I could finally afford."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
