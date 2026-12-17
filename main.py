"""Midnight Pantry Rescue Recipe Cards entry.

Writes one structured recipe card to /output/entry.txt.
Stdlib only, deterministic, offline.
"""

import os

CARD = """MIDNIGHT CHILLI-CRISP PEANUT NOODLES — 1 serving, 8 min, no shop trip
Need: 90g spaghetti/instant noodles; 32g (2 tbsp) peanut butter; 1 tbsp soy sauce; 2 tsp rice/black vinegar; 1 tsp sugar/honey; 1–2 tsp chilli crisp; 1 small garlic clove grated (or ¼ tsp powder); handful frozen peas (optional).
1. Boil noodles in salted water; peas in for last 60 sec. Save 120ml cooking water; drain, don't rinse.
2. In warm serving bowl, whisk peanut butter, soy, vinegar, sugar, chilli crisp, garlic + 60ml hot noodle water until glossy, pourable like double cream; +1 tbsp water if thick.
3. Tip noodles into sauce; toss 45–60 sec, lifting high. Starch makes it silky and cling to every strand.
4. Taste: vinegar = brightness, soy = salt, chilli = heat. Eat now.
Pro tip: sauce off direct heat — boiling peanut butter splits into oil and grit; residual heat + starchy water emulsifies it to gloss."""


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
