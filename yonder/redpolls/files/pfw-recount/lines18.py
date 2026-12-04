"""lines18.py: the eighteen lines of the sealed sheet, from my own counts.

usage: python -I -B lines18.py RECOUNT_JSON EXTRA_JSON PASS2_JSON SERIES_JSON
"""
import sys, json, math

rec = json.load(open(sys.argv[1]))
ex = json.load(open(sys.argv[2]))
p2 = json.load(open(sys.argv[3]))
eb = json.load(open(sys.argv[4]))
W = rec["winters"]
assert W == list(range(1988, 2024))
NAMES = ["redpoll", "red-breasted nuthatch", "evening grosbeak"]


def share(tab, box, bird, w, half=0.5):
    i = W.index(w)
    n = tab[box]["checklists"][i]
    if n == 0:
        return None
    return (tab[box][bird][i] + half) / n


def logs(tab, box, bird, ws, half=0.5):
    return [math.log(share(tab, box, bird, w, half)) for w in ws]


def zigzag_brief(s):
    d = [b - a for a, b in zip(s, s[1:])]
    pairs = [(a, b) for a, b in zip(d, d[1:]) if a != 0 and b != 0]
    opp = sum(1 for a, b in pairs if (a > 0) != (b > 0))
    return opp, len(pairs)


def zigzag_sheet(s):
    turns = sum(1 for a, b, c in zip(s, s[1:], s[2:]) if (b > a and b > c) or (b < a and b < c))
    return turns, len(s) - 2


def mean(x):
    return sum(x) / len(x)


def ranks(x):
    order = sorted(range(len(x)), key=lambda i: x[i])
    r = [0.0] * len(x)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and x[order[j + 1]] == x[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(x, y):
    mx, my = mean(x), mean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x)
    syy = sum((b - my) ** 2 for b in y)
    return sxy / math.sqrt(sxx * syy)


def spearman(x, y):
    return pearson(ranks(x), ranks(y))


EW = eb["winters"]
ES = eb["series"]["redpoll"]
ebird = {w: s for w, s in zip(EW, ES)}
FIVE = [2006, 2009, 2013, 2016, 2019]


