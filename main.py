"""Pitch the 1 kg High-Protein Pizza.

Writes one deterministic pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3, standard library only: no randomness,
no clock, no network.
"""

import os

PITCH = (
    "One kilo of pizza, around 145 g of protein, and not a single sad "
    "bite. The base is a two-ingredient dough: 200 g Greek yoghurt "
    "(20 g protein) kneaded with 200 g self-raising flour, rolled thin "
    "and baked at 220 C until it puffs golden. Then 150 g passata, "
    "150 g low-fat mozzarella (36 g protein) that bubbles and blisters, "
    "and 200 g chicken breast (62 g protein) slicked in garlic and "
    "smoked paprika, finished with two whisked egg whites. Crisp crust, "
    "tangy sauce, stretchy cheese, smoky chicken, every slice. "
    "Supermarket ingredients, one home oven, 15 minutes. Bake it tonight."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
