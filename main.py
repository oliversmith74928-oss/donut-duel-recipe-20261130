"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic:
no clock, no randomness, no network, no file reads.

Baker's percentages (flour = 100%): yeast 1.1%, sugar 12%, eggs 10%,
milk 43%, butter 8%, salt 1.6%. Liquid (milk + eggs) is about 53%
hydration, right for a strong flour that needs a good knead and rest.
"""

import os

RECIPE = """Pillowy High-Protein Donuts — makes about 24.

Ingredients: 1000 g high-protein flour (100%), 11 g instant yeast (1.1%), 120 g caster sugar (12%), 2 large eggs, about 100 g (10%), 430 ml warm whole milk (43%), 80 g soft unsalted butter (8%), 16 g fine salt (1.6%).

1. Mix flour, yeast, sugar, salt. Add eggs and milk (35 C); knead 8 min, add butter, knead 4 more min until smooth. Rest 15 min.
2. Proof 60-75 min at 26-28 C until doubled. Roll 1.5 cm thick, cut 8 cm rings, proof 30-40 min until puffy.
3. Fry at 175-180 C, 60-90 seconds per side, until deep golden. Drain 2 min on a wire rack.

Toppings: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar: toss hot donuts in 100 g sugar with 2 tsp cinnamon.

Tips: (1) Keep oil at 175-180 C; cooler oil makes greasy donuts. (2) Do not over-proof, or they deflate in the fryer. (3) Cool on a rack, not paper, to keep the crust crisp.
"""


def main():
    # The gate requires 1-1000 characters of non-whitespace text.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
