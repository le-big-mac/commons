# Is there a surveyors' unit in the roads of a field?  For the roads that run along one arm of a field's road cross, how evenly are they spaced, and at what distance?
#   module.py test                      self-test on made-up roads with worked answers
#   module.py look SEGS.npz             the fields of a box, one line each (a look; no churches are read)
# A field is a tenth of a degree each way, as on the earlier sheets.  For an arm that runs at bearing T (degrees east of north), every stretch within TOL degrees of T counts
# with its length at the place u = x cos T - y sin T of its middle (metres across the arm; x east, y north of the field's middle).  The evenness at a spacing S is
# A(S) = |sum of length * exp(2 pi i u / S)| / (sum of length): 1 for roads exactly S apart (or S/2, S/3 ...), near nought for roads spaced anyhow.
# T is tried from 2 degrees either side of the cross's arm in steps of 0.1 degree and S from SMIN to SMAX; the largest A, its S and its T are reported for each arm.
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.expanduser('~/orient/roads')); import score_roads as SR, roads as RD
TOL = 3.0; SMIN, SMAX = 400.0, 1200.0; BIN = 10.0; DT = 0.1; TSPAN = 2.0; POW = 2.0; NFFT = 32768
ROMAN = (700.0, 720.0)      # 20 actus of 120 feet: 710.4 m for a foot of 0.296 m; 703 to 717 m for feet of 0.293 to 0.299 m
def field_key(lat, lon): return np.floor(lat * 10).astype(np.int64) * 100000 + np.floor(lon * 10).astype(np.int64)
def corner(key):
    """the south-west corner (lat, lon in degrees) of a field: the longitude part is taken off first (it is below nought west of Greenwich)"""
    lo = key % 100000; lo = lo if lo < 50000 else lo - 100000; la = (key - lo) // 100000; return la / 10.0, lo / 10.0
def metres_per_degree(la0):
    """metres to a degree of latitude and of longitude at latitude la0, on the WGS84 ellipsoid"""
    f = math.radians(la0); e2 = 0.00669437999014; a = 6378137.0; w = math.sqrt(1 - e2 * math.sin(f) ** 2)
    return math.radians(1.0) * a * (1 - e2) / w ** 3, math.radians(1.0) * a * math.cos(f) / w
def xy(lat, lon, la0, lo0):
    mlat, mlon = metres_per_degree(la0); return (lon - lo0) * mlon, (lat - la0) * mlat
