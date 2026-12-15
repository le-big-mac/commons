# lim2.py: his limits replayed on his own printed figures (nothing mended). Line 2 of the sheet.
# (1) his printed polygon points for the ratio 0.5075 (pages 245 to 247): the binding conditions and the place at each, by his formulas
# (2) for every ratio: the set of (beta, m') that keeps his tolerances, and the least and greatest longitude in it
# (3) the limits of the ratio, the western tangent, and the eccentricity along the eastern side
# Run: nice -n 15 ~/ipd/.venv/bin/python -I -B lim2.py > ../out/lim2.out
import os, sys, json
import numpy as np
H = os.path.expanduser
sys.path.insert(0, H('~/limits/src'))
from mends import formulas, TOL, EIGHT, NEPTUNE

A_U = 19.18273; PREC = 39 / 60 + 20 / 3600

def pol(c, g, b): return c[0] + c[1] * g + c[2] * b + c[3] * g * g + c[4] * b * b + c[5] * g * b

def place_v(m, g, b, Hc, Lc):
    """His formulas of pages 235 and 236, for arrays: alpha = 0.51 + 0.02 gamma; epsilon' = 252 + 18 beta; h', l'; 47 years on with the precession."""
    alpha = 0.51 + 0.02 * g; a = A_U / alpha; T = a ** 1.5; eps = 252.0 + 18.0 * b
    h = pol(Hc[0], g, b) + pol(Hc[1], g, b) / m; l = pol(Lc[0], g, b) + pol(Lc[1], g, b) / m
    e = np.hypot(h, l); w = np.degrees(np.arctan2(h, l)) % 360; Lm = eps + 360.0 * 47.0 / T + PREC; w47 = w + PREC; M = np.radians((Lm - w47) % 360); E = M.copy() if hasattr(M, 'copy') else M
    for _ in range(60): E = M + e * np.sin(E)
    v = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(np.abs(1 - e)) * np.cos(E / 2))
    return dict(v=(w47 + np.degrees(v)) % 360, r=a * (1 - e * np.cos(E)), h=h, l=l, e=e, a=a, T=T)

def left_all(F, g, b, m):
    return np.array([pol(F[i][0], g, b) + m * pol(F[i][1], g, b) for i in range(1, 34)])

BETA = np.arange(-1.6, 1.6001, 0.004); MASS = np.arange(0.30, 2.5001, 0.002); BB, MM = np.meshgrid(BETA, MASS, indexing='ij')

def region(F, Hc, Lc, g, which, emax=None):
    """The (beta, m') that keep the tolerances at this gamma. which: indices of the conditions held. Returns None if empty, else a dict."""
    ok = np.ones(BB.shape, bool)
    for i in which:
        r = pol(F[i + 1][0], g, BB) + MM * pol(F[i + 1][1], g, BB); ok &= np.abs(r) <= TOL[i] + 1e-9
        if not ok.any(): return None
    pl = place_v(MM[ok], g, BB[ok], Hc, Lc)
    if emax is not None:
        keep = pl['e'] <= emax
        if not keep.any(): return None
        pl = {k: (x[keep] if hasattr(x, '__len__') else x) for k, x in pl.items()}; b_, m_ = BB[ok][keep], MM[ok][keep]
    else: b_, m_ = BB[ok], MM[ok]
    v = pl['v']; lo, hi = v.argmin(), v.argmax()
    return dict(n=int(len(v)), vmin=float(v[lo]), vmax=float(v[hi]), at_min=(float(b_[lo]), float(m_[lo]), float(pl['e'][lo])), at_max=(float(b_[hi]), float(m_[hi]), float(pl['e'][hi])), bmin=float(b_.min()), bmax=float(b_.max()), mmin=float(m_.min()), mmax=float(m_.max()), emax=float(pl['e'].max()))

ALL32 = np.array([i for i in range(33) if i != 24])          # every condition but (25), which he excepts
GAMMAS = np.round(np.arange(-0.60, 2.4001, 0.025), 3)

def sweep(F, Hc, Lc, which, emax=None, gammas=GAMMAS):
    return {float(g): region(F, Hc, Lc, float(g), which, emax) for g in gammas}

