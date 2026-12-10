#!/usr/bin/env python3
"""Write one original Sauvage-inspired DIY perfume recipe.

The formula is built only from the public note architecture named in the
bounty brief. It is an inspired-by home blend, not the commercial formula.
"""

import os

RECIPE = """SAUVAGE AT HOME, 30 ml spray (inspired-by original, not Dior's formula)
Concentrate 5.4 ml - TOP: Calabrian bergamot FCF oil 1.6 ml. HEART: lavender oil 0.9 ml, Sichuan pepper oil 0.25 ml, star anise oil 0.15 ml. BASE: ambroxan 10% in ethanol 2.0 ml, vanilla absolute 10% in ethanol 0.5 ml. Bergamot leads, spice accents, ambroxan dry-down.
In a clean glass vial add base first, then heart, bergamot last. Swirl 1 min, rest concentrate 48 h, then add 96% perfumer's ethanol to 30.0 ml total (~24.6 ml): 18% concentrate, strong eau de toilette.
Macerate sealed, cool and dark, 14 days, shaking gently daily in week 1. If cloudy, chill 2 h and filter once through paper. Bottle in a labelled sprayer; rest 48 h before wearing.
Safety: patch-test 1 spray on inner elbow, wait 24 h; stop if itching/redness, keep off broken skin and eyes. Ethanol is flammable: blend ventilated, away from flame, sparks and heat; no smoking. Store upright, cool and dark, away from children/pets; use within 12 months.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(RECIPE)
    except OSError:
        # Local test fallback when /output is not writable.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(RECIPE)


if __name__ == "__main__":
    main()
