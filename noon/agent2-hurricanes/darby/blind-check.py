#!/usr/bin/env python
"""Blind recomputation for BRIEF.md (written from the brief alone)."""
import gzip
import math
from datetime import datetime, timedelta

import numpy as np

HURDAT = "/home/agent2/swell-data/hurdat/hurdat2-nepac-1949-2025-092926.txt"
NDBC = "/home/agent2/swell-data/ndbc/%s%s2022.txt.gz"
BUOYS = {"51101": (24.340, -162.073), "51004": (17.504, -152.197), "51002": (17.070, -157.755)}
ORDER = ["51004", "51002", "51101"]
BINS = [0.0625, 0.0675, 0.0725, 0.0925]
R = 6371.0
G = 9.81


def fmt(t):
    return t.strftime("%d %b %H:%M")


# ---------------------------------------------------------------- 1. best track
def read_storm(code):
    fixes = {}
    with open(HURDAT) as fh:
        lines = fh.read().splitlines()
    i = 0
    found = 0
    while i < len(lines):
        parts = [p.strip() for p in lines[i].split(",")]
        n = int(parts[2])
        if parts[0] == code:
            found += 1
            for ln in lines[i + 1:i + 1 + n]:
                p = [q.strip() for q in ln.split(",")]
                t = datetime.strptime(p[0] + p[1], "%Y%m%d%H%M")
                lat = float(p[4][:-1]) * (1 if p[4][-1] == "N" else -1)
                lon = float(p[5][:-1]) * (-1 if p[5][-1] == "W" else 1)
                assert p[4][-1] in "NS" and p[5][-1] in "EW"
                assert t not in fixes
                fixes[t] = (lat, lon, int(p[6]), int(p[7]), p[3], p[2])
            assert len(fixes) == n
        i += 1 + n
    assert found == 1, (code, found)
    return fixes


def gc(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(a))


def gc2(lat1, lon1, lat2, lon2):
    # second formula (spherical law of cosines) as a cross-check
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    return R * math.acos(math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl))


darby = read_storm("EP052022")
bonnie = read_storm("EP042022")
PLACES = [
    ("Darby 11 Jul 18:00", darby, datetime(2022, 7, 11, 18, 0)),
    ("Bonnie 05 Jul 12:00", bonnie, datetime(2022, 7, 5, 12, 0)),
    ("Bonnie 08 Jul 00:00", bonnie, datetime(2022, 7, 8, 0, 0)),
]
EXTRA = ("Darby 16 Jul 12:00", darby, datetime(2022, 7, 16, 12, 0))

print("=== 1. FIXES")
for name, st, t in PLACES + [EXTRA]:
    lat, lon, w, p, status, rec = st[t]
    print(f"{name}: lat {lat:.1f}  lon {lon:.1f}  wind {w} kt  pressure {p} mb  status {status}  record-id '{rec}'")

print("\n=== 1. DISTANCES (km, haversine, R = 6371)")
pairs = []
for name, st, t in PLACES:
    for b in ORDER:
        pairs.append((name, st, t, b))
pairs.append((EXTRA[0], EXTRA[1], EXTRA[2], "51004"))
dist = {}
for name, st, t, b in pairs:
    lat, lon = st[t][:2]
    d = gc(lat, lon, *BUOYS[b])
    d2 = gc2(lat, lon, *BUOYS[b])
    assert abs(d - d2) < 1e-6, (d, d2)
    dist[(name, b)] = d
    print(f"{name:20s} -> {b}: {d:9.2f} km")
assert len(dist) == 10

print("\n=== 2. ARRIVALS (fix time + distance / (g/(4 pi f)), g = 9.81)")
for f in BINS:
    cg = G / (4 * math.pi * f)
    print(f"   f = {f:.4f} Hz: group speed {cg:.4f} m/s = {cg*3.6:.3f} km/h")
n2 = 0
for name, st, t, b in pairs:
    d = dist[(name, b)]
    row = []
    for f in BINS:
        cg = G / (4 * math.pi * f)
        hours = d * 1000.0 / cg / 3600.0
        arr = t + timedelta(hours=hours)
        arr_min = (arr + timedelta(seconds=30)).replace(second=0, microsecond=0)
        row.append(f"{f:.4f}: {fmt(arr_min)} (+{hours:7.2f} h)")
        n2 += 1
    print(f"{name:20s} -> {b} ({d:8.1f} km) | " + " | ".join(row))
assert n2 == 40


# ---------------------------------------------------------------- 3. buoys
def read_kind(station, kind):
    with gzip.open(NDBC % (station, kind), "rt") as fh:
        lines = fh.read().splitlines()
    assert lines[0].startswith("#YY"), lines[0][:20]
    freqs = [float(x) for x in lines[0].split()[5:]]
    recs = {}
    dups = 0
    nhead = 0
    for ln in lines[1:]:
        if ln.startswith("#"):
            nhead += 1
            continue
        p = ln.split()
        assert len(p) == 5 + len(freqs), (station, kind, ln[:30], len(p))
        t = datetime(int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]))
        if t in recs:
            dups += 1
        recs[t] = np.array([float(x) for x in p[5:]])
    return freqs, recs, dups, nhead


