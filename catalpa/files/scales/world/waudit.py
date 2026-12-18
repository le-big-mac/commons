#!/usr/bin/env python3
"""waudit.py: is there another Leipzig in the world's archive?  A check of scale on the old records of GHCN-Monthly version 4 (unadjusted, "qcu"), monthly mean
temperatures.  The measure is the one of ~/scales and ~/monthly: for a pair of stations and a stretch of ten years (1701 to 1710, ...) with 84 or more months that
both have, the spread of the one's monthly means over the other's (mostly the size of the year's swing); each pair's ratio over that pair's usual ratio (the middle
one of its stretches; three or more); a station's figure for a stretch is the middle one over its partners (three or more).  Here the partners are the stations
within 1,500 km, and only stations with a real yearly swing are looked at (the spread of their twelve long-term monthly means 3 degrees or more).
A value with any quality flag of the archive is left out.  Stations: every one with 84 or more months in a stretch that begins 1871 or earlier ("old stations").
   waudit.py check     made-up stations with planted faults (reads nothing real)
   waudit.py count     how many stations, old stations, stretches and partners there are (no figure of the check is printed)
   waudit.py pilot     the measure's own noise on the stretches from 1951 on, which the lines of the sheet do not speak of
   waudit.py real      the check; the lines of the sheet"""
