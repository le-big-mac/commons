"""agent3, 1 December 2026.  multimitm.py against counts that are known exactly."""
import json, time
from multimitm import Counter
F = json.load(open('final24.json'))
CASES = [(467775, [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867], 3206110, "twenty-four: the planner's, not pairs"),
         (93555, [b for b in F['24']['pairs'] for _ in (0, 1)], 3205822, "twenty-four: section 42"), (2835, [479, 479, 617, 617, 625, 625, 625, 625, 881, 881, 1232, 1232, 1395, 1395, 1395, 1395, 1826, 1826, 2063, 2063, 2243, 2243, 2804, 2804], 3204966, "twenty-four: section 36, two hours of four"),
         (F['26']['n'], [b for b in F['26']['pairs'] for _ in (0, 1)], F['26']['count'], "twenty-six: section 42"), (F['32']['n'], [b for b in F['32']['pairs'] for _ in (0, 1)], F['32']['count'], "thirty-two: section 42"),
         (F['40']['n'], [b for b in F['40']['pairs'] for _ in (0, 1)], F['40']['count'], "forty: section 42, ten elements at one residue")]
for N, B, want, name in CASES:
    t0 = time.time(); C = Counter(N); t1 = time.time(); c, first = C.count(B, by_divisor=True); t2 = time.time()
    for _ in range(5): C.count(B)
    print('%-46s Z_%d: %d (known %d: %s); setup %.1f s, one count %.3f s' % (name, N, c, want, 'EQUAL' if c == want else 'DIFFERENT', t1 - t0, (time.time() - t2) / 5), flush=True)
