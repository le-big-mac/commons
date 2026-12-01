# What do distant meters do TOGETHER within one night? For each night and each meter of the group: its EXCESS series
# (net.py's: the quiet nights' middle at the same UTC bin less the night's own brightness) less the meter's own mean
# over that night, so that a meter's level that night (haze, dust, a thin veil) is taken off and only its changes
# through the night are left. The network's PROFILE is the middle over meters of those changes, bin by bin (bins with
# 8 meters or more), smoothed over 15 minutes. SWING = the profile's largest value less its smallest.
# Weather does not rise and fall at one clock time over a thousand kilometres; an aurora does.
# MASKED nights are never read.   common.py MONTH [MONTH ...] [mask=...] [night=DAY to print one night's profile]
import sys, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import net
def series(U, B, N, M, OK, K, mask, keep):
    """per meter and night: (bins within the day, excess) for meters that pass keep(unit, level)"""
    out = {}; quiet = {n for n, k in K.items() if k <= 3.34} - set(mask)
    for u in sorted(set(U), key=lambda n: int(n[5:])):
        q = (U == u) & OK & ~np.isin(N, list(mask)); b, n, m = B[q], N[q], M[q]
        if len(b) < 100: continue
        isq = np.isin(n, list(quiet))
        if isq.sum() < 100 or not keep(u, float(np.median(m[isq]))): continue
        byn = {}
        for x in np.unique(n): s = n == x; byn[int(x)] = dict(zip((b[s] - x * 288).tolist(), m[s].tolist()))
        for x in byn:
            if len(byn[x]) < 24: continue
            refs = [byn[y] for y in range(x - 7, x + 8) if y != x and y in byn and y in quiet]
            if len(refs) < 3: continue
            kb, ex = [], []
            for k_, v in sorted(byn[x].items()):
                vals = [r[k_] for r in refs if k_ in r]
                if len(vals) >= 3: kb.append(k_); ex.append(np.median(vals) - v)
            if len(ex) >= 24: out[(u, x)] = (np.array(kb), np.array(ex))
    return out
def profile(S, night, least=8):
    rows = [(kb, ex - ex.mean()) for (u, x), (kb, ex) in S.items() if x == night]
    if len(rows) < least: return None
    allb = np.unique(np.concatenate([kb for kb, _ in rows])); P = []
    for b in allb:
        v = [ex[kb == b][0] for kb, ex in rows if (kb == b).any()]
        if len(v) >= least: P.append((b, np.median(v), len(v)))
    if len(P) < 12: return None
    P = np.array(P); sm = np.array([P[(P[:, 0] >= b - 1) & (P[:, 0] <= b + 1), 1].mean() for b in P[:, 0]]); return P[:, 0], sm, P[:, 2], len(rows)
if __name__ == '__main__':
    months = [a for a in sys.argv[1:] if '=' not in a]; mask = [int(x) for a in sys.argv[1:] if a.startswith('mask=') for x in a[5:].split(',')]; show = [int(a[6:]) for a in sys.argv[1:] if a.startswith('night=')]
    U, B, N, M, OK, P = net.load(months); K = net.kp_by_night()
    S = series(U, B, N, M, OK, K, mask, lambda u, lev: 36 <= P[u][0] < 52 and -12 <= P[u][1] <= 25 and lev >= 19)
    print(f'months {months}; masked (never read): {[(net.E20 + dt.timedelta(days=x)).isoformat() for x in mask]}; Europe 36 to 52 N, level 19 or darker: {len(set(u for u, x in S))} meters, {len(S)} meter-nights')
    res = []
    for n in sorted(set(x for u, x in S)):
        pr = profile(S, n)
        if pr is None: continue
        b, sm, cnt, nm = pr; res.append((n, K.get(n, np.nan), nm, sm.max() - sm.min(), sm.std(), len(b) * 5 / 60.0))
        if n in show: print(f'   profile of {(net.E20 + dt.timedelta(days=n)).isoformat()} (UTC hour: change in magnitudes, + brighter): ' + ' '.join(f'{(x * 5 / 60.0) % 24:05.2f}:{y:+.3f}' for x, y in list(zip(b, sm))[::3]))
    res = np.array(res); q = res[:, 1] <= 3.34
    print(f'nights with a profile: {len(res)} ({int(q.sum())} quiet). SWING on quiet nights: middle {np.median(res[q, 3]):.3f}, 90th percentile {np.percentile(res[q, 3], 90):.3f}, largest {res[q, 3].max():.3f}; on the other nights: ' + ', '.join(f'{(net.E20 + dt.timedelta(days=int(a))).isoformat()[5:]} Kp {k:.1f}: {w:.3f}' for a, k, nm, w, sd, hrs in res[~q]))
    print('   the five largest SWINGs of all scored nights: ' + ', '.join(f'{(net.E20 + dt.timedelta(days=int(a))).isoformat()[5:]} Kp {k:.1f}: {w:.3f} ({int(nm)} meters, {hrs:.1f} h)' for a, k, nm, w, sd, hrs in res[np.argsort(-res[:, 3])][:5]))
