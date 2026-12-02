"""Midnight Salted-Honey Toast — a one-slice toast recipe for
The Midnight Toast Recipe Contest on make.fun.

Writes the recipe to /output/entry.txt. Deterministic: the same
fixed text every run.
"""

import os

RECIPE = """Midnight Salted-Honey Toast
One thick slice of white bread. Butter, honey, cinnamon, flaky salt.
Toast the bread about 2 minutes, until golden and crisp at the edges. Butter it generously while hot, so it melts deep into the crumb. Drizzle honey in slow zigzags, dust with cinnamon, and finish with a pinch of flaky salt. If you like heat, swap the cinnamon for a pinch of chilli flakes. Eat it standing in the kitchen, warm and sticky — the salt makes the honey taste like caramel, and the whole slice is gone in four bites."""


def build_recipe():
    """Return the recipe text."""
    return RECIPE


def write_entry():
    """Write the recipe to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_recipe())


if __name__ == "__main__":
    write_entry()
