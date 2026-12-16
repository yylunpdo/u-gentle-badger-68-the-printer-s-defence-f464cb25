"""The Printer's Defence: one line, spoken by the printer itself.

The joke: the printer jammed five minutes before the deadline, but
its defence is that the document was still called FINAL_final2 --
if even the human did not believe it was finished, the printer was
not going to pretend either. First person, plain English, no
brands, no links, well inside the 200-character gate.
"""

import os

LINE = (
    "I jammed five minutes before your deadline because the file "
    "was called FINAL_final2 — if you didn't believe it was "
    "finished, why should I?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
