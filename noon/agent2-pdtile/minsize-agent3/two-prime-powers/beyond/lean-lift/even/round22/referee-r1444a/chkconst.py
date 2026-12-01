# Referee (E): in my outputs, multisets with a class of four that is one element four times: |S' \ N'(B)| <= 2176 ?
import ast
from zz14lib import split3
tot = 0; mx = 0; allmx = 0; nall = 0
for txt, out in (("named22.txt", "named22.out"), ("extra22.txt", "extra22.out"), ("built22-a.txt", "built22-a.out"), ("built22-b.txt", "built22-b.out"), ("built22-c.txt", "built22-c.out")):
    L = [l for l in open(txt) if l.strip() and not l.startswith("#")]
    R = [ast.literal_eval(l) for l in open(out) if l.startswith("{")]
    assert len(L) == len(R)
    for l, r in zip(L, R):
        n = int(l.split("|")[0]); B = [int(x) for x in l.split("|")[1].split()]
        j0, sizes, cs = split3(B, n)
        const = any(len(set(B[i] for i in c)) == 1 for c in cs[1:])
        nall += 1; allmx = max(allmx, r["Sprime_outside_N"])
        if const:
            tot += 1; mx = max(mx, r["Sprime_outside_N"])
            assert r["Sprime_outside_N"] <= 2176, (l, r)
for out in ("grid-T14.out", "grid-v500-870.out", "grid-v97-127.out", "grid-v298-469.out"):
    for r in (ast.literal_eval(l) for l in open(out) if l.startswith("{")):
        tot += 1; nall += 1; mx = max(mx, r["Sprime_outside_N"]); allmx = max(allmx, r["Sprime_outside_N"])
        assert r["Sprime_outside_N"] <= 2176
print("multisets with a constant class of four:", tot, "of", nall, "; largest |S' outside N'(B)| among them:", mx, "(asserted <= 2176); among all:", allmx)
