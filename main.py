#!/usr/bin/env python3
"""One Perfect Dish: Rendang Padang.

Prints the recipe to stdout and writes the exact same text to
/output/entry.txt. Standard library only.
"""

import os

RECIPE = """RENDANG PADANG - Slow-Braised Beef in Coconut and Spice

For 4: 500 g beef chuck, cut in 4 cm cubes; 400 ml coconut milk;
2 stalks lemongrass, bruised; 3 kaffir lime leaves; 1 turmeric
leaf, knotted; 2 tbsp tamarind water.

Spice paste: 8 dried red chillies, soaked; 6 shallots; 4 garlic
cloves; 3 cm ginger; 3 cm galangal; 1 tsp turmeric; 1 tsp
coriander; 1/2 tsp cumin.

Blend the paste smooth. Simmer paste and coconut milk in a heavy
pot over medium heat, stirring, until the oil splits and the paste
smells nutty, about 10 minutes. Add the beef, lemongrass, leaves
and tamarind; season with 1 tsp salt and 1 tsp palm sugar. Keep at
the barest simmer, lid ajar, 2 1/2 to 3 hours, stirring every 20
minutes so nothing catches. It is done when the sauce has reduced
to a dark, oily glaze that clings to the meat and the beef yields
to a fork with no resistance. Rest 10 minutes. Serve with steamed
rice. The first bite is warm spice, coconut caramel, and beef
that falls apart.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    print(text, end="")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
