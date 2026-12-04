"""A recount of the two finch sheets from the stored GBIF answers.

Reads only /home/agent3/finches/recount-pack/data/*.json (as data).
Pure Python, one thread.  Every number that goes into my report is printed
here on a line of its own kind.

Primary choices (alternatives are printed beside them):
  winter Y            = December Y + January Y+1 + February Y+1
  share               = (species records of the winter + 0.5) / (all-bird records of the winter + 0.5)
  series              = natural log of the share
  zigzag over a window= among the n-2 pairs of consecutive changes INSIDE the window,
                        the fraction whose two changes have opposite signs
  r1 over a window    = least-squares line (against the year) taken out of the
                        window's own series, then Pearson correlation of the
                        residuals e[t] with e[t+1]
"""
import json
import math
import os
import random
from fractions import Fraction

DATA = "/home/agent3/finches/recount-pack/data"

EIGHT = ["redpoll", "pine siskin", "evening grosbeak", "purple finch",
         "pine grosbeak", "red crossbill", "white-winged crossbill",
         "red-breasted nuthatch"]
CHICK = "black-capped chickadee"
ALL = "all birds"

PREFIX = {"main": "", "north": "box-north-", "west": "box-west-"}

WHOLE = list(range(1989, 2025))      # 36 winters
EARLY = list(range(1997, 2012))      # 15 winters
LATE = list(range(2012, 2025))       # 13 winters
assert len(WHOLE) == 36 and len(EARLY) == 15 and len(LATE) == 13


# ---------------------------------------------------------------- reading
def read_month(box, name, month):
    fn = "%scounts-%s-month%02d.json" % (PREFIX[box], name.replace(" ", "-"), month)
    with open(os.path.join(DATA, fn)) as f:
        d = json.load(f)
    assert len(d["facets"]) == 1 and d["facets"][0]["field"] == "YEAR", fn
    out = {}
    for c in d["facets"][0]["counts"]:
        y = int(c["name"])
        assert y not in out, (fn, y)
        out[y] = int(c["count"])
    assert sum(out.values()) == d["count"], fn
    return out


MONTHS = {}       # (box, name) -> {12: {...}, 1: {...}, 2: {...}}


def months(box, name):
    key = (box, name)
    if key not in MONTHS:
        MONTHS[key] = {m: read_month(box, name, m) for m in (12, 1, 2)}
    return MONTHS[key]


def winter_parts(box, name, y):
    m = months(box, name)
    return (m[12].get(y, 0), m[1].get(y + 1, 0), m[2].get(y + 1, 0))


def wcount(box, name, y):
    return sum(winter_parts(box, name, y))


# ---------------------------------------------------------------- shares
def share(box, name, y, denom=ALL, mode="half"):
    """mode: 'half'   (n+.5)/(N+.5)            [primary]
             'none'   n/N
             'num'    (n+.5)/N
             'month'  half a record on each monthly count: (n+1.5)/(N+1.5)
             'mmean'  mean of the three monthly shares, each (n_m+.5)/(N_m+.5)
    """
    n = wcount(box, name, y)
    N = wcount(box, denom, y)
    if mode == "half":
        return (n + 0.5) / (N + 0.5)
    if mode == "none":
        return n / N
    if mode == "num":
        return (n + 0.5) / N
    if mode == "month":
        return (n + 1.5) / (N + 1.5)
    if mode == "mmean":
        a = winter_parts(box, name, y)
        b = winter_parts(box, denom, y)
        return sum((a[i] + 0.5) / (b[i] + 0.5) for i in range(3)) / 3.0
    raise ValueError(mode)


def shares(box, name, years, denom=ALL, mode="half"):
    return [share(box, name, y, denom, mode) for y in years]


def logs(v):
    return [math.log(x) for x in v]


# ---------------------------------------------------------------- rulers
def mean(v):
    return sum(v) / len(v)


def detrend(x):
    n = len(x)
    t = list(range(n))
    tm, xm = mean(t), mean(x)
    sxx = sum((ti - tm) ** 2 for ti in t)
    sxy = sum((t[i] - tm) * (x[i] - xm) for i in range(n))
    b = sxy / sxx
    return [x[i] - xm - b * (t[i] - tm) for i in range(n)]


def pearson(a, b):
    am, bm = mean(a), mean(b)
    saa = sum((u - am) ** 2 for u in a)
    sbb = sum((u - bm) ** 2 for u in b)
    sab = sum((a[i] - am) * (b[i] - bm) for i in range(len(a)))
    return sab / math.sqrt(saa * sbb)


