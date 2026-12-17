"""Luxury vanilla-coffee room scent, from ordinary kitchen ingredients.

Writes the recipe (<=800 characters, the gate cap) to /output/entry.txt,
or ./entry.txt when /output does not exist. Room scent only: a stovetop
simmer pot, nothing for skin, no flammable solvents.
"""
import os

# Quantities are weighed for a small saucepan; the ratio is the point:
# coffee is the bass note, vanilla the silk, orange and spice the lift.
INGREDIENTS = [
    ("water", "500 ml"),
    ("whole coffee beans, lightly cracked", "40 g"),
    ("vanilla extract", "10 ml (2 tsp)"),
    ("dark brown sugar", "20 g"),
    ("orange peel, pith trimmed", "15 g"),
    ("cinnamon stick", "5 g (1 stick)"),
    ("whole cloves", "2 g (about 6)"),
    ("fine sea salt", "1 g (a pinch)"),
]

STEPS = [
    "1. Add everything to a small saucepan; the salt stops the sweetness "
    "turning cloying.",
    "2. Bring just to a simmer over low heat, never a rolling boil, "
    "which scorches the sugar.",
    "3. Simmer uncovered 25 minutes, topping up with hot water if it "
    "drops by a third.",
    "4. Rest off the heat 5 minutes, then carry the pan to the room "
    "you want scented.",
]

SCENT = ("Scent: a hotel-lobby latte -- dark roast and caramelised sugar "
         "under warm vanilla, brightened by orange oil and a whisper "
         "of clove. Room scent only; do not apply to skin.")


def build_recipe():
    lines = ["Vanilla-Coffee Room Scent (simmer pot)"]
    lines += [f"- {name}: {amount}" for name, amount in INGREDIENTS]
    lines += STEPS
    lines.append(SCENT)
    return "\n".join(lines)


def main():
    text = build_recipe()
    assert len(text) <= 800, len(text)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {out}: {len(text)} chars")


if __name__ == "__main__":
    main()
