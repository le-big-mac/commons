# Peaks of the seven birds from recount.json, and what each open choice would change,
# from the side table (counts only) that pfw_recount.py wrote.
# usage: python -I -B pfw_peaks.py OUT_DIR
import json
import sys
from collections import Counter
from fractions import Fraction

OUT = sys.argv[1]
with open(OUT + "/recount.json") as f:
    rc = json.load(f)
with open(OUT + "/side.json") as f:
    side = json.load(f)

WINTERS = rc["winters"]
NW = len(WINTERS)
BIRDS = [
    ("northern cardinal", ("norcar", "norcar1"), "norcar"),
    ("red-bellied woodpecker", ("rebwoo",), "rebwoo"),
    ("white-breasted nuthatch", ("whbnut", "whbnut2"), "whbnut"),
    ("purple finch", ("purfin", "purfin1", "purfin2"), "purfin"),
    ("blue jay", ("blujay",), "blujay"),
    ("pine grosbeak", ("pingro",), "pingro"),
    ("pine siskin", ("pinsis",), "pinsis"),
]
assert list(rc["with"].keys()) == [b[0] for b in BIRDS]
assert WINTERS == list(range(1988, 2024))
assert len(rc["checklists"]) == NW and all(len(v) == NW for v in rc["with"].values())


def peaks(n, N, half=Fraction(1, 2), plus=0):
    """Winters 1989..2022 whose share is higher than both neighbours' (exact fractions)."""
    s = [Fraction(n[i]) + half for i in range(NW)]
    s = [s[i] / (N[i] + plus) for i in range(NW)]
    return [WINTERS[i] for i in range(1, NW - 1) if s[i] > s[i - 1] and s[i] > s[i + 1]], s


print("winters:", WINTERS[0], "to", WINTERS[-1], "count", NW)
print("checklists by winter:", rc["checklists"])
print("sum of checklists:", sum(rc["checklists"]), " least in a winter:", min(rc["checklists"]))
for name, codes, base in BIRDS:
    print("with", name, ":", rc["with"][name])

print()
print("== PEAKS, the count as the brief words it ==")
main_peaks = {}
main_share = {}
for name, codes, base in BIRDS:
    p, s = peaks(rc["with"][name], rc["checklists"])
    main_peaks[name] = p
    main_share[name] = s
    print(name + ":", ", ".join(str(w) for w in p), " (" + str(len(p)) + " peaks)")

# equal shares of neighbours, and the narrowest decisions
print()
print("== narrowest decisions (difference of neighbouring shares, as checklists of the smaller winter) ==")
for name, codes, base in BIRDS:
    s = main_share[name]
    N = rc["checklists"]
    ties = 0
    narrow = []
    for i in range(NW - 1):
        d = s[i + 1] - s[i]
        if d == 0:
            ties += 1
        narrow.append((float(abs(d)) * min(N[i], N[i + 1]), WINTERS[i], WINTERS[i + 1]))
    narrow.sort()
    print(name, ": equal neighbours:", ties, "; three narrowest:",
          [(round(a, 1), w1, w2) for a, w1, w2 in narrow[:3]])

# ---- the side table ----
combos = [tuple(c) for c in side["combos"]]
records = [(r[0], r[1], r[2], r[3], r[4], int(r[5]), r[6]) for r in side["records"]]
print()
print("== combinations (species code, alt code, VALID, HOW_MANY class) that name one of the birds,")
print("   with the number of checklists of box and winter that have such a row ==")
for bit, cb in enumerate(combos):
    n = sum(r[6] for r in records if (r[5] >> bit) & 1)
    print("  ", bit, cb, n)


def recount(sel_combo, sel_record=lambda r: True):
    """n[bird][winter], N[winter] under a rule for combos and a rule for records."""
    N = [0] * NW
    n = {name: [0] * NW for name, codes, base in BIRDS}
    masks = {}
    for name, codes, base in BIRDS:
        m = 0
        for bit, cb in enumerate(combos):
            if sel_combo(name, codes, base, cb):
                m |= 1 << bit
        masks[name] = m
    for r in records:
        if not sel_record(r):
            continue
        N[r[0]] += r[6]
        for name in n:
            if r[5] & masks[name]:
                n[name][r[0]] += r[6]
    return n, N


def main_rule(name, codes, base, cb):
    return cb[0] in codes and cb[2] == "1"


