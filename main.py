"""Petit Matin: an original Coco Mademoiselle-inspired home perfume recipe.

Writes the contest entry to /output/entry.txt (the harness location).
The recipe is deliberately beginner-sized: one 30 ml spray bottle,
drop counts instead of scales, a 48-hour rest instead of long maceration,
and a base-first mixing order so the long-lasting notes anchor the blend
before the volatile citrus goes in.
"""

import os

RECIPE = """Petit Matin — Coco Mademoiselle-inspired spray (30 ml, ~18% oils, about $6)

Need: 24 ml perfumer's alcohol (or 95% vodka), 30 ml spray bottle, teaspoon, oils below.

1. Base first, in bottle: 12 drops patchouli, 6 vetiver, 10 vanilla, 12 white musk — the warm, clean tail that lingers.
2. Heart: 14 May rose (or rose), 10 jasmine, 8 lychee. Lychee is the trick: its juicy lift stops rose turning soapy.
3. Top: 18 Sicilian/sweet orange, 14 bergamot (FCF) — bright first, like peeling citrus over petals.
4. Add alcohol, cap, shake 30 seconds. Rest 48 hours in a dark cupboard, shaking daily. No long maceration.
5. Patch-test inside elbow; wait a day. Spray wrists/neck, don't rub.

Too sharp? +4 musk. Too sweet? +3 bergamot. Keeps 6 months; avoid eyes, flames, broken skin.
"""


# Every public note from the brief must appear, in its own layer's step,
# so a future tweak to the wording cannot silently drop one.
REQUIRED_NOTES = (
    "orange", "bergamot",            # top
    "rose", "jasmine", "lychee",     # heart
    "patchouli", "vetiver", "vanilla", "white musk",  # base
)


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 800, len(text.strip())
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, f"recipe dropped notes: {missing}"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local run without a writable /output: fall back beside the script.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"[wrote {len(text.strip())} characters to {path}]")


if __name__ == "__main__":
    main()
