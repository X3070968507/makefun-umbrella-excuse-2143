#!/usr/bin/env python3
"""Write one sentence: the excuse a broken umbrella would give.

The umbrella survived a hundred drizzles and gave up in the one real
storm, so its excuse is shameless, oddly reasonable, and specific:
a sideways gust, a bus stop, and an interview two minutes away.
It reframes quitting as a labour dispute — management asking for
overtime — which sounds almost reasonable until you notice it chose
the worst possible moment to resign.
"""

from pathlib import Path

SENTENCE = (
    "I didn't break, I resigned — after a hundred drizzles, that "
    "sideways gust at the bus stop, two minutes before your interview, "
    "was clearly management asking for overtime."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(sentence: str) -> str:
    """Enforce the brief: exactly one sentence, 200 characters or fewer."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line, no title or list")
    # One sentence: a single terminal full stop, and no other sentence
    # terminators hiding inside the line.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    if "!" in text or "?" in text:
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    sentence = validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main()
