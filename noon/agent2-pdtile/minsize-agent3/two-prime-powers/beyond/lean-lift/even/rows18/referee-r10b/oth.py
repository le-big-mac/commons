"""Referee r10b: the case "at most 256 signings at powers of 5" with a LARGE N'(B): two structures on Z_35 built to
have 252 signings at the level of 7 (one full group (12,1^6), or (9,4,1^5), at 7, with the single elements and eight
or nine more in one class modulo 5), lifted to Z_105 with the residues modulo 3 dealt at random as (10,4,4); in a
third of the cases one residue modulo 5 or 7 is redrawn.  Every assertion of row.py is made on every multiset.
usage: oth.py SEED SECONDS"""
import sys, time, random
from row import analyse, FAIL

rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
TAB = {(x % 3, x % 5, x % 7): x for x in range(105)}
BASE = {"(12,1^6) at 7": [(0, 0)] * 8 + [(1, 0), (2, 0), (3, 0), (4, 0)] + [(0, k) for k in range(1, 7)],
        "(9,4,1^5) at 7": [(0, 0)] * 9 + [(1, 1), (2, 1), (3, 1), (4, 1)] + [(0, k) for k in range(2, 7)]}
stat = {}; cnt = 0
while time.time() - t0 < secs:
    name = rng.choice(sorted(BASE)); el = list(BASE[name])
    pert = rng.random() < 0.33
    if pert:
        i = rng.randrange(18); r5, r7 = el[i]
        el[i] = (rng.randrange(5), r7) if rng.random() < 0.5 else (r5, rng.randrange(7))
    cls = [0] * 10 + [1] * 4 + [2] * 4; rng.shuffle(cls)
    B = sorted(TAB[(c, r5, r7)] for c, (r5, r7) in zip(cls, el))
    r = analyse(B, 105); cnt += 1
    key = (name + (", one residue redrawn" if pert else ""), r["case"])
    s = stat.setdefault(key, dict(k=0, N=0, S=0, SN=0, out=0, best=None))
    s["k"] += 1; s["N"] = max(s["N"], r["N"]); s["S"] = max(s["S"], r["S"]); s["out"] = max(s["out"], r["out"])
    if r["S"] + r["N"] > s["SN"]: s["SN"] = r["S"] + r["N"]; s["best"] = B
print("the case of a large N' with at most 256 at powers of 5: seed %s, %.0f seconds, %d multisets on Z_105 with first split (10,4,4)" % (sys.argv[1], secs, cnt))
for key in sorted(stat):
    s = stat[key]
    print("  %s; case %s: %d multisets; largest met: N' %d, S' %d, S'+N' %d (at %s), Bad outside F_0 %d" % (key[0], key[1], s["k"], s["N"], s["S"], s["SN"], s["best"], s["out"]))
print("failures:", len(FAIL), FAIL[:5])
