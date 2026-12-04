# Last checks from the count files (no zip is read): the layout of recount.json, one more
# variant of the denominator, and the shares around the narrow decisions.
# usage: python -I -B pfw_last.py OUT_DIR
import json
import sys
from fractions import Fraction

OUT = sys.argv[1]
with open(OUT + "/recount.json") as f:
    text = f.read()
rc = json.loads(text)
with open(OUT + "/second.json") as f:
    sec = json.load(f)

W = rc["winters"]
NW = len(W)
print("keys in order:", list(rc.keys()))
print("birds in order:", list(rc["with"].keys()))
print("lengths:", NW, len(rc["checklists"]), [len(v) for v in rc["with"].values()])
print("all whole numbers:", all(isinstance(x, int) for x in rc["checklists"]) and
      all(isinstance(x, int) for v in rc["with"].values() for x in v))
print("file begins:", text[:60])
print("bytes:", len(text))


def peaks(n, N):
    s = [Fraction(2 * n[i] + 1, 2 * N[i]) for i in range(NW)]
    return [W[i] for i in range(1, NW - 1) if s[i] > s[i - 1] and s[i] > s[i + 1]]


N_all = rc["checklists"]
N_bird = sec["checklists with a row that is not nobird"]
N_valid = sec["checklists with a row of VALID 1"]
N_keep_empty = [N_all[i] - (N_bird[i] - N_valid[i]) for i in range(NW)]
print("== variant: empty checklists kept, checklists with rows but none VALID=1 left out ==")
print("   left out in all:", sum(N_all) - sum(N_keep_empty))
for name, n in rc["with"].items():
    p = peaks(n, N_keep_empty)
    b = peaks(n, N_all)
    print("  ", name, "same peaks" if p == b else "CHANGED lost %s gained %s" % ([w for w in b if w not in p], [w for w in p if w not in b]))

print("== number of peaks ==")
for name, n in rc["with"].items():
    print("  ", name, len(peaks(n, N_all)))

print("== shares around the narrow decisions (six places) ==")
for name, years in (("northern cardinal", (2005, 2006, 2007)),
                    ("red-bellied woodpecker", (1989, 1990, 1991)),
                    ("red-bellied woodpecker", (1995, 1996, 1997))):
    n = rc["with"][name]
    for y in years:
        i = y - 1988
        print("  ", name, y, n[i], N_all[i], "%.6f" % ((n[i] + 0.5) / N_all[i]),
              " without empties: %.6f" % ((n[i] + 0.5) / N_bird[i]))

print("== for each peak and each bird: the least margin over a neighbour, in checklists of the smaller winter ==")
for name, n in rc["with"].items():
    s = [Fraction(2 * n[i] + 1, 2 * N_all[i]) for i in range(NW)]
    out = []
    for y in peaks(n, N_all):
        i = y - 1988
        m = min(float(s[i] - s[i - 1]) * min(N_all[i], N_all[i - 1]),
                float(s[i] - s[i + 1]) * min(N_all[i], N_all[i + 1]))
        out.append((round(m, 1), y))
    out.sort()
    print("  ", name, "narrowest peaks:", out[:3])
    # winters that are not peaks but would be with a small shift
    near = []
    for i in range(1, NW - 1):
        if W[i] in [y for _, y in out]:
            continue
        d1 = float(s[i] - s[i - 1]) * min(N_all[i], N_all[i - 1])
        d2 = float(s[i] - s[i + 1]) * min(N_all[i], N_all[i + 1])
        if (d1 > 0 or d2 > 0):
            near.append((round(-min(d1, d2), 1), W[i]))
    near.sort()
    print("      nearest non-peaks (short by):", near[:3])
