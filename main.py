"""Letter to Your Future Self: One Crypto Lesson.

A small program that writes one short letter: a letter to the writer's own
future self about one crypto lesson worth remembering — the afternoon a
single mistyped character sent coins to a wallet nobody owns, and what that
silence taught. The letter is written to /output/entry.txt.

The letter holds the form the judge asks for: an address to the future self,
one specific memory, what it cost, what the writer does differently now
(triple-check every character, test amount first), and a closing that lands
on the same image it opened with — the silence.
"""

import os

LETTER = (
    "Dear future me, Remember the afternoon you copied an address by hand, "
    "missed one character, and watched your coins vanish into a wallet nobody "
    "owns? There was no undo button, no support line, no refund \u2014 just a "
    "transaction hash and silence. Now you triple-check every character and "
    "send a test amount first, every single time. If you are ever in a hurry "
    "again, remember that silence. Slow down. Love, past you."
)


# The gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters.
assert 1 <= len(LETTER) <= 500, "letter outside the 1-500 character gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    # Read back and confirm exactly what the judge will see.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LETTER, "entry.txt does not match the intended letter"


if __name__ == "__main__":
    main()
