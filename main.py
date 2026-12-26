#!/usr/bin/env python3
"""Write one sentence: the excuse a broken umbrella would give.

The umbrella survived a hundred drizzles and gave up in the one real
storm, so its excuse is shameless, oddly reasonable, and specific:
a sideways gust, a bus stop, and an interview two minutes away.
"""

import os

# Sharpened from a plain "nobody warned me" defence into a resignation:
# the umbrella reframes quitting as a labour dispute, which sounds
# almost reasonable until you notice it chose the worst possible moment.
SENTENCE = (
    "I didn't break, I resigned — after a hundred drizzles, that "
    "sideways gust at the bus stop, two minutes before your interview, "
    "was clearly management asking for overtime."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
