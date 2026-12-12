#!/usr/bin/env python3
"""figures.py -- the figures of the addition, recomputed by my own program from the
owner's tables and counts (box6-R.tsv / .hist, box7-7.tsv / .hist).  Nothing of the
owner's programs is run or imported.  Exact fractions where a comparison is made."""
import sys
from fractions import Fraction as Fr

O = "/home/agent2/chomp4/rows/"


def table(path):
    T = {}
    with open(path) as f:
        head = f.readline().rstrip("\n").split("\t")
        assert head == ["a", "lost", "bites", "max_last", "med_last", "with_last0"]
        for line in f:
            p = line.rstrip("\n").split("\t")
            bites = [tuple(int(z) for z in b.split(":")) for b in p[2].split()]
            T[int(p[0])] = dict(lost=int(p[1]), bites=bites, t2=[t for i, t in bites if i == 2],
                                mx=int(p[3]), med=int(p[4]), z=int(p[5]))
    return T


def hist(path, R):
    H = {}
    with open(path) as f:
        for line in f:
            p = line.split()
            if len(p) == 4 and p[0].isdigit() and int(p[0]) == R:
                H.setdefault(int(p[1]), {})[int(p[2])] = int(p[3])
    return H


SPEC = {3: ("box6-3", 100, 250), 4: ("box6-4", 100, 250), 5: ("box6-5", 100, 250),
        6: ("box6-6", 100, 250), 7: ("box7-7", 70, 140)}
TAB = {R: table(O + s[0] + ".tsv") for R, s in SPEC.items()}
HIS = {R: hist(O + s[0] + ".hist", R) for R, s in SPEC.items()}

print("== totals and consistency")
for R in SPEC:
    T, H = TAB[R], HIS[R]
    ok = all(sum(H[a].values()) == T[a]["lost"] and max(H[a]) == T[a]["mx"] and H[a].get(0, 0) == T[a]["z"] for a in T)
    # my own lower median from the counts
    okm = True
    for a in T:
        n = T[a]["lost"]; want = (n + 1) // 2; run = 0
        for v in sorted(H[a]):
            run += H[a][v]
            if run >= want:
                break
        okm = okm and v == T[a]["med"]
    print("R=%d: widths 1..%d, lost positions in all %s; counts agree with the table (lost, longest, empty): %s; middles from the counts agree: %s"
          % (R, max(T), format(sum(T[a]["lost"] for a in T), ","), ok, okm))

print()
print("== the table of section 4.7 (one line a number of rows)")
print("rows | widths | of 100 row-2 | cut mean t/a | x rows | mean middle row-2 | others | ratio | of 100 above cut | groups | n2 n_oth")
for R, (name, LO, HI) in SPEC.items():
    T, H = TAB[R], HIS[R]
    ws = range(LO, HI + 1)
    two = [a for a in ws if T[a]["t2"]]
    oth = [a for a in ws if not T[a]["t2"]]
    assert all(len(T[a]["t2"]) == 1 for a in two)
    cut = sum(Fr(T[a]["t2"][0], a) for a in two) / len(two)
    m2 = sum(Fr(T[a]["med"], a) for a in two) / len(two)
    mo = sum(Fr(T[a]["med"], a) for a in oth) / len(oth)
    above = []
    for a in oth:
        lim = (cut * a).numerator // (cut * a).denominator   # the product rounded down
        above.append(Fr(sum(q for v, q in H[a].items() if v > lim), T[a]["lost"]))
    ab = sum(above) / len(above)
    apart = max(Fr(T[a]["med"], a) for a in two) < min(Fr(T[a]["med"], a) for a in oth)
    print("%d | %d to %d | %.1f | %.4f | %.3f | %.4f | %.4f | %.4f | %.1f (from %.1f to %.1f) | %s | %d %d"
          % (R, LO, HI, 100 * len(two) / len(ws), cut, cut * R, m2, mo, m2 / mo, 100 * ab, 100 * min(above), 100 * max(above),
             "apart" if apart else "overlap", len(two), len(oth)))