KF = np.arange(NFFT // 2 + 1) / (NFFT * BIN); KSEL = (KF >= 1.0 / SMAX) & (KF <= 1.0 / SMIN); K = KF[KSEL]       # the spatial frequencies tried (1/m): steps of 1.5 m near 710 m
INBAND = (1.0 / K >= ROMAN[0]) & (1.0 / K <= ROMAN[1])
def evenness(u, w):
    """A at every frequency of K, from places u (m) and weights w, by way of a histogram of BIN metres"""
    lo = u.min(); nb = int((u.max() - lo) / BIN) + 1
    if nb > NFFT: return np.zeros(len(K))
    h = np.bincount(((u - lo) / BIN).astype(int), weights=w, minlength=nb)
    h = h ** POW        # POW 2: a road that runs long and straight along the arm counts by the square of its length, so that many short roads do not drown a few long ones
    return np.abs(np.fft.rfft(h, NFFT))[KSEL] / h.sum()
def arm(x, y, b, L, T0):
    """the best spacing for the arm at bearing T0: (A, S, T, km of road along it, A's middle value over all S at the best T, the largest A at a spacing inside ROMAN, its S, its T)"""
    best = (0.0, 0.0, T0, 0.0, 0.0); rom = (0.0, 0.0, T0); k = K
    for T in np.arange(T0 - TSPAN, T0 + TSPAN + DT / 2, DT):
        d = np.abs((b - T + 90.0) % 180.0 - 90.0); m = d <= TOL
        if m.sum() < 20: continue
        t = math.radians(T); u = x[m] * math.cos(t) - y[m] * math.sin(t); A = evenness(u, L[m]); i = int(A.argmax())
        if A[i] > best[0]:
            S = 1.0 / k[i]
            if 0 < i < len(k) - 1:      # a parabola through the top three
                a0, a1, a2 = A[i - 1], A[i], A[i + 1]; den = a0 - 2 * a1 + a2
                if den < 0: S = 1.0 / (k[i] + 0.5 * (a0 - a2) / den * (k[1] - k[0]))
            best = (float(A[i]), float(S), float(T), float(L[m].sum()) / 1000.0, float(np.median(A)))
        j = int(np.where(INBAND, A, -1.0).argmax())
        if A[j] > rom[0]: rom = (float(A[j]), float(1.0 / k[j]), float(T))
    return best + rom
def field(x, y, b, L):
    """the cross of a field's roads and the best spacing along each arm"""
    h = np.bincount(b.astype(int) % 180, weights=L, minlength=180); R, rho, tot = SR.grain(h)     # rho: degrees north of east of the arm nearest east
    Te = (90.0 - rho) % 180.0; Tn = (Te + 90.0) % 180.0                                       # bearings of the two arms
    return R, rho, tot, arm(x, y, b, L, Te), arm(x, y, b, L, Tn)
def look(path):
    z = np.load(path); lat, lon, b, L = z['lat'], z['lon'], z['b'].astype(float), z['L'].astype(float); fk = field_key(lat, lon)
    print('field (lat lon of its south-west corner) | km of road | cross: strength, turning north of east | arm nearest east: A, spacing m, bearing, km, middle A | arm nearest north: the same')
    for f in np.unique(fk).tolist():
        m = fk == f; la0, lo0 = corner(f); la0 += 0.05; lo0 += 0.05
        if L[m].sum() < 200000: continue
        x, y = xy(lat[m], lon[m], la0, lo0); R, rho, tot, e, n = field(x, y, b[m], L[m])
        print(f'{la0 - 0.05:.1f} {lo0 - 0.05:.1f} | {tot / 1000:6.0f} | {R:.3f} {rho:+6.1f} | {e[0]:.3f} {e[1]:6.1f} {e[2]:6.1f} {e[3]:5.0f} {e[4]:.3f} | {n[0]:.3f} {n[1]:6.1f} {n[2]:6.1f} {n[3]:5.0f} {n[4]:.3f}')
def test():
    rng = np.random.default_rng(1); ok = True
    def roads_at(T, places, length=9000.0, step=30.0, jit=0.0):
        """straight roads at bearing T through the given places across the arm, cut into stretches"""
        t = math.radians(T); X, Y, B, LL = [], [], [], []
        for u0 in places:
            s = np.arange(-length / 2, length / 2, step) + step / 2; uu = u0 + rng.normal(0, jit, len(s)) if jit else np.full(len(s), u0)
            X.append(uu * math.cos(t) + s * math.sin(t)); Y.append(-uu * math.sin(t) + s * math.cos(t)); B.append(np.full(len(s), T % 180.0)); LL.append(np.full(len(s), step))
        return np.concatenate(X), np.concatenate(Y), np.concatenate(B), np.concatenate(LL)
    def both(T, S, **kw):
        a = roads_at(T, np.arange(-4500, 4501, S), **kw); c = roads_at(T + 90, np.arange(-4500, 4501, S), **kw); return [np.concatenate([p, q]) for p, q in zip(a, c)]
    # 1: a grid of 710 m turned 14.5 degrees east of north: both arms give 710 and A near 1
    x, y, b, L = both(14.5, 710.0); R, rho, tot, e, n = field(x, y, b, L)
    t1 = abs(e[1] - 710) < 3 and abs(n[1] - 710) < 3 and e[0] > 0.95 and n[0] > 0.95 and abs(rho - (-14.5)) < 1.0; ok &= t1
    print(f'1 a grid of 710 m, 14.5 degrees east of north: spacings {e[1]:.1f} and {n[1]:.1f}, A {e[0]:.2f} and {n[0]:.2f}, turning {rho:+.1f} (worked: 710, 710, 1, 1, -14.5): {"ok" if t1 else "WRONG"}')
    # 2: a grid of 565 m: found at 565, not at 710
    x, y, b, L = both(100.0, 565.0); R, rho, tot, e, n = field(x, y, b, L); t2 = abs(e[1] - 565) < 3 and abs(n[1] - 565) < 3; ok &= t2
    print(f'2 a grid of 565 m: spacings {e[1]:.1f} and {n[1]:.1f} (worked: 565): {"ok" if t2 else "WRONG"}')
    # 3: roads placed anyhow along a cross: A small
    a = roads_at(20.0, rng.uniform(-4500, 4500, 40)); c = roads_at(110.0, rng.uniform(-4500, 4500, 40)); x, y, b, L = [np.concatenate([p, q]) for p, q in zip(a, c)]; R, rho, tot, e, n = field(x, y, b, L)
    t3 = e[0] < 0.5 and n[0] < 0.5; ok &= t3
    print(f'3 forty roads placed anyhow along each arm: A {e[0]:.2f} and {n[0]:.2f} (worked: about 2/sqrt(40) = 0.3, well under 1): {"ok" if t3 else "WRONG"}')
    # 4: a grid of 710 m of which one line in three survives, each wandering 15 m, among twenty roads placed anyhow
    keep = np.arange(-4500, 4501, 710.0); keep = keep[rng.random(len(keep)) < 0.67]; a = roads_at(33.0, np.concatenate([keep, rng.uniform(-4500, 4500, 8)]), jit=15.0); c = roads_at(123.0, np.concatenate([keep, rng.uniform(-4500, 4500, 8)]), jit=15.0)
    x, y, b, L = [np.concatenate([p, q]) for p, q in zip(a, c)]; R, rho, tot, e, n = field(x, y, b, L); t4 = abs(e[1] - 710) < 12 and abs(n[1] - 710) < 12; ok &= t4
    print(f'4 a worn grid of 710 m among roads placed anyhow: spacings {e[1]:.1f} and {n[1]:.1f}, A {e[0]:.2f} and {n[0]:.2f} (worked: 710 within 12): {"ok" if t4 else "WRONG"}')
    # 5: the bearing is found when the cross is given a degree off
    x, y, b, L = both(14.5, 710.0); a5 = arm(x, y, b, L, 13.5); t5 = abs(a5[2] - 14.5) < 0.15 and abs(a5[1] - 710) < 3; ok &= t5
    print(f'5 the arm sought a degree off its true bearing: bearing {a5[2]:.1f}, spacing {a5[1]:.1f} (worked: 14.5, 710): {"ok" if t5 else "WRONG"}')
    # 6: a field's key is read back to its corner, west of Greenwich too
    for la, lo in ((45.53, 11.97), (51.04, -0.07), (43.26, -8.41), (52.0, -0.1), (40.0, 0.0)):
        got = corner(int(field_key(np.array([la]), np.array([lo]))[0])); want = (math.floor(la * 10) / 10.0, math.floor(lo * 10) / 10.0); t6 = abs(got[0] - want[0]) < 1e-9 and abs(got[1] - want[1]) < 1e-9; ok &= t6
        print(f'6 a place at {la} north, {lo} east lies in the field with corner {got[0]:.1f}, {got[1]:.1f} (worked: {want[0]:.1f}, {want[1]:.1f}): {"ok" if t6 else "WRONG"}')
    # 7: metres to a degree at 45 north (worked from the ellipsoid: 111131.7 and 78846.8)
    ml = metres_per_degree(45.0); t7 = abs(ml[0] - 111131.7) < 1.0 and abs(ml[1] - 78846.8) < 1.0; ok &= t7
    print(f'7 metres to a degree at 45 north: {ml[0]:.1f} of latitude, {ml[1]:.1f} of longitude (worked: 111131.7, 78846.8): {"ok" if t7 else "WRONG"}')
    print('ALL OK' if ok else 'SOMETHING IS WRONG')
def fields(src, out):
    """every field of a country's roads: one line each"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import segs as SG
    z = SG.read(src); lat, lon, b, L = z; fk = field_key(lat, lon); o = np.argsort(fk, kind='stable'); lat, lon, b, L, fk = lat[o], lon[o], b[o].astype(float), L[o].astype(float), fk[o]
    cut = np.flatnonzero(np.diff(fk)) + 1; st = np.concatenate([[0], cut]); en = np.concatenate([cut, [len(fk)]]); n = 0
    with open(out, 'w', encoding='utf-8') as f:
        f.write('key\tlat0\tlon0\tkm\tR\trho\teA\teS\teT\tekm\temid\teAr\teSr\teTr\tnA\tnS\tnT\tnkm\tnmid\tnAr\tnSr\tnTr\n')
        for i0, i1 in zip(st.tolist(), en.tolist()):
            key = int(fk[i0]); tot = float(L[i0:i1].sum())
            if tot < MINKM * 1000.0: continue
            la0, lo0 = corner(key); la0 += 0.05; lo0 += 0.05
            x, y = xy(lat[i0:i1], lon[i0:i1], la0, lo0); R, rho, tot, e, nn = field(x, y, b[i0:i1], L[i0:i1]); n += 1
            f.write(f'{key}\t{la0 - 0.05:.1f}\t{lo0 - 0.05:.1f}\t{tot / 1000:.1f}\t{R:.4f}\t{rho:.2f}\t' + '\t'.join(f'{v:.4f}' if j in (0, 4, 5) else f'{v:.2f}' for j, v in enumerate(e)) + '\t' + '\t'.join(f'{v:.4f}' if j in (0, 4, 5) else f'{v:.2f}' for j, v in enumerate(nn)) + '\n')
    print(f'{src}: {len(st)} fields with road, {n} with {MINKM:.0f} km or more written to {out}')
MINKM = 50.0
if __name__ == '__main__':
    if sys.argv[1] == 'test': test()
    elif sys.argv[1] == 'fields': fields(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'look': look(sys.argv[2])
