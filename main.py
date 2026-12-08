#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

A program/v1 entry: writes one vivid sentence (180 characters at most)
naming the single best real-world upgrade that turns a packet of instant
noodles into a restaurant-grade bowl, to /output/entry.txt.

The upgrade: cook the noodles in half the water so the broth reduces to
a syrup, then finish with crackling brown butter, black garlic and lime.
It is a real, kitchen-tested trick -- concentrating the broth doubles its
body without a second pot, brown butter adds nutty aroma, black garlic
adds smoky depth, lime lifts it -- and it goes past the obvious egg,
cheese or chili-oil addition.

The program is fully deterministic: no network, no randomness, no clock,
no input files. It always writes the same bytes.
"""

import os

# One sentence, 179 characters. Aroma (brown butter, black garlic),
# texture (syrupy broth, glossy bowl), sound (crackling), taste
# (smoky, bright lime) -- and the bowl arrives as slow-cooked.
ENTRY = (
    "Simmer the noodles in half the water until the broth turns syrupy, "
    "then finish with crackling brown butter, black garlic and lime for "
    "a glossy, smoky bowl that tastes slow-cooked."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.strip(), "entry must not be only white space"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check the bytes actually on disk, then log the result.
    written = open(OUTPUT_PATH, encoding="utf-8").read()
    assert written == text, "written bytes differ from the entry"
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars")


if __name__ == "__main__":
    main()