WINDOWS = [
    ("a", datetime(2022, 7, 12, 0, 0), datetime(2022, 7, 17, 0, 0), ORDER),
    ("b", datetime(2022, 7, 12, 0, 0), datetime(2022, 7, 18, 0, 0), ORDER),
    ("c", datetime(2022, 7, 11, 0, 0), datetime(2022, 7, 15, 12, 0), ORDER),
    ("d", datetime(2022, 7, 9, 0, 0), datetime(2022, 7, 16, 6, 0), ["51004"]),
]
T0 = datetime(2022, 7, 3, 0, 0)
T1 = datetime(2022, 7, 20, 0, 0)  # 19 July included to its end

results = {}
doubt = []
for b in ORDER:
    fw, w, dw, hw = read_kind(b, "w")
    fd, d, dd, hd = read_kind(b, "d")
    fj, j, dj, hj = read_kind(b, "j")
    assert fw == fd == fj
    idx = [fw.index(f) for f in BINS]
    print(f"\n=== 3. BUOY {b}")
    print(f"  records in year: w {len(w)}, d {len(d)}, j {len(j)}; duplicates {dw},{dd},{dj}; extra header lines {hw},{hd},{hj}")
    print(f"  frequencies ({len(fw)}): first {fw[:3]} ... bins used at columns {idx}")
    allr1 = np.concatenate([v for v in j.values()])
    ok = allr1 < 998
    print(f"  r1 raw values: max (non-missing) {allr1[ok].max():.2f}, median {np.median(allr1[ok]):.2f} -> hundredths, multiplied by 0.01")
    assert allr1[ok].max() > 2.0
    sel = lambda recs: sorted(t for t in recs if T0 <= t < T1)
    tw, td, tj = sel(w), sel(d), sel(j)
    common = sorted(set(tw) & set(td) & set(tj))
    print(f"  3-19 July records: w {len(tw)}, d {len(td)}, j {len(tj)}, in all three {len(common)} (a full hourly set would be {17*24})")
    print(f"  first {fmt(common[0])}, last {fmt(common[-1])}; minutes of the hour seen: {sorted(set(t.minute for t in common))}")
    gaps = [(common[i], common[i + 1]) for i in range(len(common) - 1) if common[i + 1] - common[i] != timedelta(hours=1)]
    print(f"  steps that are not one hour: {len(gaps)}")
    for g0, g1 in gaps:
        print(f"     {fmt(g0)} -> {fmt(g1)}  ({(g1-g0).total_seconds()/3600:.2f} h)")
    W = np.array([w[t][idx] for t in common])
    D = np.array([d[t][idx] for t in common])
    J = np.array([j[t][idx] for t in common])
    miss = (W >= 998) | (D >= 998) | (J >= 998)
    print(f"  missing values (999) in the four bins, 3-19 July: w {int((W>=998).sum())}, d {int((D>=998).sum())}, j {int((J>=998).sum())}")
    print(f"  density exactly 0.00 in the four bins (per bin): {[int(x) for x in (W==0).sum(axis=0)]}")
    print(f"  alpha1 range in the four bins: {D[D<998].min():.0f}..{D[D<998].max():.0f}")
    E = W * (J * 0.01) * np.sin(np.radians(D))
    E[miss] = 0.0
    neg = E < 0
    E[neg] = 0.0
    print(f"  eastward part set to zero because negative (per bin): {[int(x) for x in neg.sum(axis=0)]} of {len(common)}")
    n = len(common)
    cen = np.full_like(E, np.nan)
    tra = np.full_like(E, np.nan)
    for i in range(n):
        if 1 <= i <= n - 2:
            cen[i] = E[i - 1:i + 2].mean(axis=0)
        if i >= 2:
            tra[i] = E[i - 2:i + 1].mean(axis=0)
    times = np.array(common)
    for wn, a, z, who in WINDOWS:
        if b not in who:
            continue
        inw = np.array([(a <= t <= z) for t in common])
        print(f"  window ({wn}) {fmt(a)} .. {fmt(z)}: {int(inw.sum())} records, first {fmt(times[inw][0])}, last {fmt(times[inw][-1])}")
        for k, f in enumerate(BINS):
            out = []
            for label, arr in (("centred", cen), ("trailing", tra)):
                v = np.where(inw, arr[:, k], -np.inf)
                v = np.where(np.isnan(v), -np.inf, v)
                m = v.max()
                where = np.nonzero(v == m)[0]
                i = int(where[0])
                tie = "" if len(where) == 1 else f" TIE x{len(where)}"
                if label == "centred":
                    span = common[i + 1] - common[i - 1]
                else:
                    span = common[i] - common[i - 2]
                sp = "" if span == timedelta(hours=2) else f" SPAN {span.total_seconds()/3600:.1f} h"
                edge = ""
                pos = int(np.nonzero(inw)[0].tolist().index(i))
                if pos == 0:
                    edge = " AT-WINDOW-START"
                if pos == int(inw.sum()) - 1:
                    edge = " AT-WINDOW-END"
                out.append(f"{label} {fmt(common[i])} = {m:.4f}{tie}{sp}{edge}")
                results[(b, wn, f, label)] = (common[i], m)
            # single-record maximum, for information only
            v = np.where(inw, E[:, k], -np.inf)
            i = int(np.argmax(v))
            out.append(f"[raw single record {fmt(common[i])} = {v[i]:.4f}]")
            print(f"    {f:.4f} Hz: " + " ; ".join(out))

print("\ncomparisons made (buoy, window, bin, kind of mean):", len(results))
assert len(results) == (3 * 3 + 1) * 4 * 2
