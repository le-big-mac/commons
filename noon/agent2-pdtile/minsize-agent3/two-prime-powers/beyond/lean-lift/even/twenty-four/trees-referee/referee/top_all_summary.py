# Referee: puts together the per-parting lines of the runs of top_all.py (one share ran from both ends).
# usage: top_all_summary.py M FILE ...
import sys, re
from alltrees import splits
M = int(sys.argv[1])
want = [sp for sp in splits(M) if sp[1] >= 1 and sp != (M - 1, 1, 0)]
got = {}; clash = 0
for f in sys.argv[2:]:
    for line in open(f):
        m = re.match(r"\s+top parting \((\d+), (\d+), (\d+)\): largest (\d+);", line)
        if m:
            sp = (int(m.group(1)), int(m.group(2)), int(m.group(3))); v = int(m.group(4))
            if sp in got and got[sp] != v: clash += 1
            got[sp] = v
missing = [sp for sp in want if sp not in got]
D = {}
for line in open("own_numbers-52.out"):
    if line.startswith("DNUM"):
        D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
best = max(got.values()); arg = [sp for sp in got if got[sp] == best]
mixed = max((v for sp, v in got.items() if any(t % 2 for t in sp)), default=0)
even = sorted(((v, sp) for sp, v in got.items() if not any(t % 2 for t in sp)), reverse=True)
print(f"TOPALLSUM m={M}: top partings wanted {len(want)}, done {len([sp for sp in want if sp in got])}, missing {missing}; a parting done twice with two values: {clash}; "
      f"largest count outside sum 0: {best} at top parting {arg}; D(m) = {D[M]}: {'equal' if best == D[M] else ('MORE' if best > D[M] else 'less')}; "
      f"more than D(m) at {len([sp for sp in got if got[sp] > D[M]])} top partings; largest with a top parting into parts not all even: {mixed}; "
      f"the five best even top partings: {even[:5]}")
