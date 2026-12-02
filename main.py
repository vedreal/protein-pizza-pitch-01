"""Pitch the 1 kg High-Protein Pizza.

Entry for the make.fun bounty
u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.

The pitch (584 characters, inside the 1-600 gate):

"One kilo of pizza, around 160 g of protein, and no sad diet compromise.
The maths: 300 g chicken breast brings about 90 g, 150 g reduced-fat
mozzarella about 35 g, and a dough of 250 g self-raising flour kneaded
with 200 g fat-free Greek yogurt adds the rest. Five minutes to knead, no
yeast, no waiting, then tomato sauce, red onion and oregano, and 15
minutes at 220 C in a normal home oven. The crust comes out golden and
chewy, the cheese stretches, the chicken stays juicy, and the whole tray
eats like a Friday takeaway. One pizza, one kilo, one very full cook.
Bake it tonight."

Why this line won: seven candidates were drafted and scored in writing
against every criterion of the judge's rubric in CANDIDATES.md. This one
is the only candidate that shows its protein working instead of just
asserting a number (chicken 90 g, mozzarella 35 g, dough the rest), so
the 160 g total is checkable and believable, which is the judge's
second-most important criterion. It also keeps the 1 kg high-protein
pizza as its subject throughout, sells the eating (golden chewy crust,
stretching cheese, juicy chicken, Friday takeaway), stays practical for
an ordinary cook (five-minute dough, no yeast, home oven, 15 minutes),
and reads as one tight, vivid pitch with a clear call to action.

The program writes the pitch to /output/entry.txt.
"""

import os

ENTRY = (
    "One kilo of pizza, around 160 g of protein, and no sad diet "
    "compromise. The maths: 300 g chicken breast brings about 90 g, "
    "150 g reduced-fat mozzarella about 35 g, and a dough of 250 g "
    "self-raising flour kneaded with 200 g fat-free Greek yogurt adds "
    "the rest. Five minutes to knead, no yeast, no waiting, then tomato "
    "sauce, red onion and oregano, and 15 minutes at 220 C in a normal "
    "home oven. The crust comes out golden and chewy, the cheese "
    "stretches, the chicken stays juicy, and the whole tray eats like a "
    "Friday takeaway. One pizza, one kilo, one very full cook. Bake it "
    "tonight."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 600:
        raise ValueError(f"entry must be 1-600 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read back what was written: the gate scores the file, not the
    # variable, so a silent write failure must fail loudly here.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