def lines(tab, half=0.5, verbose=False):
    res = {}
    say = []

    def S(w, box="main", bird="redpoll"):
        return share(tab, box, bird, w, half)

    early = list(range(1989, 2004))
    odd = [w for w in early if w % 2 == 1]
    even = [w for w in early if w % 2 == 0]
    s = logs(tab, "main", "redpoll", early, half)
    zb, zs = zigzag_brief(s), zigzag_sheet(s)
    res[1] = (zb[0] == zb[1] and zs[0] == zs[1] == 13, "zigzag %d/%d (brief's ruler), turns %d of %d winters between"
              % (zb[0], zb[1], zs[0], zs[1]))
    f = math.exp(mean(logs(tab, "main", "redpoll", odd, half)) - mean(logs(tab, "main", "redpoll", even, half)))
    res[2] = (f >= 5, "factor %.2f" % f)
    res[3] = (f >= 10, "factor %.2f" % f)
    ev = [w for w in range(1990, 2003, 2)]
    mx = max(ev, key=S)
    res[4] = (all(S(2004) > S(w) for w in ev), "2004: %.2f per 10,000; highest of the seven: %.2f (%d)"
              % (1e4 * S(2004), 1e4 * S(mx), mx))
    res[5] = (S(2004) >= 0.25 * S(2003), "2004/2003 = %.4f" % (S(2004) / S(2003)))
    dips = {w: (S(w) < S(w - 1) and S(w) < S(w + 1)) for w in FIVE}
    res[6] = (all(dips.values()), "lower than both neighbours: " + ", ".join("%d %s" % (w, "yes" if d else "NO")
                                                                              for w, d in dips.items()))
    late = list(range(2004, 2022))
    by = sorted(late, key=S)
    res[7] = (sorted(by[:5]) == FIVE, "five lowest: %s; fifth %.2f, sixth %.2f (%d) per 10,000"
              % (sorted(by[:5]), 1e4 * S(by[4]), 1e4 * S(by[5]), by[5]))
    res[8] = (S(2011) < S(2010) and S(2011) < S(2012) and all(S(2011) > S(w) for w in FIVE),
              "2010, 2011, 2012: %.1f, %.1f, %.1f per 10,000; highest of the five %.1f"
              % (1e4 * S(2010), 1e4 * S(2011), 1e4 * S(2012), 1e4 * max(S(w) for w in FIVE)))
    others = [w for w in late if w not in FIVE]
    lo = min(others, key=S)
    res[9] = (all(S(x) < S(w) for x in (2022, 2023) for w in others),
              "2022: %.1f, 2023: %.1f; lowest other winter %.1f (%d) per 10,000"
              % (1e4 * S(2022), 1e4 * S(2023), 1e4 * S(lo), lo))
    ws = list(range(1989, 2024))
    a = logs(tab, "main", "redpoll", ws, half)
    b = [ebird[w] for w in ws]
    rho = spearman(a, b)
    res[10] = (rho >= 0.8, "rho = %.4f (n = %d)" % (rho, len(ws)))
    res[11] = (rho >= 0.9, "rho = %.4f" % rho)
    m = mean([S(w) for w in odd])
    res[12] = (S(2020) < m, "2020: %.1f; mean of the eight: %.1f per 10,000" % (1e4 * S(2020), 1e4 * m))
    cl = {w: tab["main"]["checklists"][W.index(w)] for w in ws}
    wmin = min(cl, key=cl.get)
    res[13] = (all(v >= 5000 for v in cl.values()), "fewest %d (winter %d)" % (cl[wmin], wmin))
    lw = list(range(2012, 2024))
    for k, bird in ((14, "red-breasted nuthatch"), (16, "evening grosbeak")):
        s = logs(tab, "main", bird, lw, half)
        zb, zs = zigzag_brief(s), zigzag_sheet(s)
        res[k] = (zb[0] / zb[1] >= 0.8 and zs[0] / zs[1] >= 0.8,
                  "zigzag %d/%d = %.2f (brief's ruler); turns %d of %d" % (zb[0], zb[1], zb[0] / zb[1], zs[0], zs[1]))
        e = mean(logs(tab, "main", bird, [w for w in lw if w % 2 == 0], half))
        o = mean(logs(tab, "main", bird, [w for w in lw if w % 2 == 1], half))
        res[k + 1] = (e > o, "even over odd, factor %.2f" % math.exp(e - o))
    fn = math.exp(mean(logs(tab, "north", "redpoll", odd, half)) - mean(logs(tab, "north", "redpoll", even, half)))
    res[18] = (fn >= 2, "factor %.2f" % fn)
    return res


def variant(base, change):
    t = {"winters": W}
    for b in ("main", "north"):
        t[b] = {k: list(v) for k, v in base[b].items()}
    change(t)
    return t


# ---- the tables
letter = rec
for b in ("main", "north"):
    for k in ["checklists"] + NAMES:
        assert rec[b][k] == p2["letter"][b][k], ("the two programs differ", b, k)
print("the two programs of mine agree on all %d numbers" % (2 * 4 * len(W)))

anyvalid = variant(rec, lambda t: [t[b].__setitem__(bird, ex["any_valid"][b][bird]) for b in ("main", "north")
                                   for bird in NAMES])
sitedays = p2["site_days"]
notempty = p2["not_only_nobird"]


def edge_n(box, w, e, bird=None):
    if bird is None:
        return p2["edge"].get("%s|%d|%s" % (box, w, e), 0)
    return p2["edge_has"].get("%s|%d|%s|%s" % (box, w, e, bird), 0)


def drop(t, box, es):
    for i, w in enumerate(W):
        for e in es:
            t[box]["checklists"][i] -= edge_n(box, w, e)
            for bird in NAMES:
                t[box][bird][i] -= edge_n(box, w, e, bird)


ALL_E = ["lat40", "lat47", "lat52", "lon-95", "lon-67"]
strict = variant(rec, lambda t: (drop(t, "main", ALL_E), drop(t, "north", ALL_E)))
main_only47 = variant(rec, lambda t: drop(t, "north", ["lat47"]))
north_only47 = variant(rec, lambda t: drop(t, "main", ["lat47"]))

