# Test results — Kitchen Perfumery

Command: `python3 main.py /tmp/kitchen-perfumery-test` — exit 0, wrote `/tmp/kitchen-perfumery-test/entry.txt`.

## Winning recipe (exact file contents)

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

## Verification

- Character count: 772 characters including the final newline (limit 800). PASS.
- All 9 public notes present with correct roles: top blackcurrant, pear; heart iris, jasmine, orange blossom; base praline, vanilla, patchouli, tonka bean. PASS.
- Gram arithmetic: top 0.5 + 0.7 = 1.2g; heart 0.9 + 0.5 + 0.4 = 1.8g; base 1.0 + 0.7 + 0.3 + 0.5 = 2.5g; fragrance oils total 5.5g; carrier perfumer's alcohol 24.5g; 5.5 + 24.5 = 30.0g stated total. PASS.
- Concentration: 5.5 / 30.0 = 18.3% fragrance oils. All amounts in grams at 0.1g increments, no drops or ml.
- Safety: closing patch-test note (inner elbow, wait 24 hours, stop if irritation) plus flame/eyes caution. PASS.
- Original inspired-by blend from public notes; no claim to reproduce the proprietary formula.

## Tournament summary

14 variants drafted and scored in CANDIDATES.md (Notes fidelity / Weighable math / Followable steps / Safety, each /10, arithmetic verified per variant). Top 8 played a 28-pair round robin, weighted by judge order (fidelity 40%, weighable 30%, steps 20%, safety 10%; ties broken in judge order).

| Place | ID | Variant | Record | Weighted |
|---:|---|---|---:|---:|
| 1 | V01 | Alcohol 30g, gourmand-balanced | 7-0 | 10.00 |
| 2 | V07 | Alcohol 30g, iris-praline core | 6-1 | 9.40 |
| 3 | V03 | Alcohol 50g, sweet-heavy | 5-2 | 9.00 |
| 4 | V11 | Alcohol 100g, large batch | 4-3 | 8.80 |
| 5 | V05 | FCO 30g, soft skin scent | 3-4 | 8.80 |
| 6 | V13 | Alcohol 30g, pear-jasmine lift | 2-5 | 8.80 |
| 7 | V08 | Alcohol 15g, trial batch | 1-6 | 8.70 |
| 8 | V02 | FCO roller 10g | 0-7 | 8.50 |

Winner V01 (Alcohol 30g, gourmand-balanced) finished 7-0; runner-up V07 (Alcohol 30g, iris-praline core) 6-1. One language-only refinement after the tournament (title line, 0.1g-scale instruction, numbered steps, label/date cue, flame/eyes caution); gram amounts and notes unchanged.