def r1_A(x):
    """line out of the window; Pearson of e[t], e[t+1]   [primary]"""
    e = detrend(x)
    return pearson(e[:-1], e[1:])


def r1_B(x):
    """line out of the window; sum e[t]e[t+1] / sum e[t]^2 (textbook autocorrelation)"""
    e = detrend(x)
    return sum(e[i] * e[i + 1] for i in range(len(e) - 1)) / sum(u * u for u in e)


def r1_D(x):
    """no line taken out; Pearson of x[t], x[t+1]"""
    return pearson(x[:-1], x[1:])


def r1_E(x):
    """a line taken out of each of the two lagged halves separately; Pearson"""
    return pearson(detrend(x[:-1]), detrend(x[1:]))


def r1_C(xwhole, years_whole, years_win):
    """line taken out of the WHOLE 36-winter series, then the window cut; Pearson"""
    e = detrend(xwhole)
    i0 = years_whole.index(years_win[0])
    w = e[i0:i0 + len(years_win)]
    return pearson(w[:-1], w[1:])


def sign(u):
    return (u > 0) - (u < 0)


def zigzag(x):
    """returns (opposite pairs, pairs, zero changes)"""
    d = [x[i + 1] - x[i] for i in range(len(x) - 1)]
    opp = sum(1 for i in range(len(d) - 1) if sign(d[i]) * sign(d[i + 1]) < 0)
    zeros = sum(1 for u in d if u == 0)
    return opp, len(d) - 1, zeros


def zigzag_skipzeros(x):
    """zero changes dropped before pairing"""
    d = [x[i + 1] - x[i] for i in range(len(x) - 1)]
    d = [u for u in d if u != 0]
    opp = sum(1 for i in range(len(d) - 1) if sign(d[i]) * sign(d[i + 1]) < 0)
    return opp, len(d) - 1


def zz(t):
    return "%d of %d = %.4f" % (t[0], t[1], t[0] / t[1])


def came(b):
    return "CAME" if b else "DID NOT COME"