import os, sys, tarfile, math
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
import numpy as np
H = os.path.expanduser; D = H('~/world/'); TAR = D + 'data/ghcn/ghcnm.tavg.latest.qcu.tar.gz'; CACHE = D + 'data/cache.npz'
Y0, Y1 = 1701, 2020; NS = (Y1 - Y0 + 1) // 10; NM = NS * 120; MINM, MINPART, RKM, MINSWING = 84, 3, 1500.0, 3.0; BAND = (0.92, 1.08); OLD = (1871 - Y0) // 10      # the last stretch that counts as old: 1871 to 1880
sname = lambda k: '%d to %d' % (Y0 + 10 * k, Y0 + 10 * k + 9)
def read_archive():
    """two passes through the .dat inside the tar (nothing is unpacked): which stations are old; then all their months"""
    t = tarfile.open(TAR); dat = [m for m in t.getmembers() if m.name.endswith('.dat')][0]; inv = [m for m in t.getmembers() if m.name.endswith('.inv')][0]
    meta = {}
    for line in t.extractfile(inv).read().decode('latin-1').split('\n'):
        if len(line) >= 38: meta[line[0:11]] = (float(line[12:20]), float(line[21:30]), float(line[31:37]), line[38:68].strip())
    def rows():
        f = t.extractfile(dat)
        for raw in f:
            line = raw.decode('latin-1')
            if len(line) < 115 or line[15:19] != 'TAVG': continue
            yield line
    cnt = {}; nrow = 0; nflag = 0
    for line in rows():
        nrow += 1; y = int(line[11:15])
        if not Y0 <= y <= 1880: continue
        n = 0
        for m in range(12):
            v = line[19 + 8 * m:24 + 8 * m]; q = line[25 + 8 * m]
            if v != '-9999' and q == ' ': n += 1
        if n: c = cnt.setdefault(line[0:11], np.zeros(OLD + 1, int)); c[(y - Y0) // 10] += n
    old = sorted(i for i, c in cnt.items() if (c >= MINM).any() and i in meta); ix = {i: k for k, i in enumerate(old)}; T = np.full((len(old), NM), np.nan, np.float32)
    t = tarfile.open(TAR)
    for line in rows():
        i = line[0:11]
        if i not in ix: continue
        y = int(line[11:15])
        if not Y0 <= y <= Y1: continue
        base = (y - Y0) * 12; a = ix[i]
        for m in range(12):
            v = line[19 + 8 * m:24 + 8 * m]; q = line[25 + 8 * m]
            if v != '-9999':
                if q == ' ': T[a, base + m] = int(v) / 100.0
                else: nflag += 1
    return old, np.array([meta[i][:3] for i in old]), [meta[i][3] for i in old], T, nrow, len(cnt), nflag
def load():
    if os.path.exists(CACHE):
        z = np.load(CACHE, allow_pickle=False); return list(z['ids']), z['pos'], list(z['names']), z['T'], int(z['nrow']), int(z['nany']), int(z['nflag'])
    ids, pos, names, T, nrow, nany, nflag = read_archive(); np.savez_compressed(CACHE, ids=np.array(ids), pos=pos, names=np.array(names), T=T, nrow=nrow, nany=nany, nflag=nflag); return ids, pos, names, T, nrow, nany, nflag
def kmat(pos):
    la = np.radians(pos[:, 0]); lo = np.radians(pos[:, 1]); x = np.cos(la) * np.cos(lo); y = np.cos(la) * np.sin(lo); z = np.sin(la); P = np.stack([x, y, z], 1)
    return 6371.0 * np.arccos(np.clip(P @ P.T, -1, 1))
def swing(T):
    """the spread of a station's twelve long-term monthly means"""
    X = T.reshape(T.shape[0], -1, 12)
    with np.errstate(all='ignore'): return np.nanstd(np.nanmean(X, axis=1), axis=1)
def audit(T, pos, use=None, stretches=None, rkm=RKM):
    """returns fig (stations x stretches), npart, and the list per (station, stretch) of (partner, ratio over usual)"""
    n = T.shape[0]; X = T.reshape(n, NS, 120).astype(np.float64); ok = ~np.isnan(X); X0 = np.where(ok, X, 0.0); cnt = ok.sum(2); KM = kmat(pos); use = np.ones(n, bool) if use is None else use
    rels = {}
    for a in range(n):
        if not use[a]: continue
        nb = np.where((KM[a] <= rkm) & use & (np.arange(n) > a))[0]
        if not len(nb): continue
        ka = cnt[a] >= MINM
        for b in nb:
            if (ka & (cnt[b] >= MINM)).sum() < 3: continue
            m = ok[a] & ok[b]; c = m.sum(1); good = c >= MINM
            if good.sum() < 3: continue
            g = np.where(good)[0]; mm = m[g]; cc = c[g].astype(float); xa = X0[a][g] * mm; xb = X0[b][g] * mm
            va = (xa * xa).sum(1) / cc - (xa.sum(1) / cc) ** 2; vb = (xb * xb).sum(1) / cc - (xb.sum(1) / cc) ** 2
            if (vb <= 0).any() or (va <= 0).any(): continue
            r = np.sqrt(va / vb); ra = r / np.median(r); rb = (1.0 / r) / np.median(1.0 / r)      # each direction over its own usual ratio
            for j, k in enumerate(g):
                if stretches is not None and not stretches[k]: continue
                rels.setdefault((a, int(k)), []).append((int(b), float(ra[j]))); rels.setdefault((int(b), int(k)), []).append((a, float(rb[j])))
    fig = np.full((n, NS), np.nan); npart = np.zeros((n, NS), int)
    for (a, k), L in rels.items():
        npart[a, k] = len(L)
        if len(L) >= MINPART: fig[a, k] = np.median([v for b, v in L])
    return fig, npart, rels
def made_up(seed=5, n=40):
    rng = np.random.default_rng(seed); pos = np.stack([rng.uniform(45, 55, n), rng.uniform(5, 25, n), np.zeros(n)], 1); mo = np.arange(NM) % 12; yr = Y0 + np.arange(NM) // 12; common = rng.normal(0, 1.8, NM); T = np.full((n, NM), np.nan, np.float32)
    for s in range(n):
        y0 = [1781, 1821, 1831, 1851, 1851, 1851, 1861, 1871][s % 8]; amp = rng.uniform(8, 11); mean = rng.uniform(6, 10); t = mean - amp * np.cos(2 * np.pi * (mo - 0.5) / 12) + common * rng.uniform(0.85, 1.15) + rng.normal(0, 0.5, NM); T[s, yr >= y0] = t[yr >= y0]
    return pos, T, yr
def check():
    pos, T, yr = made_up(); T[3, yr < 1864] *= 0.8; T[12, (yr >= 1851) & (yr <= 1880)] *= 1.25; T[20] += 1.5      # four fifths before 1864 (begins 1851); a record "converted" that needed no converting; a record 1.5 degrees high all its life
    fig, npart, rels = audit(T, pos); lo, hi = BAND; m = sorted((a, Y0 + 10 * k, round(float(fig[a, k]), 2)) for a in range(T.shape[0]) for k in range(NS) if not np.isnan(fig[a, k]) and not lo <= fig[a, k] <= hi)
    assert [(a, y) for a, y, v in m] == [(3, 1851), (12, 1851), (12, 1861), (12, 1871)], m
    assert 0.76 <= m[0][2] <= 0.84 and all(1.2 <= v <= 1.3 for a, y, v in m[1:]), m
    # the pair's two directions are each the inverse of the other, each over its own usual
    a, k = 3, (1851 - Y0) // 10; b, v = rels[(a, k)][0]; w = [x for c, x in rels[(b, k)] if c == a][0]; assert abs(v * w - 1) < 0.05, (v, w)
    pos0, T0, _ = made_up(); f0, _, _ = audit(T0, pos0); assert not np.any((f0 < lo) | (f0 > hi)), 'a mark where nothing is planted'
    # distance: a station 3,000 km away has no partners
    pos2 = pos.copy(); pos2[5] = (20.0, 80.0, 0.0); f2, n2, _ = audit(T, pos2); assert n2[5].sum() == 0 and np.isnan(f2[5]).all()
    assert abs(kmat(np.array([[0.0, 0.0, 0], [0.0, 90.0, 0]]))[0, 1] - 6371.0 * math.pi / 2) < 1
    print('CHECK PASSED: a planted four fifths and a planted one and a quarter are marked in their whole stretches and nothing else is; a record 1.5 degrees high is not; a station beyond 1,500 km has no partners; nothing is marked where nothing is planted')
def count():
    ids, pos, names, T, nrow, nany, nflag = load(); sw = swing(T); use = sw >= MINSWING; X = T.reshape(len(ids), NS, 120); cnt = (~np.isnan(X)).sum(2); KM = kmat(pos)
    print('waudit.py count: %d rows of monthly means in the archive; %d stations have a month before 1881; %d of them have 84 months or more in a stretch beginning 1871 or earlier ("old stations"); values left out for a quality flag at those: %d' % (nrow, nany, len(ids), nflag))
    print('   of the %d old stations, %d have a yearly swing of %.0f degrees or more (the spread of their twelve long-term monthly means) and are looked at' % (len(ids), int(use.sum()), MINSWING))
    for k in range(NS):
        n = int(((cnt[:, k] >= MINM) & use).sum())
        if n and k <= OLD + 1: print('   %s: old stations with %d months or more: %d' % (sname(k), MINM, n))
    cc = {}
    for i, u in zip(ids, use):
        if u: cc[i[:2]] = cc.get(i[:2], 0) + 1
    print('   by the two letters of the station code (country), those looked at: ' + ', '.join('%s %d' % (c, n) for c, n in sorted(cc.items(), key=lambda x: -x[1])))
    nb = [(int(((KM[a] <= RKM) & use).sum()) - 1) for a in range(len(ids)) if use[a]]; print('   old stations within %d km of an old station: the middle count %d; none at all for %d stations; fewer than three for %d' % (RKM, int(np.median(nb)), sum(1 for x in nb if x == 0), sum(1 for x in nb if x < 3)))
def pilot():
    ids, pos, names, T, nrow, nany, nflag = load(); use = swing(T) >= MINSWING; st = np.zeros(NS, bool); st[(1951 - Y0) // 10:] = True; fig, npart, rels = audit(T, pos, use=use, stretches=st); v = fig[~np.isnan(fig)]; lo, hi = BAND
    print('waudit.py pilot: the stretches from 1951 on (old stations only, as partners too): %d station-stretches with a figure; within %.2f to %.2f: %d (%.1f in 100); within 0.95 to 1.05: %d; at 0.86 or less: %d; at 1.16 or more: %d; the lowest %.2f, the highest %.2f' % (len(v), lo, hi, int(((v >= lo) & (v <= hi)).sum()), 100 * ((v >= lo) & (v <= hi)).mean(), int(((v >= 0.95) & (v <= 1.05)).sum()), int((v <= 0.86).sum()), int((v >= 1.16).sum()), v.min(), v.max()))
def real():
    import hashlib
    assert hashlib.sha256(open(D + 'sheet/sheet.md', 'rb').read()).hexdigest() == open(D + 'sheet/SHEET-SHA256').read().split()[0], 'the sheet is not the one fingerprinted'
    ids, pos, names, T, nrow, nany, nflag = load(); use = swing(T) >= MINSWING; fig, npart, rels = audit(T, pos, use=use); np.save(D + 'out/fig.npy', fig); np.save(D + 'out/npart.npy', npart); lo, hi = BAND
    oldf = [(a, k, float(fig[a, k])) for a in range(len(ids)) for k in range(OLD + 1) if not np.isnan(fig[a, k])]; v = np.array([x[2] for x in oldf])
    print('waudit.py real: %d old stations looked at; station-stretches beginning 1871 or earlier with a figure: %d; within %.2f to %.2f: %d (%.1f in 100); within 0.95 to 1.05: %d' % (int(use.sum()), len(v), lo, hi, int(((v >= lo) & (v <= hi)).sum()), 100 * ((v >= lo) & (v <= hi)).mean(), int(((v >= 0.95) & (v <= 1.05)).sum())))
    low = sorted([x for x in oldf if x[2] <= 0.86], key=lambda x: (ids[x[0]], x[1])); high = sorted([x for x in oldf if x[2] >= 1.16], key=lambda x: (ids[x[0]], x[1]))
    print('AT 0.86 OR LESS (%d station-stretches at %d stations):' % (len(low), len(set(x[0] for x in low))))
    for a, k, f in low: print('   %s %-30s %7.2f %8.2f  %s: %.2f (against %d others)' % (ids[a], names[a], pos[a][0], pos[a][1], sname(k), f, npart[a, k]))
    print('AT 1.16 OR MORE (%d station-stretches at %d stations):' % (len(high), len(set(x[0] for x in high))))
    for a, k, f in high: print('   %s %-30s %7.2f %8.2f  %s: %.2f (against %d others)' % (ids[a], names[a], pos[a][0], pos[a][1], sname(k), f, npart[a, k]))
    mid = [x for x in oldf if (0.86 < x[2] < lo) or (hi < x[2] < 1.16)]; print('BETWEEN (outside the band and not so far): %d station-stretches at %d stations' % (len(mid), len(set(x[0] for x in mid))))
    lz = [a for a in range(len(ids)) if 'LEIPZIG' in names[a].upper()]
    print('W1 (0.60): the archive has a Leipzig among its old stations: %d (%s): %s' % (len(lz), '; '.join('%s %s, first month %d' % (ids[a], names[a], Y0 + int(np.where(~np.isnan(T[a]))[0].min()) // 12) for a in lz), 'HELD' if lz else 'FAILED'))
    nl = [x for x in low if x[0] not in lz]; print('W2 (0.75): a station other than Leipzig with a figure of 0.86 or less in a stretch beginning 1871 or earlier: %d: %s' % (len(nl), 'HELD' if nl else 'FAILED'))
    print('W3 (0.90): a station with a figure of 1.16 or more in such a stretch: %d: %s' % (len(high), 'HELD' if high else 'FAILED'))
    share = 100 * ((v >= lo) & (v <= hi)).mean(); print('W4 (0.65): 95 in 100 or more of the figures of such stretches lie within the band: %.1f: %s' % (share, 'HELD' if share >= 95 else 'FAILED'))
    na = [x for x in low if ids[x[0]][:2] in ('US', 'CA')]; print('W5 (0.70): no station of the United States or Canada has 0.86 or less in such a stretch: %d: %s' % (len(na), 'HELD' if not na else 'FAILED'))
    two = sorted(set(a for a, k, f in nl if sum(1 for b, q, g in nl if b == a) >= 2)); print('W6 (0.30): a station other than Leipzig with 0.86 or less in TWO or more such stretches: %d (%s): %s' % (len(two), '; '.join('%s %s' % (ids[a], names[a]) for a in two), 'HELD' if two else 'FAILED'))
    twoh = sorted(set(a for a, k, f in high if sum(1 for b, q, g in high if b == a) >= 2)); print('W7 (0.25): a station with 1.16 or more in TWO or more such stretches: %d (%s): %s' % (len(twoh), '; '.join('%s %s' % (ids[a], names[a]) for a in twoh), 'HELD' if twoh else 'FAILED'))
if __name__ == '__main__':
    {'check': check, 'count': count, 'pilot': pilot, 'real': real}[sys.argv[1]]()
