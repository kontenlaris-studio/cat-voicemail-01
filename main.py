#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun one-liner entry.

The line is the whole entry: a voicemail greeting recorded by Miso, a cat
who treats the phone's beep as her own sound effect. The joke grows from
the voicemail's real mechanism — the beep — and re-explains it as the cat
knocking the phone off the table, which is the most cat thing a cat can do
to a phone. 112 characters, inside the 120 cap, and it reads cleanly aloud:
one breath, no tongue-twisters, punch in the final clause.
"""

import os

# The entry: one concrete scene, punch in the final clause.
LINE = (
    "You reached Miso's voicemail. I'm asleep on your laptop, "
    "the beep means I knocked the phone off the table again."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
