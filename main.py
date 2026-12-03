"""Fridge Raid Breakfast entry: writes the fixed recipe text to entry.txt.

The recipe is kept verbatim in ENTRY below; main() only validates its
length and writes it to the output file.
"""

import os

ENTRY = """Fridge-Raid Protein Power Skillet (10 min, 1 pan)
Serves 1. ~38g protein, cheap, no fancy kit.

Ingredients
- 3 eggs
- 40g oats (about 5 tbsp)
- 100g Greek yogurt
- 1 slice bread, torn into pieces
- 100g frozen peas or mixed veg
- 1 tsp oil, pinch of salt, black pepper and chilli flakes
- 80ml water

Method
1. Heat oil in a non-stick pan, medium-high. Toast bread 2 minutes until crisp at edges; tip onto a plate.
2. Same pan: add frozen veg and water. Cook 3 minutes, stirring, until hot and water mostly gone.
3. Stir in oats; cook 1 minute until thick.
4. Whisk eggs, yogurt, salt, pepper. Lower heat, pour over oats/veg. Stir slowly 2-3 minutes until just set and creamy.
5. Fold toast back in, shower with chilli flakes, eat from the pan.

Savoury oats bulk it out, yogurt keeps eggs soft, toast adds crunch, peas add sweetness. ~38g protein keeps you full through lectures. Any frozen veg works; hot sauce on top if you have it."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    text = ENTRY.rstrip("\n") + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
