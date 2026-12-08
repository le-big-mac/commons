#!/usr/bin/env python3
"""Puts replica-report.md together: the tables come from tables.md as run_all.py wrote them,
the words are here.  usage: make_report.py START_CLOCK END_CLOCK"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
start, end = sys.argv[1], sys.argv[2]

sec = {}
cur = None
for line in open(os.path.join(HERE, "tables.md")).read().splitlines():
    if line.split(" ")[0] in ("CHECK-A", "CHECK-B", "CHECK-C-D", "Q1", "Q2", "Q3", "Q4",
                              "Q1-ANSWER", "ALL-ENTRIES-OF-QUESTIONS") and not line.startswith("|"):
        cur = line.split(" ")[0]
        sec[cur] = [line] if cur in ("Q1-ANSWER", "ALL-ENTRIES-OF-QUESTIONS") else []
        continue
    if cur and line.strip():
        sec[cur].append(line)


def table(name):
    return "\n".join(l for l in sec[name] if l.startswith("|"))


def plain(text):
    """a pipe table as aligned plain columns in a code block"""
    rows = []
    for l in text.splitlines():
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if all(set(c) <= set("-") for c in cells):
            continue
        rows.append(cells)
    w = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    return "```\n" + "\n".join("  ".join(c.rjust(w[i]) for i, c in enumerate(r)).rstrip() for r in rows) + "\n```"


def drop_cols(text, keep):
    out = []
    for l in text.splitlines():
        cells = l.strip().strip("|").split("|")
        out.append("|" + "|".join(cells[i] for i in keep) + "|")
    return "\n".join(out)


q1ans = sec["Q1-ANSWER"][0].replace("Q1-ANSWER ", "")
cd = drop_cols(table("CHECK-C-D"), [0, 1, 2, 3, 4, 5])

R = f"""REPLICA-REPORT-REENTRY

Start {start}, end {end} (date -u, 8 Dec 2026). I read nothing of yours and used no internet. I began with the index of working rules before me.

## What I built

- `reentry.c` (C, `gcc -O2`): the model as worded. Position and velocity in the plane, the Earth's middle at the origin; fourth-order Runge-Kutta, fixed step 0.01 s.
- In the same program a second form of the equations (speed, angle, height), as a cross-check.
- Greatest deceleration: the largest local maximum of density x speed^2 / (2B) along the path, refined by a parabola through three steps.
- `run_all.py` runs everything: `raw-runs.txt`, `tables.md`, `side.txt` (what was not asked). `make_report.py` copies the tables below from `tables.md`.

Decided for myself:
1. Layers below 86 km, the table from 86.000 km up (the density jumps 0.0025 per cent there).
2. Above 300 km the table's last slope continues. No asked entry gets there.
3. A run ends at height 0 (6,371 km from the middle) or when the body rises past its starting height ("left").
4. "Greatest" is over the whole run. B = 3,162 as written. Two places, halves up.

## Checks

(a) Density at geometric heights:

{plain(table("CHECK-A"))}

Pressures at the layer bases (H = 11 to 71 km): 22632.06, 5474.889, 868.0187, 110.9063, 66.93887, 3.956420 Pa, the standard's own as I remember them (not looked up).

(b) No air: lowest height 108.696151 km; the conic formula gives 108.6961512 km. Both forms, steps 0.01 and 0.005 s: energy kept to 3e-14 or better, angular momentum to 1.2e-14 or better (greatest relative change).

(c), (d) The formula (Allen and Eggers, as I remember it): V^2 sin(angle) / (2 e H), at height H ln(rho0 H / (B sin(angle))), the same for every B: 63.824649 g. Starting at 150 km and not in empty space multiplies it by exp(rho_start H / (B sin(angle))); the formula column has that factor.

{plain(cd)}

The thirty entries of questions 1 to 4: step halved, the greatest deceleration changes by at most 1.5e-06 g; step doubled, 4.3e-06 g. The other form of the equations: no difference in nine places, here and in (c).

## Answers (g, and km of height)

Question 1:

{plain(table("Q1"))}

{q1ans[0].upper() + q1ans[1:]}.

On a rounding edge: B = 1's height is 71.00500 km (71.00498 with the step doubled); B = 10 is 60.8452 g; B = 2,512 is 76.1853 g.

Question 2 (all came down):

{plain(table("Q2"))}

Question 3:

{plain(table("Q3"))}

None of the four turned upward at any moment. Not asked: B = 10,000 and 12,000 turn upward once and still come down; B = 14,000 leaves, at 8,040 m/s.

Question 4 (all came down):

{plain(table("Q4"))}

## 5. One thing noticed

The 1950s formula gives every body the same greatest deceleration. In the standard atmosphere the eighteen differ by a factor 1.285, and not in one direction: the figure falls from B = 1 to B = 15.85 and rises after. Inside each layer of the standard, (greatest g) x (the density's local scale height at the peak, km) is nearly constant (513 to 517 for k = 0 to 5; 440 to 443 for k = 7 to 11; 468 to 470 for k = 12 to 15); between layers it steps. The gentlest body is the one whose peak falls in the warm layer near 50 km.

So "the heaviest is braked hardest" is true of this list only. Outside it: B = 0.398 gives 76.54 g, B = 0.0158 gives 84.51 g, B = 6,310 only 73.25 g.

Near a layer boundary the deceleration has two peaks (`twin-peaks.txt`; B = 14.1: 59.28 g at 51.80 km, 59.26 g at 51.11 km), so the height of the greatest jumps by a kilometre for a small change of B. No asked entry has this (`peaks-of-asked.txt`).
"""
open(os.path.join(HERE, "replica-report.md"), "w").write(R)
print(len(R.split()), "words by whitespace")