print()
print("== the two groups of middles, width by width")
for R, (name, LO, HI) in SPEC.items():
    T = TAB[R]
    ws = range(LO, HI + 1)
    two = [a for a in ws if T[a]["t2"]]
    oth = [a for a in ws if not T[a]["t2"]]
    mid = lambda a: Fr(T[a]["med"], a)
    lo_o = min(mid(a) for a in oth); hi_o = max(mid(a) for a in oth)
    at_lo = [a for a in oth if mid(a) == lo_o]
    print("R=%d widths %d-%d: row-2 widths %d, middles %.4f to %.4f; others %d, middles %.4f to %.4f (lowest at width %s: %d/%d)"
          % (R, LO, HI, len(two), min(mid(a) for a in two), max(mid(a) for a in two), len(oth), lo_o, hi_o, at_lo, T[at_lo[0]]["med"], at_lo[0]))
    notbelow = [a for a in two if mid(a) >= lo_o]
    print("   row-2 widths NOT below every other width: %d: %s" % (len(notbelow), ["%d (%d/%d = %.4f, t=%d, t/a=%.4f)" % (a, T[a]["med"], a, mid(a), T[a]["t2"][0], T[a]["t2"][0] / a) for a in notbelow]))
    print("   row-2 widths below every other width: %d of %d" % (len(two) - len(notbelow), len(two)))
    ta = sorted((Fr(T[a]["t2"][0], a), a) for a in two)
    print("   t/a at the row-2 widths, sorted: lowest %.4f (width %d), middle %.4f, the five highest: %s"
          % (ta[0][0], ta[0][1], ta[len(ta) // 2][0], ["%.4f (width %d, t %d, middle %.4f)" % (x, a, T[a]["t2"][0], mid(a)) for x, a in ta[-5:]]))
    med_ta = ta[len(ta) // 2][0]
    on = [a for a in two if Fr(T[a]["t2"][0], a) <= Fr(12, 10) * med_ta]
    off = [a for a in two if a not in on]
    print("   on the line (t/a at most 1.2 x its middle value): %d widths, t/a %.4f to %.4f (mean %.4f, x rows %.3f), middles %.4f to %.4f (mean %.4f); off: %s"
          % (len(on), min(T[a]["t2"][0] / a for a in on), max(T[a]["t2"][0] / a for a in on),
             sum(T[a]["t2"][0] / a for a in on) / len(on), R * sum(T[a]["t2"][0] / a for a in on) / len(on),
             min(mid(a) for a in on), max(mid(a) for a in on), sum(mid(a) for a in on) / len(on), off))
    # all middles sorted: the gaps
    allm = sorted((mid(a), a, 2 if a in two else 0) for a in ws)
    gaps = sorted(((allm[i + 1][0] - allm[i][0], allm[i], allm[i + 1]) for i in range(len(allm) - 1)), reverse=True)[:4]
    print("   the largest gaps in the sorted middles of all %d widths: %s" % (len(allm), ["%.4f between %.4f (w %d%s) and %.4f (w %d%s)" % (g, x[0], x[1], "*" if x[2] else "", y[0], y[1], "*" if y[2] else "") for g, x, y in gaps]))
    # bites of other widths by row
    by = {}
    for a in oth:
        for i, t in T[a]["bites"]:
            by.setdefault(i, []).append(mid(a))
    print("   others by the row of the bite: " + "; ".join("row %d: %d widths, mean middle %.4f" % (i, len(by[i]), sum(by[i]) / len(by[i])) for i in sorted(by)))
    # cap check over the whole table, t twice, run of t from 1
    allt = [a for a in T if T[a]["t2"]]
    capok = sum(1 for a in allt if T[a]["mx"] == T[a]["t2"][0])
    ts = sorted(T[a]["t2"][0] for a in allt if T[a]["t2"][0] >= 1)
    full = 0
    while full + 1 in set(ts):
        full += 1
    multi = [(a, T[a]["bites"]) for a in T if a >= R and len(T[a]["bites"]) != 1]
    print("   whole table (1..%d): row-2 widths %d, longest last row = t at %d; lengths t >= 1: %d, repeated: %d, every length 1..%d there, longest %d; bars from %d columns with other than one bite: %s"
          % (max(T), len(allt), capok, len(ts), len(ts) - len(set(ts)), full, ts[-1], R, multi))

print()
print("== what the sheet says it had seen")
T6, T7 = TAB[6], TAB[7]
for T, lo, hi, R in ((T6, 126, 250, 6), (T7, 71, 140, 7)):
    two = [a for a in range(lo, hi + 1) if T[a]["t2"]]
    print("R=%d widths %d-%d: of 100 with a row-2 bite %.1f (%d of %d); mean t/a %.4f" % (R, lo, hi, 100 * len(two) / (hi - lo + 1), len(two), hi - lo + 1, sum(T[a]["t2"][0] / a for a in two) / len(two)))
for T, lo, hi, R in ((T6, 30, 60, 6), (T7, 25, 45, 7)):
    two = [a for a in range(lo, hi + 1) if T[a]["t2"]]; oth = [a for a in range(lo, hi + 1) if not T[a]["t2"]]
    m = lambda a: T[a]["med"] / a
    print("R=%d small box, widths %d-%d: middles %.4f to %.4f at the %d row-2 widths against %.4f to %.4f at the other %d; ratio of the means %.2f"
          % (R, lo, hi, min(map(m, two)), max(map(m, two)), len(two), min(map(m, oth)), max(map(m, oth)), len(oth), (sum(map(m, two)) / len(two)) / (sum(map(m, oth)) / len(oth))))

print()
print("== the three six-row widths and the seven-row one")
for R, a in ((6, 133), (6, 147), (6, 215), (7, 133), (6, 93), (6, 47), (6, 33)):
    T = TAB[R]
    print("R=%d width %d: bites %s, t/a %s, longest %d, middle %d/%d = %.4f, lost %d" % (R, a, T[a]["bites"], ["%.4f" % (t / a) for t in T[a]["t2"]], T[a]["mx"], T[a]["med"], a, T[a]["med"] / a, T[a]["lost"]))

print()
print("== the tally")
odds = {"P": 0.95, "6a": 0.70, "6b": 0.97, "6c": 0.75, "6d": 0.60, "6e": 0.97, "7a": 0.50, "7b": 0.97, "7c": 0.70, "7d": 0.50, "7e": 0.97}
held = {k: True for k in odds}; held["6a"] = False
n = len(odds); mo = sum(odds.values()) / n
print("lines %d; Brier of the odds %.4f; of one half %.4f; mean of the odds %.4f, its Brier %.4f"
      % (n, sum((odds[k] - held[k]) ** 2 for k in odds) / n, 0.25, mo, sum((mo - held[k]) ** 2 for k in odds) / n))
