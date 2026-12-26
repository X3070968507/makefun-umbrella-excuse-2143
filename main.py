#!/usr/bin/env python3
"""Write one sentence: the excuse a broken umbrella would give.

The umbrella survived a hundred drizzles and gave up in the one real
storm, so its excuse is shameless, oddly reasonable, and specific:
a sideways gust, a bus stop, and an interview two minutes away.
"""

import os

SENTENCE = (
    "In my defence, I survived a hundred drizzles for you, but nobody "
    "warned me the real storm would come sideways at the bus stop two "
    "minutes before your job interview."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
