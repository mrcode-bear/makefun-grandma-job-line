"""Explain Your Job to Grandma in One Line: one sentence, max 25 words.

Revision: verified locally at 24 words; parrot analogy kept for clarity.
"""

import os

LINE = (
    "Grandma, I teach a very fast parrot in a computer to answer nicely "
    "by asking it questions the way you'd ask a stubborn neighbor."
)

assert len(LINE.split()) <= 25, len(LINE.split())
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
