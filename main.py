#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Donut Duel: The 1 kg High-Protein Recipe".

Writes one complete donut recipe for 1 kg of high-protein flour
(1-1000 characters, UTF-8) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt, then verifies the written bytes.

Baker's percentages on 1000 g flour: yeast 1.2%, sugar 12%, salt 1.8%,
eggs 15%, milk 48%, butter 10%; total hydration (milk + eggs) 63%.
Dough total 1880 g -> 26 rings at 70 g each.
"""

import os
import sys

# Baker's percentages on 1000 g flour (grams), verified against the recipe.
BAKERS_PCT = {
    "flour": 1000,
    "yeast": 12,    # 1.2%
    "sugar": 120,   # 12%
    "salt": 18,     # 1.8%
    "eggs": 150,    # 15%
    "milk": 480,    # 48%
    "butter": 100,  # 10%
}


def check_bakers_pct():
    """Verify the recipe amounts match the documented baker's percentages.

    Guards against a typo in the recipe text: hydration (milk + eggs)
    must be 63% of flour weight and the dough total must be 1880 g.
    """
    flour = BAKERS_PCT["flour"]
    hydration = (BAKERS_PCT["milk"] + BAKERS_PCT["eggs"]) / flour
    if abs(hydration - 0.63) > 1e-9:
        raise ValueError("hydration is %.3f, expected 0.63" % hydration)
    total = sum(BAKERS_PCT.values())
    if total != 1880:
        raise ValueError("dough total is %d g, expected 1880 g" % total)
    for name, grams in BAKERS_PCT.items():
        if name != "flour" and str(grams) not in ENTRY:
            raise ValueError("amount %d g for %s missing from entry" % (grams, name))

ENTRY = (
    "Fresh from the fryer: golden rings, crisp shell, cloud-soft crumb. Makes 26.\n"
    "\n"
    "Dough: 1000 g high-protein bread flour, 12 g instant yeast, 120 g sugar, "
    "18 g salt, 3 eggs (150 g), 480 g warm milk (30C), 100 g butter, 2 tsp vanilla.\n"
    "\n"
    "1. Mix flour, yeast, sugar, salt; add eggs, milk, vanilla. Rest 20 min; "
    "knead 10-12 min to windowpane. Add butter; knead 3 min more.\n"
    "2. Cover; rise 60-90 min at 26-28C till doubled. Roll 1.5 cm thick; cut "
    "26 rings (70 g each). Rest 15 min; proof 30-45 min till puffy.\n"
    "3. Fry at 175C, 90 seconds a side, 3-4 at a time, till deep golden. "
    "Drain on a wire rack.\n"
    "\n"
    "Toppings: (1) Vanilla glaze: 200 g icing sugar + 3 tbsp milk + 1 tsp "
    "vanilla; dip while warm. (2) Cinnamon sugar: toss warm donuts in 100 g "
    "sugar + 2 tsp cinnamon.\n"
    "\n"
    "Tips: (1) Keep oil at 175C: cooler oil turns greasy, hotter leaves raw "
    "centres. (2) Never over-proof: poke should spring back slowly, or rings "
    "fry flat. (3) Cool on a rack, not paper, so bottoms stay crisp; keep "
    "airtight to stay soft."
)


def validate(text):
    """Enforce the sealed gate from RULES: 1-1000 chars, not only whitespace."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry is %d chars, must be 1-1000" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    check_bakers_pct()
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != text:
        raise ValueError("written entry.txt does not match ENTRY")
    print("wrote %s: %d chars" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
