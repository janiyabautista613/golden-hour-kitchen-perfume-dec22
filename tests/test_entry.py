# SPDX-License-Identifier: MIT
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

TOP = {"pear", "melon", "magnolia", "peach", "mandarin", "bergamot"}
HEART = {"jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
         "orchid", "plum", "violet"}
BASE = {"musk", "vanilla", "cedar", "blackberry"}


def test_all_named_notes_in_right_layers():
    assert set(main.FORMULA["top"]) == TOP
    assert set(main.FORMULA["heart"]) == HEART
    assert set(main.FORMULA["base"]) == BASE


def test_amounts_sum_to_10g_at_18_percent():
    oils = sum(sum(layer.values()) for layer in main.FORMULA.values())
    assert abs(oils - 1.80) < 1e-9
    assert abs(oils + main.CARRIER_G - 10.00) < 1e-9
    assert abs(oils / 10.00 - 0.18) < 1e-9
    # pyramid shares of the concentrate: heart-led floral, like the brief
    shares = {k: sum(v.values()) / oils for k, v in main.FORMULA.items()}
    assert shares["heart"] > shares["base"] > shares["top"]
    assert abs(sum(shares.values()) - 1.0) < 1e-9


def test_every_amount_appears_in_entry():
    for layer in main.FORMULA.values():
        for note, grams in layer.items():
            assert f"{note} {grams:.2f} g" in main.ENTRY
    assert f"{main.CARRIER_G:.2f} g" in main.ENTRY


def test_gate_and_required_parts():
    assert 1 <= len(main.ENTRY) <= 900
    assert main.ENTRY.strip()
    low = main.ENTRY.lower()
    for needle in ("base", "heart", "top", "macerate 14 days", "patch test",
                   "24 hours", "inspired-by"):
        assert needle in low
    # mixing order is base -> heart -> top in the text
    assert low.index("add base") < low.index("then heart") < low.index("add top")
