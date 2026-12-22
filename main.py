# SPDX-License-Identifier: MIT
"""Write the Golden Hour kitchen-perfume recipe to /output/entry.txt.

Original inspired-by blend built from J'adore's public note list only;
not the proprietary formula. Amounts are grams for one 10 g bottle:
8.20 g carrier + 1.80 g fragrance oils (18% eau de parfum strength).
"""

from pathlib import Path

# grams of skin-safe fragrance oil per note, grouped by pyramid layer
FORMULA = {
    "base": {"musk": 0.24, "vanilla": 0.14, "cedar": 0.08, "blackberry": 0.08},
    "heart": {
        "jasmine": 0.20, "lily-of-the-valley": 0.12, "tuberose": 0.12,
        "freesia": 0.10, "rose": 0.10, "plum": 0.08, "orchid": 0.06,
        "violet": 0.06,
    },
    "top": {
        "pear": 0.10, "magnolia": 0.08, "melon": 0.06, "peach": 0.06,
        "mandarin": 0.06, "bergamot": 0.06,
    },
}
CARRIER_G = 8.20  # perfumer's alcohol

ENTRY = """Golden Hour — original inspired-by J'adore blend, 10 g eau de parfum.
Carrier: 8.20 g perfumer's alcohol; use skin-safe fragrance oils.
Base: musk 0.24 g, vanilla 0.14 g, cedar 0.08 g, blackberry 0.08 g.
Heart: jasmine 0.20 g, lily-of-the-valley 0.12 g, tuberose 0.12 g, freesia 0.10 g, rose 0.10 g, plum 0.08 g, orchid 0.06 g, violet 0.06 g.
Top: pear 0.10 g, magnolia 0.08 g, melon 0.06 g, peach 0.06 g, mandarin 0.06 g, bergamot 0.06 g.
On a 0.01 g scale, add base oils to the alcohol in a clean 10 ml spray bottle and swirl, then heart oils and swirl again. Add top oils last, cap, shake 10 seconds, and label with the date.
Macerate 14 days in a dark cupboard, shaking every 2-3 days: pear-citrus opens over jasmine-tuberose, drying to soft, wearable vanilla-musk.
Patch test: spray inner elbow once, wait 24 hours, stop if redness/itching appears; avoid broken skin, eyes, flame.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