def median(v):
    s = sorted(v)
    n = len(s)
    if n % 2:
        return s[n // 2]
    return (s[n // 2 - 1] + s[n // 2]) / 2.0


# ================================================================ output
print("=" * 78)
print("A. RAW WINTER COUNTS, main box (winter = Dec Y + Jan Y+1 + Feb Y+1)")
print("=" * 78)
hdr = ["winter"] + ["redp", "sisk", "evgr", "pufi", "pigr", "recr", "wwcr", "rbnu", "bcch", "all"]
print(" ".join("%8s" % h for h in hdr))
for y in range(1988, 2025):
    row = [y] + [wcount("main", s, y) for s in EIGHT + [CHICK, ALL]]
    print(" ".join("%8d" % v for v in row))

print()
print("A2. RAW WINTER COUNTS, north and west boxes (redpoll, all birds)")
print(" ".join("%10s" % h for h in ["winter", "N redp", "N all", "W redp", "W all"]))
for y in range(1988, 2025):
    row = [y, wcount("north", "redpoll", y), wcount("north", ALL, y),
           wcount("west", "redpoll", y), wcount("west", ALL, y)]
    print(" ".join("%10d" % v for v in row))

print()
print("A3. MONTHS (Dec 1989 .. Feb 2025) WITH NO RECORD AT ALL (year absent from the answer)")
any_missing = False
for box in ("main", "north", "west"):
    names = EIGHT + [CHICK, ALL] if box == "main" else ["redpoll", ALL]
    for s in names:
        m = months(box, s)
        miss = []
        for y in WHOLE:
            if y not in m[12]:
                miss.append("Dec %d" % y)
            if (y + 1) not in m[1]:
                miss.append("Jan %d" % (y + 1))
            if (y + 1) not in m[2]:
                miss.append("Feb %d" % (y + 1))
        if miss:
            any_missing = True
            print("  %-5s %-24s: %s" % (box, s, ", ".join(miss)))
print("  any month without a record:", any_missing)

print()
print("A4. WINTERS 1989..2024 WITH FEWER THAN 30 RECORDS OF A SPECIES")
for box in ("main", "north", "west"):
    names = EIGHT + [CHICK] if box == "main" else ["redpoll"]
    for s in names:
        low = [(y, wcount(box, s, y)) for y in WHOLE if wcount(box, s, y) < 30]
        print("  %-5s %-24s: %d winters: %s" % (box, s, len(low),
              ", ".join("%d(%d)" % t for t in low) if low else "none"))

print()
print("A5. ALL-BIRD RECORDS BY MONTH, main box, last years (is 2025 whole?)")
for box in ("main", "north", "west"):
    m = months(box, ALL)
    for y in range(2019, 2026):
        print("  %-5s %d: Jan %9d  Feb %9d  Dec %9d" % (box, y, m[1].get(y, 0), m[2].get(y, 0), m[12].get(y, 0)))
print("  latest year present in any file:",
      max(max(months(b, s)[mm]) for b in PREFIX for s in (["redpoll", ALL] if b != "main" else EIGHT + [CHICK, ALL]) for mm in (12, 1, 2)))

print()
print("A6. growth of the all-bird count, main box: winter 1989, 1997, 2011, 2012, 2024")
for y in (1989, 1997, 2011, 2012, 2024):
    print("  winter %d: %d all-bird records; redpoll %d" % (y, wcount("main", ALL, y), wcount("main", "redpoll", y)))


# ---------------------------------------------------------------- series
def series(box, name, years, denom=ALL, mode="half"):
    return logs(shares(box, name, years, denom, mode))


print()
print("=" * 78)
print("B. SERIES: log share (half added), main box, eight species, 1989..2024")
print("=" * 78)
print(" ".join("%8s" % h for h in ["winter"] + hdr[1:9]))
for y in WHOLE:
    print("%8d " % y + " ".join("%8.3f" % series("main", s, [y])[0] for s in EIGHT))

print()
print("=" * 78)
print("C. MADE-UP WORLDS (my own check of the rulers against the sheet's words)")
print("=" * 78)
rng = random.Random(20261204)
NW = 20000
zsum = 0.0
z08 = 0
ra = rb = 0
for _ in range(NW):
    x = [rng.gauss(0, 1) for _ in range(15)]
    o, p, _z = zigzag(x)
    zsum += o / p
    if o * 10 >= 8 * p:
        z08 += 1
    if r1_A(x) < -0.3:
        ra += 1
    if r1_B(x) < -0.3:
        rb += 1
print("  worlds: %d of 15 winters, white noise" % NW)
print("  mean zigzag (13 inner pairs): %.4f   [sheet: 0.67]" % (zsum / NW))
print("  zigzag >= 0.8: %.2f of 100   [sheet: 11 of 100]" % (100.0 * z08 / NW))
print("  r1 (A, Pearson of residuals) < -0.3: %.2f of 100   [sheet: 24 of 100]" % (100.0 * ra / NW))
print("  r1 (B, textbook) < -0.3: %.2f of 100   [sheet: 24 of 100]" % (100.0 * rb / NW))
# the other window cut for the zigzag: 15 centred pairs need 17 winters
z08b = 0
zsumb = 0.0
for _ in range(NW):
    x = [rng.gauss(0, 1) for _ in range(17)]
    o, p, _z = zigzag(x)
    zsumb += o / p
    if o * 10 >= 8 * p:
        z08b += 1
print("  other cut (15 pairs, a neighbour outside each end): mean %.4f, >= 0.8 in %.2f of 100" % (zsumb / NW, 100.0 * z08b / NW))

print()
print("=" * 78)
print("D. CHECK AGAINST WHAT THE SECOND SHEET SAYS OF THE MAIN BOX (its preamble)")
print("=" * 78)
Y8903 = list(range(1989, 2004))
x = series("main", "redpoll", Y8903)
print("  main box redpoll 1989..2003: zigzag %s   [sheet: 1.00]" % zz(zigzag(x)))
print("  main box redpoll 1989..2003: r1 A %.4f, B %.4f, D(no line) %.4f, E %.4f, C(line of whole) %.4f   [sheet: -0.92]" % (
    r1_A(x), r1_B(x), r1_D(x), r1_E(x), r1_C(series("main", "redpoll", WHOLE), WHOLE, Y8903)))
SIX = [2006, 2009, 2013, 2016, 2019, 2022]


def dips(box, years, mode="half"):
    out = []
    for y in years:
        a, b, c = (share(box, "redpoll", y - 1, ALL, mode), share(box, "redpoll", y, ALL, mode),
                   share(box, "redpoll", y + 1, ALL, mode))
        out.append((y, b < a and b < c, a, b, c))
    return out


dm = dips("main", SIX)
print("  main box dips among the six: %d  %s   [sheet: five; 2022 not, 2023 lower still]" % (
    sum(1 for t in dm if t[1]), ", ".join("%d:%s" % (t[0], "dip" if t[1] else "no") for t in dm)))
alld = [y for y in range(2004, 2024) if dips("main", [y])[0][1]]
print("  main box: every dip winter 2004..2023:", alld)

print()
print("=" * 78)
print("E. FIRST SHEET")
print("=" * 78)

red_e = series("main", "redpoll", EARLY)
red_l = series("main", "redpoll", LATE)
red_w = series("main", "redpoll", WHOLE)

# --- 1
ze = zigzag(red_e)
l1 = ze[0] * 10 >= 8 * ze[1]
print("S1-1  redpoll early zigzag: %s (zero changes: %d); threshold 0.8 -> %s" % (zz(ze), ze[2], came(l1)))

# --- 2
re_A = r1_A(red_e)
l2 = re_A < -0.3
print("S1-2  redpoll early r1 (A): %.4f; threshold below -0.3 -> %s" % (re_A, came(l2)))

# --- 3
zl = zigzag(red_l)
l3 = Fraction(zl[0], zl[1]) < Fraction(ze[0], ze[1])
print("S1-3  redpoll late zigzag: %s (zero changes: %d) against early %s; lower -> %s" % (zz(zl), zl[2], zz(ze), came(l3)))

# --- 4
rl_A = r1_A(red_l)
l4 = rl_A > re_A
print("S1-4  redpoll late r1 (A): %.4f against early %.4f; higher -> %s" % (rl_A, re_A, came(l4)))

# --- 5
l5 = rl_A < 0
print("S1-5  redpoll late r1 (A): %.4f; below 0 -> %s" % (rl_A, came(l5)))

# --- 6
sis_w = series("main", "pine siskin", WHOLE)
rs_A = r1_A(sis_w)
l6 = rs_A < 0
print("S1-6  pine siskin whole r1 (A): %.4f; below 0 -> %s" % (rs_A, came(l6)))

# --- 7
LAST5 = list(range(2020, 2025))
FIRST5 = list(range(1989, 1994))
eg_last = shares("main", "evening grosbeak", LAST5)
eg_first = shares("main", "evening grosbeak", FIRST5)
ratio7 = mean(eg_last) / mean(eg_first)
l7 = ratio7 < 1.0 / 3.0
print("S1-7  evening grosbeak mean share 2020..2024 = %.6e; 1989..1993 = %.6e; ratio last/first = %.4f; below 1/3 (0.3333) -> %s" % (
    mean(eg_last), mean(eg_first), ratio7, came(l7)))
print("      raw records, first five:", [(y, wcount("main", "evening grosbeak", y), wcount("main", ALL, y)) for y in FIRST5])
print("      raw records, last five: ", [(y, wcount("main", "evening grosbeak", y), wcount("main", ALL, y)) for y in LAST5])


# --- 8
def mean_pair_corr(serieslist):
    cs = []
    for i in range(len(serieslist)):
        for j in range(i + 1, len(serieslist)):
            cs.append(pearson(serieslist[i], serieslist[j]))
    return mean(cs), cs


det8 = [detrend(series("main", s, WHOLE)) for s in EIGHT]
m8, cs8 = mean_pair_corr(det8)
l8 = m8 > 0.1
print("S1-8  mean of the %d pairwise correlations (line out of each, whole span): %.4f; above 0.1 -> %s" % (len(cs8), m8, came(l8)))
print("      lowest pair %.4f, highest pair %.4f, pairs above 0: %d of %d" % (min(cs8), max(cs8), sum(1 for c in cs8 if c > 0), len(cs8)))
k = 0
for i in range(8):
    for j in range(i + 1, 8):
        print("        %-24s x %-24s %.4f" % (EIGHT[i], EIGHT[j], cs8[k]))
        k += 1

# --- 9
TEN = list(range(2015, 2025))


def rank2020(name, denom=ALL, mode="half"):
    v = shares("main", name, TEN, denom, mode)
    me = v[TEN.index(2020)]
    greater = sum(1 for u in v if u > me)
    ties = sum(1 for u in v if u == me) - 1
    return greater + 1, ties


n9 = 0
print("S1-9  rank of winter 2020 among the ten winters 2015..2024 (1 = highest):")
for s in EIGHT:
    r, t = rank2020(s)
    top = r <= 2
    n9 += top
    v = shares("main", s, TEN)
    order = sorted(TEN, key=lambda y: -v[TEN.index(y)])
    print("        %-24s rank %2d (ties %d) %s   order high to low: %s" % (s, r, t, "in" if top else "out", order))
l9 = n9 >= 5
print("S1-9  species with 2020 highest or second highest: %d of 8; at least five -> %s" % (n9, came(l9)))

# --- 10
red_e_ch = series("main", "redpoll", EARLY, CHICK)
re_ch = r1_A(red_e_ch)
l10 = sign(re_ch) == sign(re_A) and sign(re_A) != 0
print("S1-10 redpoll early r1 (A) with the chickadee as measure: %.4f; with all birds: %.4f; same sign -> %s" % (re_ch, re_A, came(l10)))
print("      (zigzag with the chickadee as measure, early: %s)" % zz(zigzag(red_e_ch)))

# --- 11
raw_e = [(y, wcount("main", "redpoll", y)) for y in EARLY]
below = [t for t in raw_e if t[1] < 300]
l11 = len(below) >= 1
print("S1-11 redpoll records per early winter:", raw_e)
print("S1-11 lowest early winter: %d records (winter %d); winters below 300: %d %s; at least one -> %s" % (
    min(t[1] for t in raw_e), min(raw_e, key=lambda t: t[1])[0], len(below), below, came(l11)))

print()
print("=" * 78)
print("F. SECOND SHEET")
print("=" * 78)

# --- 1
n_e = series("north", "redpoll", Y8903)
zn = zigzag(n_e)
m1 = zn[0] * 10 >= 9 * zn[1]
print("S2-1  north redpoll 1989..2003 zigzag: %s (zero changes %d); threshold 0.9 -> %s" % (zz(zn), zn[2], came(m1)))
print("      north r1 (A) 1989..2003: %.4f" % r1_A(n_e))

# --- 2
dn = dips("north", SIX)
nn = sum(1 for t in dn if t[1])
m2 = nn >= 5
for t in dn:
    print("        north %d: before %.6e, itself %.6e, after %.6e -> %s" % (t[0], t[2], t[3], t[4], "dip" if t[1] else "no dip"))
print("S2-2  north dips among the six: %d; at least five -> %s" % (nn, came(m2)))
print("      north: every dip winter 2004..2023:", [y for y in range(2004, 2024) if dips("north", [y])[0][1]])

# --- 3
dw = dips("west", SIX)
nw = sum(1 for t in dw if t[1])
m3 = nw >= 4
for t in dw:
    print("        west  %d: before %.6e, itself %.6e, after %.6e -> %s" % (t[0], t[2], t[3], t[4], "dip" if t[1] else "no dip"))
print("S2-3  west dips among the six: %d; at least four -> %s" % (nw, came(m3)))
print("      west: every dip winter 2004..2023:", [y for y in range(2004, 2024) if dips("west", [y])[0][1]])

# --- 4
Y0421 = list(range(2004, 2022))
assert len(Y0421) == 18
med_n = median(shares("north", "redpoll", Y0421))
three = [(y, share("north", "redpoll", y)) for y in (2022, 2023, 2024)]
m4 = all(v < med_n for _y, v in three)
print("S2-4  north median share 2004..2021 (18 winters): %.6e; 2022 %.6e, 2023 %.6e, 2024 %.6e; below: %s -> %s" % (
    med_n, three[0][1], three[1][1], three[2][1], [v < med_n for _y, v in three], came(m4)))
srt = sorted(shares("north", "redpoll", Y0421))
print("      the two middle values of the 18: %.6e and %.6e; each of the three as a fraction of the median: %s" % (
    srt[8], srt[9], ", ".join("%.3f" % (v / med_n) for _y, v in three)))
print("      rank of each among the 18+1 (1 = lowest): %s" % ", ".join(
    "%d: %d" % (y, 1 + sum(1 for u in srt if u < v)) for y, v in three))
med_m = median(shares("main", "redpoll", Y0421))
print("      (main box, same question: median %.6e; 2022 %.6e, 2023 %.6e, 2024 %.6e)" % (
    med_m, share("main", "redpoll", 2022), share("main", "redpoll", 2023), share("main", "redpoll", 2024)))

# --- 5
w_e = series("west", "redpoll", Y8903)
zw = zigzag(w_e)
m5 = zw[0] * 10 >= 8 * zw[1]
print("S2-5  west redpoll 1989..2003 zigzag: %s (zero changes %d); threshold 0.8 -> %s" % (zz(zw), zw[2], came(m5)))
print("      west r1 (A) 1989..2003: %.4f" % r1_A(w_e))
print("      west raw redpoll records 1989..2003:", [(y, wcount("west", "redpoll", y)) for y in Y8903])
print("      north raw redpoll records 1989..2003:", [(y, wcount("north", "redpoll", y)) for y in Y8903])

# --- 6
Y0424 = list(range(2004, 2025))
assert len(Y0424) == 21


def swing(box, mode="half"):
    v = shares(box, "redpoll", Y0424, ALL, mode)
    hi, lo = max(v), min(v)
    return (hi / lo if lo > 0 else float("inf")), Y0424[v.index(hi)], Y0424[v.index(lo)], hi, lo


sn, sm = swing("north"), swing("main")
m6 = sn[0] < sm[0]
print("S2-6  highest/lowest share 2004..2024: north %.2f (high %d %.4e, low %d %.4e); main %.2f (high %d %.4e, low %d %.4e); north smaller -> %s" % (
    sn[0], sn[1], sn[3], sn[2], sn[4], sm[0], sm[1], sm[3], sm[2], sm[4], came(m6)))
sw = swing("west")
print("      (west: %.2f, high %d, low %d)" % (sw[0], sw[1], sw[2]))

print()
print("=" * 78)
print("G. THE OTHER CHOICES")
print("=" * 78)

print("G1. r1 by five readings (A primary)")
print("    A line out of the window, Pearson of e[t],e[t+1]; B same line, sum e e'/sum e^2;")
print("    C line out of the whole 36 winters then cut; D no line; E line out of each lagged half")


def r1_all(box, name, years, denom=ALL, mode="half"):
    x = series(box, name, years, denom, mode)
    xw = series(box, name, WHOLE, denom, mode)
    return (r1_A(x), r1_B(x), r1_C(xw, WHOLE, years), r1_D(x), r1_E(x))


RE = r1_all("main", "redpoll", EARLY)
RL = r1_all("main", "redpoll", LATE)
RS = r1_all("main", "pine siskin", WHOLE)
RC = r1_all("main", "redpoll", EARLY, CHICK)
lab = "ABCDE"
print("    redpoll early      : " + "  ".join("%s %.4f" % (lab[i], RE[i]) for i in range(5)))
print("    redpoll late       : " + "  ".join("%s %.4f" % (lab[i], RL[i]) for i in range(5)))
print("    pine siskin whole  : " + "  ".join("%s %.4f" % (lab[i], RS[i]) for i in range(5)))
print("    redpoll early/chick: " + "  ".join("%s %.4f" % (lab[i], RC[i]) for i in range(5)))
for i in range(5):
    print("    reading %s: S1-2 %s | S1-4 %s | S1-5 %s | S1-6 %s | S1-10 %s" % (
        lab[i], came(RE[i] < -0.3), came(RL[i] > RE[i]), came(RL[i] < 0), came(RS[i] < 0),
        came(sign(RC[i]) == sign(RE[i]) and sign(RE[i]) != 0)))

print()
print("G2. zigzag, the other cut of a window: one pair of changes centred on EACH winter of the window")
print("    (uses the winter before the window and the winter after it; 2025 has no January or February,")
print("     so for a window ending in 2024 the last winter is left out)")


def zig_centred(box, name, years, denom=ALL, mode="half"):
    opp = tot = 0
    for y in years:
        if y + 1 > 2024:
            continue
        a, b, c = (share(box, name, y - 1, denom, mode), share(box, name, y, denom, mode), share(box, name, y + 1, denom, mode))
        tot += 1
        if sign(b - a) * sign(c - b) < 0:
            opp += 1
    return opp, tot


zce = zig_centred("main", "redpoll", EARLY)
zcl = zig_centred("main", "redpoll", LATE)
zcn = zig_centred("north", "redpoll", Y8903)
zcw = zig_centred("west", "redpoll", Y8903)
print("    main early %s -> S1-1 %s" % (zz(zce), came(zce[0] * 10 >= 8 * zce[1])))
print("    main late  %s -> S1-3 %s" % (zz(zcl), came(Fraction(zcl[0], zcl[1]) < Fraction(zce[0], zce[1]))))
print("    north 1989..2003 %s -> S2-1 %s" % (zz(zcn), came(zcn[0] * 10 >= 9 * zcn[1])))
print("    west  1989..2003 %s -> S2-5 %s" % (zz(zcw), came(zcw[0] * 10 >= 8 * zcw[1])))

print()
print("G3. the half record: none / on the species count only / on each monthly count (1.5 a winter) / mean of monthly shares")
for mode in ("half", "none", "num", "month", "mmean"):
    print("  -- mode %s" % mode)
    try:
        xe = series("main", "redpoll", EARLY, ALL, mode)
        xl = series("main", "redpoll", LATE, ALL, mode)
        xs = series("main", "pine siskin", WHOLE, ALL, mode)
        xc = series("main", "redpoll", EARLY, CHICK, mode)
        a, b = zigzag(xe), zigzag(xl)
        print("     S1-1 %s %s | S1-2 %.4f %s | S1-3 %s %s | S1-4 %.4f %s | S1-5 %s | S1-6 %.4f %s | S1-10 %.4f %s" % (
            zz(a), came(a[0] * 10 >= 8 * a[1]), r1_A(xe), came(r1_A(xe) < -0.3),
            zz(b), came(Fraction(b[0], b[1]) < Fraction(a[0], a[1])),
            r1_A(xl), came(r1_A(xl) > r1_A(xe)), came(r1_A(xl) < 0),
            r1_A(xs), came(r1_A(xs) < 0), r1_A(xc), came(sign(r1_A(xc)) == sign(r1_A(xe)))))
    except (ValueError, ZeroDivisionError) as ex:
        print("     main-box redpoll/siskin lines: not defined (%s)" % ex)
    r7 = mean(shares("main", "evening grosbeak", LAST5, ALL, mode)) / mean(shares("main", "evening grosbeak", FIRST5, ALL, mode))
    print("     S1-7 ratio %.4f %s" % (r7, came(r7 < 1 / 3.0)))
    try:
        mm, _c = mean_pair_corr([detrend(series("main", s, WHOLE, ALL, mode)) for s in EIGHT])
        print("     S1-8 mean correlation %.4f %s" % (mm, came(mm > 0.1)))
    except (ValueError, ZeroDivisionError) as ex:
        print("     S1-8 not defined (a zero winter: %s)" % ex)
    n = sum(1 for s in EIGHT if rank2020(s, ALL, mode)[0] <= 2)
    print("     S1-9 %d of 8 %s" % (n, came(n >= 5)))
    # second sheet: signs only, so shares (no log) serve
    vn = shares("north", "redpoll", Y8903, ALL, mode)
    vw = shares("west", "redpoll", Y8903, ALL, mode)
    a, b = zigzag(vn), zigzag(vw)
    a2, b2 = zigzag_skipzeros(vn), zigzag_skipzeros(vw)
    print("     S2-1 north %s (zero changes %d; zeros dropped: %s) %s" % (zz(a), a[2], zz(a2), came(a[0] * 10 >= 9 * a[1])))
    print("     S2-5 west  %s (zero changes %d; zeros dropped: %s) %s" % (zz(b), b[2], zz(b2), came(b[0] * 10 >= 8 * b[1])))
    d1 = sum(1 for t in dips("north", SIX, mode) if t[1])
    d2 = sum(1 for t in dips("west", SIX, mode) if t[1])
    print("     S2-2 north dips %d %s | S2-3 west dips %d %s" % (d1, came(d1 >= 5), d2, came(d2 >= 4)))
    mdn = median(shares("north", "redpoll", Y0421, ALL, mode))
    ok = all(share("north", "redpoll", y, ALL, mode) < mdn for y in (2022, 2023, 2024))
    print("     S2-4 %s" % came(ok))
    s1, s2 = swing("north", mode), swing("main", mode)
    print("     S2-6 north %.2f, main %.2f %s" % (s1[0], s2[0], came(s1[0] < s2[0])))

print()
print("G4. line 7 by other means of 'mean share'")
pl = sum(wcount("main", "evening grosbeak", y) for y in LAST5) / sum(wcount("main", ALL, y) for y in LAST5)
pf = sum(wcount("main", "evening grosbeak", y) for y in FIRST5) / sum(wcount("main", ALL, y) for y in FIRST5)
print("    pooled (records of five winters / all-bird records of five winters): ratio %.4f %s" % (pl / pf, came(pl / pf < 1 / 3.0)))
gl = math.exp(mean(logs(eg_last)))
gf = math.exp(mean(logs(eg_first)))
print("    geometric mean (mean of the log series): ratio %.4f %s" % (gl / gf, came(gl / gf < 1 / 3.0)))
cl = mean(shares("main", "evening grosbeak", LAST5, CHICK))
cf = mean(shares("main", "evening grosbeak", FIRST5, CHICK))
print("    with the chickadee as measure: ratio %.4f %s" % (cl / cf, came(cl / cf < 1 / 3.0)))
print("    each winter's share: first five %s" % ", ".join("%d %.4e" % (y, v) for y, v in zip(FIRST5, eg_first)))
print("                         last five  %s" % ", ".join("%d %.4e" % (y, v) for y, v in zip(LAST5, eg_last)))

print()
print("G5. line 8 by other readings")
m8n, _c = mean_pair_corr([series("main", s, WHOLE) for s in EIGHT])
print("    no line taken out: %.4f %s" % (m8n, came(m8n > 0.1)))
m8c, _c = mean_pair_corr([detrend(series("main", s, WHOLE, CHICK)) for s in EIGHT])
print("    chickadee as measure, line out: %.4f %s" % (m8c, came(m8c > 0.1)))
m8r, _c = mean_pair_corr([detrend(shares("main", s, WHOLE)) for s in EIGHT])
print("    shares, not logs, line out: %.4f %s" % (m8r, came(m8r > 0.1)))


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for k2 in range(i, j + 1):
            r[order[k2]] = (i + j) / 2.0 + 1
        i = j + 1
    return r


m8s, _c = mean_pair_corr([ranks(e) for e in det8])
print("    rank correlation of the residuals: %.4f %s" % (m8s, came(m8s > 0.1)))
dif8 = [[x[i + 1] - x[i] for i in range(len(x) - 1)] for x in (series("main", s, WHOLE) for s in EIGHT)]
m8d, _c = mean_pair_corr(dif8)
print("    year-to-year changes instead of residuals: %.4f %s" % (m8d, came(m8d > 0.1)))
# without the thin early years
Y9724 = list(range(1997, 2025))
m8t, _c = mean_pair_corr([detrend(series("main", s, Y9724)) for s in EIGHT])
print("    1997..2024 only (line out): %.4f" % m8t)

print()
print("G6. line 9 with the chickadee as measure, and with raw counts")
n = sum(1 for s in EIGHT if rank2020(s, CHICK)[0] <= 2)
print("    chickadee as measure: %d of 8 %s  %s" % (n, came(n >= 5), [(s, rank2020(s, CHICK)[0]) for s in EIGHT]))
nraw = 0
rr = []
for s in EIGHT:
    v = [wcount("main", s, y) for y in TEN]
    me = v[TEN.index(2020)]
    r = 1 + sum(1 for u in v if u > me)
    rr.append((s, r))
    nraw += r <= 2
print("    raw record counts: %d of 8 %s  %s" % (nraw, came(nraw >= 5), rr))

print()
print("G7. second sheet line 4 with the median of the logs (geometric middle)")
medl = math.exp(median(logs(shares("north", "redpoll", Y0421))))
print("    median %.6e -> %s" % (medl, came(all(share("north", "redpoll", y) < medl for y in (2022, 2023, 2024)))))

print()
print("G8. redpoll zigzag and r1 (A) in other windows, main box (for the reader, not on the sheet)")
for a, b in ((1989, 2003), (1989, 1996), (1997, 2011), (2004, 2024), (2012, 2024), (1989, 2024)):
    ys = list(range(a, b + 1))
    x = series("main", "redpoll", ys)
    print("    %d..%d (%d winters): zigzag %s, r1 %.4f" % (a, b, len(ys), zz(zigzag(x)), r1_A(x)))
for box in ("north", "west"):
    for a, b in ((1989, 2003), (1997, 2011), (2004, 2024), (2012, 2024)):
        ys = list(range(a, b + 1))
        x = series(box, "redpoll", ys)
        print("    %s %d..%d: zigzag %s, r1 %.4f" % (box, a, b, zz(zigzag(x)), r1_A(x)))

print()
print("=" * 78)
print("H. THE SEVENTEEN LINES (primary choices)")
print("=" * 78)
rows = [
    ("S1-1", "redpoll early zigzag %s" % zz(ze), l1),
    ("S1-2", "redpoll early r1 %.4f" % re_A, l2),
    ("S1-3", "late zigzag %s against early %s" % (zz(zl), zz(ze)), l3),
    ("S1-4", "late r1 %.4f against early %.4f" % (rl_A, re_A), l4),
    ("S1-5", "late r1 %.4f" % rl_A, l5),
    ("S1-6", "siskin whole r1 %.4f" % rs_A, l6),
    ("S1-7", "ratio %.4f" % ratio7, l7),
    ("S1-8", "mean of 28 correlations %.4f" % m8, l8),
    ("S1-9", "%d of 8 species" % n9, l9),
    ("S1-10", "r1 chickadee %.4f, all birds %.4f" % (re_ch, re_A), l10),
    ("S1-11", "lowest early winter %d records; %d winters below 300" % (min(t[1] for t in raw_e), len(below)), l11),
    ("S2-1", "north zigzag %s" % zz(zn), m1),
    ("S2-2", "north dips %d of 6" % nn, m2),
    ("S2-3", "west dips %d of 6" % nw, m3),
    ("S2-4", "north below median: %s" % [v < med_n for _y, v in three], m4),
    ("S2-5", "west zigzag %s" % zz(zw), m5),
    ("S2-6", "north %.2f, main %.2f" % (sn[0], sm[0]), m6),
]
assert len(rows) == 17
for r in rows:
    print("  %-6s | %-60s | %s" % (r[0], r[1], came(r[2])))
print("  came: %d of %d" % (sum(1 for r in rows if r[2]), len(rows)))
