"""Build the Donut Duel entry text for 1 kg of high-protein flour.

The recipe lives below as plain data -- one table of ingredients with
baker's percentages, one ordered list of method steps, two toppings and
three tips -- and the second half of this file turns that data into the
single text the grader reads. Nothing here touches the clock, the
network or any randomness, so repeated runs print identical bytes.
"""

import os

# Every amount is weighed against 1 kg of flour; the percentage in
# each row is that ingredient's share of the flour weight.
INGREDIENTS = [
    ("high-protein flour", "1 kg", None),
    ("instant yeast", "11 g", "1.1%"),
    ("caster sugar", "120 g", "12%"),
    ("large eggs", "2 (~100 g)", "10%"),
    ("warm whole milk", "430 ml", "43%"),
    ("soft unsalted butter", "80 g", "8%"),
    ("fine salt", "16 g", "1.6%"),
]

# The method, in the order a beginner should follow it. Times and
# temperatures are written into each step so none can be missed.
STEPS = [
    "Mix flour, yeast, sugar and salt.",
    "Add eggs and milk at 35 C; knead 8 min.",
    "Add butter; knead 4 min more until smooth.",
    "Rest 15 min.",
    "Proof 60-75 min at 26-28 C until doubled.",
    "Roll 1.5 cm thick; cut 8 cm rings. Proof 30-40 min until puffy.",
    "Fry at 175-180 C, 60-90 seconds a side, until deep golden.",
    "Drain 2 min on a wire rack.",
]

# Two ways to finish the donuts; each entry is a name plus its own
# short instruction, kept separate so either can be swapped alone.
TOPPINGS = [
    (
        "Vanilla glaze",
        "whisk 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; "
        "dip warm donuts",
    ),
    (
        "Cinnamon sugar",
        "toss hot donuts in 100 g sugar with 2 tsp cinnamon",
    ),
]

# Three things that keep the batch from going greasy, flat or soggy.
TIPS = [
    "Keep oil at 175-180 C; cooler oil makes greasy donuts.",
    "Do not over-proof, or rings deflate in the fryer.",
    "Cool on a rack, not paper, to keep the crust crisp.",
]


def _ingredient_line(item):
    """Render one ingredient row, with its baker's percentage if any."""
    name, amount, pct = item
    if pct is None:
        return "%s %s" % (amount, name)
    return "%s %s (%s)" % (amount, name, pct)


def _numbered(items):
    """Join steps as '1. ... 2. ...' so the order stays obvious."""
    numbered = []
    for index, item in enumerate(items, start=1):
        numbered.append("%d. %s" % (index, item))
    return " ".join(numbered)


def section(title, body):
    """Join a section heading with its body text, 'Title: body'."""
    return "%s: %s" % (title, body)


def build_entry():
    """Assemble the five sections into one complete recipe text."""
    heading = "1 kg High-Protein Donuts (about 24)"
    pantry = section(
        "Ingredients",
        "; ".join(_ingredient_line(i) for i in INGREDIENTS) + ".",
    )
    method = section("Method", _numbered(STEPS))
    finish = section(
        "Toppings",
        ". ".join("%s: %s" % (name, how) for name, how in TOPPINGS) + ".",
    )
    advice = section("Tips", " ".join(TIPS))
    return "\n\n".join([heading, pantry, method, finish, advice]) + "\n"


def validate_entry(text):
    """Check the assembled entry before it is written out.

    The entry must be non-empty, under a thousand characters, and
    carry every section the grader looks for; each of the data lists
    behind it must be non-empty too, so a typo that empties one list
    is caught here rather than silently producing a partial recipe.
    """
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 characters"
    for marker in ("Ingredients:", "Method:", "Toppings:", "Tips:"):
        assert marker in text, "entry is missing section %s" % marker
    assert INGREDIENTS, "ingredient list must not be empty"
    assert STEPS, "method steps must not be empty"
    assert TOPPINGS, "topping list must not be empty"
    assert TIPS, "tips list must not be empty"


def main():
    """Write the assembled recipe to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    validate_entry(text)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