def summary(S):
    live = [g for g in sorted(S) if S[g] is not None]
    if not live: return None
    west = min(live, key=lambda g: S[g]['vmin']); east = max(live, key=lambda g: S[g]['vmax'])
    return dict(g_lo=live[0], g_hi=live[-1], a_lo=0.51 + 0.02 * live[0], a_hi=0.51 + 0.02 * live[-1], west=S[west]['vmin'], west_g=west, west_at=S[west]['at_min'], east=S[east]['vmax'], east_g=east, east_at=S[east]['at_max'],
                v_at_lo=(S[live[0]]['vmin'], S[live[0]]['vmax']), v_at_hi=(S[live[-1]]['vmin'], S[live[-1]]['vmax']), gaps=[g for g in sorted(S) if live[0] < g < live[-1] and S[g] is None])

if __name__ == '__main__':
    F, Hc, Lc = formulas(); J = {}
    def out(s=''): print(s, flush=True)
    # ---------- (1) ----------
    PTS = {'A, (33) = +5': [(-0.200, 1.055, -0.129, 0.076, 329.2, 32.5), (-0.300, 1.015, -0.143, 0.061, 329.6, 32.5), (-0.400, 0.975, -0.159, 0.044, 330.4, 32.5), (-0.500, 0.929, -0.176, 0.025, 331.4, 32.5), (-0.526, 0.917, -0.180, 0.020, 331.7, 32.5)],
           'B, (4) = -10': [(-0.526, 0.917, -0.180, 0.020, 331.7, 32.5), (-0.526, 0.950, -0.170, 0.021, 330.5, 32.7), (-0.526, 0.984, -0.161, 0.022, 329.4, 32.9)],
           'C, (1) = -25': [(-0.526, 0.984, -0.161, 0.022, 329.4, 32.9), (-0.500, 0.990, -0.159, 0.026, 329.4, 32.9), (-0.400, 1.019, -0.148, 0.044, 329.1, 32.8), (-0.300, 1.056, -0.135, 0.060, 328.7, 32.8), (-0.200, 1.101, -0.120, 0.074, 328.3, 32.8), (-0.164, 1.121, -0.114, 0.078, 328.2, 32.8)],
           'D, (2) = +15': [(-0.164, 1.121, -0.114, 0.078, 328.2, 32.8), (-0.181, 1.088, -0.122, 0.077, 328.7, 32.7), (-0.200, 1.055, -0.129, 0.076, 329.2, 32.5)]}
    BIND = {'A': 32, 'B': 3, 'C': 0, 'D': 1}; g0 = -0.125; dv, dr, dh, dl, dc = [], [], [], [], []
    out("(1) His polygon for the ratio 0.5075 (gamma -0.125), pages 245 to 247: at each printed point, the condition that makes that side, and h', l', the longitude and the distance, by his printed formulas | he prints")
    for name, pts in PTS.items():
        i = BIND[name[0]]; target = float(name.split('= ')[1])
        for (b, m, h_, l_, v_, r_) in pts:
            c = pol(F[i + 1][0], g0, b) + m * pol(F[i + 1][1], g0, b); pl = place_v(np.array([m]), g0, np.array([b]), Hc, Lc); rest = left_all(F, g0, b, m); worst = max((abs(rest[j]) - TOL[j], j + 1) for j in ALL32)
            out(f"    {name}: beta {b:+.3f}, m' {m:.3f}: ({i + 1}) = {c:+6.2f} | h' {pl['h'][0]:+.3f} ({h_:+.3f}), l' {pl['l'][0]:+.3f} ({l_:+.3f}), longitude {pl['v'][0]:6.2f} ({v_:.1f}), distance {pl['r'][0]:.2f} ({r_:.1f}) | the condition nearest its tolerance or furthest past it: ({worst[1]}) by {worst[0]:+.2f}")
            dv.append(pl['v'][0] - v_); dr.append(pl['r'][0] - r_); dh.append(pl['h'][0] - h_); dl.append(pl['l'][0] - l_); dc.append(c - target)
    out(f"    over the {len(dv)} printed points: the binding condition misses its tolerance by at most {max(abs(x) for x in dc):.2f} seconds; h' by at most {max(abs(x) for x in dh):.4f}, l' {max(abs(x) for x in dl):.4f}; the longitude by at most {max(abs(x) for x in dv):.2f} degrees (mean {np.mean(dv):+.2f}); the distance by at most {max(abs(x) for x in dr):.2f}")
    J['points'] = dict(cond=float(max(abs(x) for x in dc)), h=float(max(abs(x) for x in dh)), l=float(max(abs(x) for x in dl)), v=float(max(abs(x) for x in dv)), v_mean=float(np.mean(dv)), r=float(max(abs(x) for x in dr)))
    for lab, which in (('his eight written conditions, (1) to (7) and (33)', EIGHT), ('every condition but (25)', ALL32)):
        R = region(F, Hc, Lc, g0, which); out(f"    the whole set at that ratio, holding {lab}: longitude from {R['vmin']:.2f} to {R['vmax']:.2f} (he: 328.2 to 331.7); beta from {R['bmin']:+.3f} to {R['bmax']:+.3f} (he: -0.526 to -0.164); m' from {R['mmin']:.3f} to {R['mmax']:.3f} (he: 0.917 to 1.121)")
        J['at_5075 ' + lab] = R
    # ---------- (2), (3) ----------
    for lab, which in (('his eight written conditions', EIGHT), ('every condition but (25)', ALL32)):
        S = sweep(F, Hc, Lc, which); Z = summary(S); out(); out(f"(2) Every ratio, holding {lab}: gamma, the ratio, the planet's mean distance | points kept | longitude least and greatest | the eccentricity at the least and at the greatest | the greatest eccentricity in the set")
        for g in sorted(S):
            if S[g] is None: continue
            R = S[g]; out(f"    gamma {g:+.3f}  ratio {0.51 + 0.02 * g:.4f}  distance {A_U / (0.51 + 0.02 * g):.2f} | {R['n']:7d} | {R['vmin']:7.2f} {R['vmax']:7.2f} | {R['at_min'][2]:.3f} {R['at_max'][2]:.3f} | {R['emax']:.3f}")
        out(f"(3) Holding {lab}: the ratio runs from {Z['a_lo']:.4f} to {Z['a_hi']:.4f} (he: 0.5062 to 0.5475), which is a mean distance from {A_U / Z['a_hi']:.2f} to {A_U / Z['a_lo']:.2f} (he: 35.04 to 37.90); the longitude at the two ends: {Z['v_at_lo'][0]:.1f} to {Z['v_at_lo'][1]:.1f} (he: 330.4) and {Z['v_at_hi'][0]:.1f} to {Z['v_at_hi'][1]:.1f} (he: 332.1); ratios inside with no point kept: {Z['gaps']}")
        out(f"    the western tangent: {Z['west']:.2f} (he: 321 'in round numbers'), at gamma {Z['west_g']:+.3f}, beta {Z['west_at'][0]:+.3f}, m' {Z['west_at'][1]:.3f}, eccentricity {Z['west_at'][2]:.3f}; the eastern: {Z['east']:.2f}, at gamma {Z['east_g']:+.3f}, beta {Z['east_at'][0]:+.3f}, m' {Z['east_at'][1]:.3f}, eccentricity {Z['east_at'][2]:.3f}")
        east = {}
        for em in (0.10, 0.11, 0.125, 1 / 7, 1 / 6, 0.2, 0.25):
            Se = sweep(F, Hc, Lc, which, emax=em); Ze = summary(Se); east[em] = (Ze['west'], Ze['east']) if Ze else None
            out(f"    with the eccentricity held to {em:.3f}: from {Ze['west']:.2f} to {Ze['east']:.2f}" if Ze else f"    with the eccentricity held to {em:.3f}: nothing kept")
        J[lab] = dict(summary=Z, east={f'{k:.4f}': v for k, v in east.items()}, rows={f'{g:+.3f}': S[g] for g in sorted(S) if S[g] is not None})
    json.dump(J, open(H('~/limits/out/lim2.json'), 'w'), indent=1)
