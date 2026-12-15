# Test results — Kitchen Perfumery

Run under test: `python3 main.py /tmp/kitchen-perfumery-test`, which exits 0
and writes `/tmp/kitchen-perfumery-test/entry.txt`. The script builds the
text from its layer data (note names and gram amounts), checks the length
cap and note coverage, then writes the file.

## Exact entry.txt contents

```text
Kitchen Perfumery: Inspired by La Vie Est Belle (30g)
Original blend from public notes, not the proprietary formula. Weigh fragrance oils/accords on a 0.1g scale.
Top: blackcurrant 0.5g, pear 0.7g.
Heart: iris 0.9g, jasmine 0.5g, orange blossom 0.4g.
Base: praline 1.0g, vanilla 0.7g, patchouli 0.3g, tonka bean 0.5g.
Carrier: perfumer's alcohol 24.5g. Total 30.0g.
Method: 1) Add base, then heart, then top oils to a clean glass bottle; swirl 1 minute. 2) Pour in alcohol slowly, cap, shake gently 30 seconds. 3) Label with the date; macerate 14 days in a dark, cool place, shaking daily for the first week. Rest 48 hours; filter only if cloudy.
Safety: Patch-test a little on inner elbow, wait 24 hours, and stop use if irritation occurs. Keep away from flame and eyes.
```

## Checks

- Length: 772 characters counting the final newline, inside the
  800-character limit. Pass.
- Notes: all nine public notes appear, each in its proper layer — top
  blackcurrant and pear; heart iris, jasmine, orange blossom; base
  praline, vanilla, patchouli, tonka bean. Pass.
- Arithmetic: top 0.5 + 0.7 = 1.2g; heart 0.9 + 0.5 + 0.4 = 1.8g; base
  1.0 + 0.7 + 0.3 + 0.5 = 2.5g. Fragrance oils total 5.5g, carrier
  perfumer's alcohol 24.5g, and 5.5 + 24.5 = 30.0g, matching the stated
  total. Pass.
- Concentration: 5.5g of oils in a 30.0g batch is 18.3%, a sensible
  eau-de-parfum strength. Every amount is in grams at 0.1g steps; no drops,
  no millilitres.
- Safety wording: the entry closes with a patch-test instruction (inner
  elbow, wait 24 hours, stop if irritation occurs) plus a caution to keep
  the blend away from flame and eyes. Pass.
- Honesty of framing: the text calls itself an original blend from public
  notes and says plainly that it is not the proprietary formula.

## How this recipe was chosen

Fourteen drafts were scored in CANDIDATES.md on notes fidelity, weighable
math, followable steps, and safety, each out of 10, with every draft's gram
lines summed against its stated batch size. The top eight then played a
28-pairing round robin, weighted by judge order: fidelity 40%, weighable
math 30%, steps 20%, safety 10%, ties broken in that same order.

| Place | ID | Draft | Record | Weighted |
|---:|---|---|---:|---:|
| 1 | V01 | Alcohol 30g, gourmand-balanced | 7-0 | 10.00 |
| 2 | V07 | Alcohol 30g, iris-praline core | 6-1 | 9.40 |
| 3 | V03 | Alcohol 50g, sweet-heavy | 5-2 | 9.00 |
| 4 | V11 | Alcohol 100g, large batch | 4-3 | 8.80 |
| 5 | V05 | FCO 30g, soft skin scent | 3-4 | 8.80 |
| 6 | V13 | Alcohol 30g, pear-jasmine lift | 2-5 | 8.80 |
| 7 | V08 | Alcohol 15g, trial batch | 1-6 | 8.70 |
| 8 | V02 | FCO roller 10g | 0-7 | 8.50 |

V01, the 30g alcohol gourmand-balanced draft, won all seven of its pairings
for a 7-0 record; V07, the iris-praline core draft, was runner-up at 6-1.
After the tournament the wording alone was polished — title line, 0.1g-scale
instruction, numbered steps, label-and-date cue, flame-and-eyes caution —
while every note and gram amount stayed exactly as the winning draft had
them.
