"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter (<= 700 characters) to /output/entry.txt.
"""

import os

LETTER = (
    "Hey. I know how this feels \u2014 that sick drop when you realise the money's gone "
    "and it was your own click that did it. I've sat where you are now, replaying it, "
    "wishing I could undo it.\n"
    "\n"
    "Here's the one thing I wish someone had told me then: the mistake isn't losing "
    "the money. It's believing one loss means you're not cut out for this. Everyone who "
    "stays has a story like yours. The ones who make it aren't the ones who never "
    "slipped \u2014 they're the ones who kept the one lesson and went slower next time.\n"
    "\n"
    "So take the hit, write down what you'll do differently, and don't let one bad day "
    "decide who you are. You're still here, and that's the whole start. I'm proud of "
    "you for telling me."
)


def main() -> None:
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    text = LETTER.strip()
    assert 1 <= len(text) <= 700, f"letter is {len(text)} characters, must be 1-700"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
