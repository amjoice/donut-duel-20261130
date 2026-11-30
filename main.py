#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe — make.fun entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt: exact amounts of flour, yeast, sugar, eggs, milk,
butter and salt; kneading, proofing and frying steps with times and
temperatures; two glaze variations; and three tips for donuts that
are not greasy, rise fully and stay soft.

The dough is a brioche-style donut dough in baker's percentages of
the 1000 g flour: 63% liquid (480 g milk + 150 g eggs), 1.2% instant
yeast, 1.5% salt, 10% sugar, 10% butter — 1857 g of dough, about
thirty 62 g donuts. Strong flour gets a 30-minute autolyse before
kneading and a full knead to the windowpane stage, explained in
plain words for a beginner.

Stdlib only. Deterministic: the same text on every run, no network,
no input files, no randomness.
"""

import os

ENTRY = (
    "Pillowy Donuts, 1 kg Strong Flour (makes 30)\n"
    "\n"
    "Ingredients: 1000 g high-protein flour, 480 g milk at 38 C, "
    "150 g eggs (3 large), 100 g sugar, 100 g soft butter, 15 g salt, "
    "12 g instant yeast, 1 tsp vanilla.\n"
    "\n"
    "1. Mix flour + milk; rest 30 min (autolyse for strong flour).\n"
    "2. Add yeast, sugar, eggs, salt, vanilla; knead 8 min. Add butter "
    "gradually; knead 7 min more until a piece pulls thin without tearing.\n"
    "3. Cover; rise 60-75 min at 28 C until doubled.\n"
    "4. Roll 1.5 cm thick; cut 8 cm rings; rise on parchment 45 min "
    "until puffy (dent springs back slowly).\n"
    "5. Fry at 175 C, 90 s per side, to golden with a pale ring; rack-drain.\n"
    "\n"
    "Glaze 1 vanilla: whisk 300 g icing sugar + 60 ml milk + 1 tsp vanilla; dip warm.\n"
    "Glaze 2 cinnamon: toss warm donuts in 150 g sugar + 2 tsp cinnamon.\n"
    "\n"
    "Tips: 1) Not greasy: hold oil at 175 C, fry few at a time, rack-drain, "
    "never paper. 2) Full rise: doubled, then puffy - cold dough fries dense. "
    "3) Stay soft: stop at golden, store airtight, microwave 10 s next day."
)


def main():
    text = ENTRY
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    assert text.strip(), "entry is only whitespace"
    # Completeness: every required ingredient, step cue and section.
    for needle in (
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
    ):
        assert needle in text, f"missing: {needle}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
