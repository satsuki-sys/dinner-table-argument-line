"""The Dinner Table Argument Line — make.fun entry (v2).

Writes one unpopular food opinion to /output/entry.txt.
Deterministic: the same line, byte for byte, every run.

Revision note: v1 attacked turkey as dry tradition — a fair take, but
seasonal and a flat complaint. v2 goes after the roast potato everyone
fights over at every Sunday roast, with a sharper turn of phrase:
the crispiest one is just a burnt one with good PR.
"""

import os

LINE = "The crispiest roast potato is just a burnt one with good PR, and we all pretend otherwise."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
