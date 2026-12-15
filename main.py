#!/usr/bin/env python3
"""Write one short inspired-by perfume recipe to entry.txt."""
import os
import sys

ENTRY_TEXT = """Kitchen Perfumery: Inspired by La Vie Est Belle (30g)
Original blend from public notes, not the proprietary formula. Weigh fragrance oils/accords on a 0.1g scale.
Top: blackcurrant 0.5g, pear 0.7g.
Heart: iris 0.9g, jasmine 0.5g, orange blossom 0.4g.
Base: praline 1.0g, vanilla 0.7g, patchouli 0.3g, tonka bean 0.5g.
Carrier: perfumer's alcohol 24.5g. Total 30.0g.
Method: 1) Add base, then heart, then top oils to a clean glass bottle; swirl 1 minute. 2) Pour in alcohol slowly, cap, shake gently 30 seconds. 3) Label with the date; macerate 14 days in a dark, cool place, shaking daily for the first week. Rest 48 hours; filter only if cloudy.
Safety: Patch-test a little on inner elbow, wait 24 hours, and stop use if irritation occurs. Keep away from flame and eyes."""

NOTES = [
    "blackcurrant", "pear", "iris", "jasmine", "orange blossom",
    "praline", "vanilla", "patchouli", "tonka bean",
]


def main() -> None:
    text = ENTRY_TEXT + "\n"
    assert ENTRY_TEXT.strip(), "entry must not be blank"
    assert len(text) <= 800, f"entry is {len(text)} characters, over the 800 limit"
    lowered = ENTRY_TEXT.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
