#!/usr/bin/env python3
"""One Perfect Dish: Gudeg Jogja.

A small program whose output is one concrete Indonesian recipe: the dish,
its ingredients with amounts, and clear steps a home cook can follow.
Run: python3 main.py  ->  writes the recipe to /output/entry.txt
"""

import os

RECIPE = """Gudeg Jogja (Yogyakarta, serves 4)
Slow-braised young jackfruit in coconut milk - sweet, savoury, deeply aromatic.

Ingredients: 500 g young jackfruit, boiled and shredded; 400 ml coconut milk; 2 tbsp palm sugar; 6 shallots; 4 garlic cloves; 3 cm galangal, bruised; 2 bay leaves; 1 tsp ground coriander; 1 tsp salt; 2 teak leaves (optional, for colour); 2 boiled eggs, peeled.

Steps:
1. Blend the shallots, garlic and coriander with a splash of water into a smooth paste.
2. In a heavy pot, combine the jackfruit, spice paste, galangal, bay leaves, teak leaves and coconut milk.
3. Simmer on low heat for 90 minutes, stirring now and then, until the jackfruit turns deep brown and the sauce thickens.
4. Stir in the palm sugar and salt; add the eggs for the last 20 minutes so they soak up the sauce.
5. Rest 10 minutes. Serve warm with steamed rice, krecek and sambal.

The kitchen smells of caramelised coconut and warm spice; the jackfruit eats like tender pulled meat.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    # The sealed scorer only accepts 1-1000 characters of UTF-8 text.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} characters, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
