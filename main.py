#!/usr/bin/env python3
"""Donut Duel — 1 kg high-protein donut recipe (make.fun entry).

Emits one complete recipe to /output/entry.txt covering, for a full
kilogram of strong flour: every ingredient with an exact weight
(flour, milk, eggs, sugar, butter, salt, yeast), five numbered
steps with kneading, proofing and frying times and temperatures,
two glaze variations, and three practical tips — donuts that are
not greasy, rise fully, and stay soft.

Formula (baker's percentages on 1000 g flour): 63% liquid made of
480 g milk plus 150 g eggs, 1.2% instant yeast, 1.5% salt, 10%
sugar and 10% butter, yielding 1857 g of brioche-style dough, or
roughly thirty 62 g donuts. Because strong flour needs hydration
time, the dough starts with a 30-minute autolyse and is kneaded to
the windowpane stage, described in beginner-friendly words.

Pure stdlib, fully deterministic: identical output on every run,
with no network access, no input files and no randomness.
"""

import os

LINES = [
    "Pillowy Donuts, 1 kg Strong Flour (makes 30)",
    "",
    "Ingredients: 1000 g high-protein flour, 480 g milk at 38 C, "
    "150 g eggs (3 large), 100 g sugar, 100 g soft butter, 15 g salt, "
    "12 g instant yeast, 1 tsp vanilla.",
    "",
    "1. Mix flour + milk; rest 30 min (autolyse for strong flour).",
    "2. Add yeast, sugar, eggs, salt, vanilla; knead 8 min. Add butter "
    "gradually; knead 7 min more until a piece pulls thin without tearing.",
    "3. Cover; rise 60-75 min at 28 C until doubled.",
    "4. Roll 1.5 cm thick; cut 8 cm rings; rise on parchment 45 min "
    "until puffy (dent springs back slowly).",
    "5. Fry at 175 C, 90 s per side, to golden with a pale ring; rack-drain.",
    "",
    "Glaze 1 vanilla: whisk 300 g icing sugar + 60 ml milk + 1 tsp vanilla; dip warm.",
    "Glaze 2 cinnamon: toss warm donuts in 150 g sugar + 2 tsp cinnamon.",
    "",
    "Tips: 1) Not greasy: hold oil at 175 C, fry few at a time, rack-drain, "
    "never paper. 2) Full rise: doubled, then puffy - cold dough fries dense. "
    "3) Stay soft: stop at golden, store airtight, microwave 10 s next day.",
]

ENTRY = "\n".join(LINES)


REQUIRED = [
    "1000 g high-protein flour",
    "480 g milk",
    "150 g eggs",
    "100 g sugar",
    "100 g soft butter",
    "15 g salt",
    "12 g instant yeast",
    "knead 8 min",
    "rise 60-75 min",
    "175 C",
    "Glaze 1",
    "Glaze 2",
    "1) Not greasy",
    "2) Full rise",
    "3) Stay soft",
]


def check(text):
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    if not 1 <= len(text) <= 1000:
        raise AssertionError(f"entry is {len(text)} chars")
    if not text.strip():
        raise AssertionError("entry is only whitespace")
    # Completeness: every required ingredient, step cue and section.
    missing = [n for n in REQUIRED if n not in text]
    if missing:
        raise AssertionError(f"missing: {missing}")


def main():
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