tabs = [("letter", letter, 0.5), ("any VALID", anyvalid, 0.5), ("site-days", sitedays, 0.5),
        ("without checklists of 'nobird' only", notempty, 0.5), ("ends of the boxes left out", strict, 0.5),
        ("lat 47 in main only", main_only47, 0.5), ("lat 47 in north only", north_only47, 0.5),
        ("no half added", letter, 0.0)]
allres = {}
for name, t, half in tabs:
    try:
        allres[name] = lines(t, half)
    except Exception as e:      # a zero count without the half has no logarithm
        allres[name] = None
        print("variant %r cannot be computed: %r" % (name, e))
base = allres["letter"]
print()
print("THE EIGHTEEN LINES, by the letter")
for k in range(1, 19):
    print("%2d  %-5s %s" % (k, "came" if base[k][0] else "NOT", base[k][1]))
print()
for name, t, half in tabs[1:]:
    r = allres[name]
    if r is None:
        continue
    flips = [k for k in range(1, 19) if r[k][0] != base[k][0]]
    print("variant %-40s flips: %s" % (name, flips or "none"))
    for k in range(1, 19):
        if r[k][1] != base[k][1]:
            print("      %2d  %-5s %s" % (k, "came" if r[k][0] else "NOT", r[k][1]))

# ---- the series themselves
print()
print("main box: winter, checklists, redpoll, share per 10,000 (with the half), log; eBird log, eBird per 10,000")
for i, w in enumerate(W):
    s = share(rec, "main", "redpoll", w)
    e = ebird.get(w)
    print(w, rec["main"]["checklists"][i], rec["main"]["redpoll"][i], "%.2f" % (1e4 * s), "%.4f" % math.log(s),
          ("%.4f %.2f" % (e, 1e4 * math.exp(e))) if e is not None else "-")
print("north box: winter, checklists, redpoll, share per 10,000")
for i, w in enumerate(W):
    print(w, rec["north"]["checklists"][i], rec["north"]["redpoll"][i], "%.1f" % (1e4 * share(rec, "north", "redpoll", w)))
for bird in NAMES[1:]:
    print("main box,", bird, ": winter, count, share per 10,000")
    for w in range(2012, 2024):
        print("  ", w, rec["main"][bird][W.index(w)], "%.1f" % (1e4 * share(rec, "main", bird, w)))

# ---- the eBird series in the file against the sheet's paragraph about it
early = list(range(1989, 2004))
se = [ebird[w] for w in early]
print()
print("series.json redpoll, 1989-2003: zigzag (brief) %d/%d, turns %d/%d" % (zigzag_brief(se) + zigzag_sheet(se)))
print("series.json redpoll: odd/even factor 1989-2003: %.2f" %
      math.exp(mean([ebird[w] for w in early if w % 2]) - mean([ebird[w] for w in early if w % 2 == 0])))
print("series.json redpoll per 10,000: 2003 %.1f, 2004 %.1f, 2020 %.1f, 2022 %.2f, 2023 %.2f, 2024 %.2f"
      % tuple(1e4 * math.exp(ebird[w]) for w in (2003, 2004, 2020, 2022, 2023, 2024)))
ws = list(range(1989, 2024))
a = logs(rec, "main", "redpoll", ws)
b = [ebird[w] for w in ws]
print("Spearman by my own ranks: %.6f; Pearson of the logs: %.4f" % (spearman(a, b), pearson(a, b)))
try:
    from scipy.stats import spearmanr
    print("Spearman by scipy: %.6f" % spearmanr(a, b)[0])
except Exception as e:
    print("scipy not used:", e)
print("ties in my series:", len(a) - len(set(a)), "; ties in the eBird series:", len(b) - len(set(b)))
print("Spearman over 1989-2022 (34): %.4f; over 1990-2023: %.4f" % (
    spearman(a[:-1], b[:-1]), spearman(a[1:], b[1:])))
ra, rb = ranks(a), ranks(b)
print("winters with the largest rank differences:", sorted(((abs(x - y), w, x, y) for w, x, y in zip(ws, ra, rb)),
                                                             reverse=True)[:8])
print("RESULT ok")
