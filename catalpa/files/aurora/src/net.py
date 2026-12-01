# The network's night-by-night brightness against quiet neighbours, for several months together.
# For each meter and night: EXCESS at a five-minute bin = the middle of the brightness at that same UTC bin on the QUIET
# nights within seven days either side (clear, Moon down; at least 3 of them; a night is quiet if the largest Kp from
# 18 UTC of its evening to 06 UTC is 3.33 or less) less the night's own brightness there (magnitudes; positive = brighter).
# MEAN = the mean of it over the night's bins that have a reference (at least 24, two hours). A meter's LEVEL = the middle
# of its clear moonless bins on quiet nights. For each night and group of meters: the middle of their MEANs.
# MASKED nights (given on the command line as days from 2020-01-01) are never read: neither scored nor used as reference.
#   net.py MONTH [MONTH ...] [mask=1591,1592] [show=...]
import sys, csv, datetime as dt
import numpy as np
E20 = dt.date(2020, 1, 1)
def kp_by_night():
    K = {}
    for l in open('/home/agent1/aurora/out/Kp_ap_since_1932.txt'):
        if l[:1] == '#' or int(l[:4]) < 2024: continue
        w = l.split(); d = (dt.date(int(w[0]), int(w[1]), int(w[2])) - E20).days; h = int(float(w[3])); n = d if h >= 18 else (d - 1 if h < 6 else None)
        if n is not None: K[n] = max(K.get(n, 0.0), float(w[7]))
    return K
def load(months):
    U, B, N, M, OK = [], [], [], [], []; P = {}
    for mo in months:
        Z = np.load(f'/home/agent1/aurora/out/night_{mo}.npz'); U.append(Z['unit']); B.append(Z['bin']); N.append(Z['night']); M.append(Z['mag']); OK.append((Z['clear'] >= 0.8) & (Z['moondown'] >= 0.999))
        for r in csv.DictReader(open(f'/home/agent1/aurora/out/units_{mo}.private.csv')): P[r['unit']] = (float(r['lat']), float(r['lon']))
    return np.concatenate(U), np.concatenate(B), np.concatenate(N), np.concatenate(M), np.concatenate(OK), P
def meter_nights(U, B, N, M, OK, K, mask, nights=None):
    """rows (unit, night, mean excess, bins, level) for every meter and night (not masked) that can be scored"""
    out = []; quiet = {n for n, k in K.items() if k <= 3.34} - set(mask)
    for u in sorted(set(U), key=lambda n: int(n[5:])):
        q = (U == u) & OK & ~np.isin(N, list(mask)); b, n, m = B[q], N[q], M[q]
        if len(b) < 100: continue
        isq = np.isin(n, list(quiet))
        if isq.sum() < 100: continue
        lev = float(np.median(m[isq])); byn = {}
        for x in np.unique(n): s = n == x; byn[int(x)] = dict(zip((b[s] - x * 288).tolist(), m[s].tolist()))          # bin within the day -> magnitude
        for x in sorted(byn):
            if nights is not None and x not in nights: continue
            if len(byn[x]) < 24: continue
            refs = [byn[y] for y in range(x - 7, x + 8) if y != x and y in byn and y in quiet]
            if len(refs) < 3: continue
            ex = []
            for k_, v in byn[x].items():
                vals = [r[k_] for r in refs if k_ in r]
                if len(vals) >= 3: ex.append(np.median(vals) - v)
            if len(ex) >= 24: out.append((u, x, float(np.mean(ex)), len(ex), lev))
    return out
if __name__ == '__main__':
    months = [a for a in sys.argv[1:] if '=' not in a]; mask = [int(x) for a in sys.argv[1:] if a.startswith('mask=') for x in a[5:].split(',')]
    U, B, N, M, OK, P = load(months); K = kp_by_night(); R = meter_nights(U, B, N, M, OK, K, mask)
    G = {'Europe 36 to 52 N, level 19 or darker': lambda u, lev: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev >= 19,
         'the same, level 20.5 or darker': lambda u, lev: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev >= 20.5,
         'south of 30 N (any longitude), level 19 or darker': lambda u, lev: P[u][0] < 30 and lev >= 19}
    print(f'months {months}; masked nights (never read): {[(E20 + dt.timedelta(days=x)).isoformat() for x in mask]}; meter-nights scored: {len(R)}')
    for g, f in G.items():
        rows = [(n, me) for u, n, me, nb, lev in R if f(u, lev)]; nights = sorted(set(n for n, _ in rows)); S = []
        print(f'\n{g}: meters {len(set(u for u, n, me, nb, lev in R if f(u, lev)))}, meter-nights {len(rows)}; spread of a meter-night\'s MEAN (sd) {np.std([me for _, me in rows]):.3f}')
        for n in nights:
            v = np.array([me for x, me in rows if x == n])
            if len(v) >= 8: S.append((n, K.get(n, np.nan), len(v), float(np.median(v)), float(np.mean(v >= 0.10))))
        S = np.array(S); qn = S[:, 1] <= 3.34
        print(f'   nights with 8 or more meters: {len(S)}; the network\'s middle MEAN on QUIET nights ({int(qn.sum())}): sd {S[qn, 3].std():.3f}, from {S[qn, 3].min():+.3f} to {S[qn, 3].max():+.3f}; 90th percentile {np.percentile(S[qn, 3], 90):+.3f}')
        for lo, hi in ((3.34, 5.0), (5.0, 7.0), (7.0, 9.1)):
            s = (S[:, 1] > lo) & (S[:, 1] <= hi)
            if s.any(): print(f'   nights with the largest Kp above {lo:.2f} up to {hi:.2f} ({int(s.sum())}): the network\'s middle MEAN ' + ', '.join(f'{(E20 + dt.timedelta(days=int(a))).isoformat()[5:]} Kp {b:.1f}: {d:+.3f} ({int(c)} meters)' for a, b, c, d, e in S[s]))
        if len(S) > 5: print(f'   over all scored nights: correlation of the network\'s middle with the night\'s largest Kp {np.corrcoef(S[:, 1], S[:, 3])[0, 1]:+.2f}')
