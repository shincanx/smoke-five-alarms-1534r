"""Five Alarms, Zero Stars — a smoke detector's restaurant review.

The narrator of this one-liner is not a diner at all. It is the smoke
detector bolted to the ceiling above the pass, the one appliance in
the building that nobody thanks and everybody ignores until it starts
screaming. That voice is the whole joke, so every beat of the line is
built to sound like a review written by a witness who was forced to
watch the entire disaster from directly overhead.

The opening beat is the garlic bread. A normal reviewer would say
the starter arrived burnt; the detector says it screamed through it,
because screaming is literally the only thing a smoke detector can
do. The garlic bread is the first course and already the alarm is
going, which tells the reader the kitchen was in trouble before the
mains even left the stove.

The middle beat is the carbonara, and the word choice there is
deliberate: not cooked, not charred, but a cremation. Carbonara is
supposed to be silky egg and cheese clinging to pasta, a sauce that
dies if it gets too hot. Here it has gone so far past scrambled that
the detector applauds the cremation, sarcastic applause from the one
critic who can measure exactly how much smoke a dish produces.

The closing beat is the chef's defence, quoted back at him: extra
crispy. That little euphemism is the punchline's hinge, because the
chef is still pretending this was a technique while five alarms are
sounding over his head. The verdict then lands in the title's own
arithmetic, five alarms and zero stars, a rating no human reviewer
could give but a ceiling full of detectors absolutely can.

Everything else in this file is plumbing. The program uses only the
Python standard library, reads the output directory from the
MAKEFUN_OUTPUT_DIR environment variable, writes the single review
line followed by one newline into entry.txt inside that directory,
and prints the same line to standard output so a human running it
by hand can see exactly what was written.
"""

import os
from pathlib import Path

# The review itself: one line, exactly as the ceiling detector filed it.
ENTRY_TEXT = (
    "I screamed through the garlic bread, applauded the carbonara's "
    "cremation, and still the chef called it 'extra crispy'"
    "—five alarms, zero stars."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
