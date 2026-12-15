#!/usr/bin/env python3
"""Generate the Kitchen Perfumery entry text.

The recipe below is an original home blend built around the nine
publicly listed notes of La Vie Est Belle. It is not, and does not
claim to be, the house formula. Amounts are grams, chosen so a
kitchen scale that reads to a tenth of a gram can weigh every line.
"""

import os
import sys

# Each layer pairs a display label with its (note, grams) lines, in
# the order the finished recipe presents them: bright top first,
# floral heart in the middle, sweet base last.
LAYERS = [
    ("Top", [("blackcurrant", 0.5), ("pear", 0.7)]),
    ("Heart", [("iris", 0.9), ("jasmine", 0.5), ("orange blossom", 0.4)]),
    (
        "Base",
        [
            ("praline", 1.0),
            ("vanilla", 0.7),
            ("patchouli", 0.3),
            ("tonka bean", 0.5),
        ],
    ),
]

CARRIER_NAME = "perfumer's alcohol"
CARRIER_GRAMS = 24.5

TITLE = "Kitchen Perfumery: Inspired by La Vie Est Belle (30g)"
INTRO = (
    "Original blend from public notes, not the proprietary formula. "
    "Weigh fragrance oils/accords on a 0.1g scale."
)
METHOD = (
    "Method: 1) Add base, then heart, then top oils to a clean glass "
    "bottle; swirl 1 minute. 2) Pour in alcohol slowly, cap, shake "
    "gently 30 seconds. 3) Label with the date; macerate 14 days in a "
    "dark, cool place, shaking daily for the first week. Rest 48 "
    "hours; filter only if cloudy."
)
SAFETY = (
    "Safety: Patch-test a little on inner elbow, wait 24 hours, and "
    "stop use if irritation occurs. Keep away from flame and eyes."
)

CHARACTER_LIMIT = 800


def format_layer(label, ingredients):
    """Render one layer as 'Label: note 0.0g, note 0.0g.'"""
    parts = [f"{name} {grams:.1f}g" for name, grams in ingredients]
    return f"{label}: " + ", ".join(parts) + "."


def fragrance_grams():
    """Total grams of fragrance oils across all three layers."""
    return sum(grams for _label, items in LAYERS for _name, grams in items)


def build_entry():
    """Assemble the full entry text, ending with a single newline."""
    total = fragrance_grams() + CARRIER_GRAMS
    lines = [TITLE, INTRO]
    lines.extend(format_layer(label, items) for label, items in LAYERS)
    lines.append(f"Carrier: {CARRIER_NAME} {CARRIER_GRAMS:.1f}g. Total {total:.1f}g.")
    lines.append(METHOD)
    lines.append(SAFETY)
    return "\n".join(lines) + "\n"


EXPECTED_TOTAL_GRAMS = 30.0


def check_entry(text):
    """Guard the hard rules: batch total, length cap, all nine notes."""
    total = fragrance_grams() + CARRIER_GRAMS
    if abs(total - EXPECTED_TOTAL_GRAMS) > 1e-9:
        raise ValueError(
            f"batch totals {total:.1f}g; expected {EXPECTED_TOTAL_GRAMS:.1f}g"
        )
    if len(text) > CHARACTER_LIMIT:
        raise ValueError(f"entry runs {len(text)} characters; cap is {CHARACTER_LIMIT}")
    lowered = text.lower()
    for _label, items in LAYERS:
        for name, _grams in items:
            if name not in lowered:
                raise ValueError(f"note missing from entry: {name}")


def main(argv):
    entry = build_entry()
    check_entry(entry)
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