# the side table must give the main count again
n0, N0 = recount(main_rule)
assert N0 == rc["checklists"], "side table disagrees on checklists"
for name, codes, base in BIRDS:
    assert n0[name] == rc["with"][name], "side table disagrees on " + name
print("side table reproduces recount.json: yes")


def report(label, n, N, half=Fraction(1, 2), plus=0):
    print()
    print("== variant:", label, "==")
    changed = False
    for name, codes, base in BIRDS:
        p, s = peaks(n[name], N, half, plus)
        dn = sum(n[name]) - sum(rc["with"][name])
        dN = sum(N) - sum(rc["checklists"])
        if p != main_peaks[name]:
            changed = True
            gone = [w for w in main_peaks[name] if w not in p]
            new = [w for w in p if w not in main_peaks[name]]
            print("  ", name, ": PEAKS CHANGE; lost", gone, "gained", new, "; with-bird differs by", dn, ", checklists by", dN)
        else:
            print("  ", name, ": same peaks; with-bird differs by", dn, ", checklists by", dN)
    print("   any peak changed:", "YES" if changed else "no")


report("rows of any VALID value count (0 and NA too)",
       *recount(lambda name, codes, base, cb: cb[0] in codes))
report("every species code that contains the bird's six letters, VALID 1",
       *recount(lambda name, codes, base, cb: base in cb[0].lower() and cb[2] == "1"))
report("species code or alt code contains the bird's six letters, VALID 1",
       *recount(lambda name, codes, base, cb: (base in cb[0].lower() or base in cb[1].lower()) and cb[2] == "1"))
report("only the plain six-letter code (no numbered form), VALID 1",
       *recount(lambda name, codes, base, cb: cb[0] == base and cb[2] == "1"))
report("the bird's codes, VALID 1, and HOW_MANY a number above zero",
       *recount(lambda name, codes, base, cb: cb[0] in codes and cb[2] == "1" and cb[3] == "pos"))
report("checklists counted only when they have a row with VALID 1 (so no empty checklists)",
       *recount(main_rule, lambda r: r[2] == 1))
report("ends of the box excluded",
       *recount(main_rule, lambda r: r[1] == 0))
report("share without the half: with / checklists", n0, N0, Fraction(0))
report("share (with + 1/2) / (checklists + 1)", n0, N0, Fraction(1, 2), 1)

print()
print("== side counters ==")
for k in ["per file", "distinct checklists, all", "checklists in the box, any month",
          "checklists whose rows disagree (all / box and winter)",
          "rows that disagree with first row, by (first row in box and winter, this row in box and winter)",
          "checklists seen again in a later file (all / box and winter)",
          "VALID values over all rows", "other counters"]:
    print("  ", k, ":", side[k])
print("   rows in all:", sum(p["rows"] for p in side["per file"]))
print("   checklists of box and winter on an end of the box:", sum(r[6] for r in records if r[1] == 1))
print("   checklists of box and winter without a VALID=1 row:", sum(r[6] for r in records if r[2] == 0))

tally = side["tally of rows of box and winter by (species code, alt code, VALID)"]
print()
print("== tally of rows of box and winter: distinct (species, alt, VALID):", len(tally), "==")
by_valid = Counter()
for sp, alt, v, n in tally:
    by_valid[v] += n
print("   rows by VALID:", dict(by_valid))
print("   rows with VALID 'NA' by species code:", [(sp, alt, n) for sp, alt, v, n in tally if v == "NA"])
print("   rows whose alt code is not NA, the forty most frequent:")
k = 0
for sp, alt, v, n in tally:
    if alt != "NA":
        print("     ", sp, alt, v, n)
        k += 1
        if k >= 40:
            break
print("   species codes that begin with x or y and digits (hybrids, either-or entries), all:")
xy = Counter()
for sp, alt, v, n in tally:
    if len(sp) == 6 and sp[0] in "xy" and sp[1:].isdigit():
        xy[(sp, alt)] += n
print("     ", sorted(xy.items(), key=lambda kv: -kv[1]))
print("   species codes that share the first four letters with a bird's code:")
for sp, alt, v, n in tally:
    for name, codes, base in BIRDS:
        if sp.lower()[:4] == base[:4] or alt.lower()[:4] == base[:4]:
            print("     ", sp, alt, v, n)
            break
