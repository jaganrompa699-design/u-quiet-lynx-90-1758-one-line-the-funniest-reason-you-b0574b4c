"""One Line: The Funniest Reason You Are Running Late Today.

Writes a single late excuse to /output/entry.txt. The line was picked
from a field of candidates (a barista spelling a name so wrong the
coffee needed its owner to show up, a toddler pressing every elevator
button like a tiny DJ, a spider in the shower defending its lease)
for being the most unexpected, vivid and quotable in one sentence:
an animal antagonist, a toll booth that is not there, and a
punchline paid in dignity.
"""

import os

LINE = (
    "Sorry I'm late \u2014 a one-eyed goose blocked the parking lot "
    "demanding a toll, and all I had was exact change in dignity."
)


def check_gate(text: str) -> None:
    # The sealed gate: UTF-8 text of 1 to 200 characters, not only
    # white space. Fail loudly here rather than ship an invalid line.
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} characters, gate is 1-200")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text:
        raise ValueError("line must be a single line")


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
