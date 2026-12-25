"""Empty Mug, 3 PM: The Refill Text.

One text message, under 159 characters, written to entry.txt.
The line: the mug saw its owner with the giant beige Stanley and
feels betrayed since the 8:15 soulmate oath.
"""
import os

# Revised after a local run: the Stanley betrayal beat the
# kettle-threat draft; soulmates at 8:15 kept as the timestamp.
TEXT = (
    "Saw you with that giant beige Stanley. We swore we were "
    "soulmates at 8:15. Put the water down and refill me."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) < 159, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
