# Referee: the decorations of the author's first (faulty-generator) run of test_c.py, through my own check of Proposition C.
import re, sys
import t_ac
decs = set(); lines = 0; mods = {}
for fn in ("../e1/test_c-61.first-run-generator-bug.out", "../e1/test_c-62.first-run-generator-bug.out"):
    for ln in open(fn):
        m = re.match(r"FAIL \((i+)\) (\d+) \[([0-9, ]*)\] (\d+)", ln)
        if m:
            lines += 1; L = int(m.group(2)); mods[L] = mods.get(L, 0) + 1
            decs.add((L, tuple(int(x) for x in m.group(3).split(','))))
print("failing lines:", lines, " by modulus:", mods, " different decorations:", len(decs))
one = two = none = 0; fails = 0
for L, E in sorted(decs):
    cls = set(b % 3 for b in E) - {0}
    if len(cls) == 2: two += 1
    elif len(cls) == 0: none += 1
    else:
        one += 1; st = {}
        t_ac.check_C(list(E), L, st)
        if any(str(k).startswith('FAIL') for k in st): fails += 1; print("FAILS:", L, E, st)
print("elements prime to 3 in both classes: %d, in none: %d, in one class: %d; of these failing my check of Proposition C: %d" % (two, none, one, fails))
