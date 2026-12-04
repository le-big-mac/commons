# Check of recount.json by another road: the same least-squares problems with the sites' indicator columns written out,
# solved by the iterative solver LSQR (no elimination of the sites by algebra), with selection and design code of its own.
# usage: check_fits.py COMPACT_NPZ NOAA_DIR RECOUNT_JSON PART [PART ...]     PART: winter, months, temperature
import sys, os, json, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import lsqr

npz, noaa, jpath = sys.argv[1:4]
parts = sys.argv[4:]
z = np.load(npz)
J = json.load(open(jpath))
loc = z['loc']; month = z['month'].astype(int); winter = z['winter'].astype(int)
snow = z['snow']; effort = z['effort']; half = z['half'].astype(int)
st_names = [str(s) for s in z['states']]
st = np.array(st_names)[z['state']]
ok = ~np.isnan(snow) & ~np.isnan(effort)
djf = (month == 12) | (month <= 2)


def onehot(v, drop=None):
    lev, inv = np.unique(v, return_inverse=True)
    M = sp.csc_matrix((np.ones(len(v)), (np.arange(len(v)), inv)), shape=(len(v), len(lev)))
    if drop is None:
        return M, list(lev)
    assert drop in lev
    keep = [j for j in range(len(lev)) if lev[j] != drop]
    return M[:, keep], [lev[j] for j in keep]


def fit(sel, y, terms, tvec=None):
    """terms: names among month, snow, effort, half, temp.  Returns (winter effects 1995..2023, snow coefs, temp coef)."""
    blocks = [onehot(loc[sel])[0]]
    W, wl = onehot(winter[sel], 1994)
    assert wl == list(range(1995, 2024))
    blocks.append(W)
    pos = {'winter': blocks[0].shape[1]}
    at = pos['winter'] + 29
    snow_levels = []
    for nm in terms:
        if nm == 'temp':
            B = sp.csc_matrix(tvec[sel].reshape(-1, 1))
        elif nm == 'month':
            B, _ = onehot(month[sel], 2)
        elif nm == 'snow':
            B, snow_levels = onehot(snow[sel], 0.0)
        elif nm == 'effort':
            B, _ = onehot(effort[sel], 8.001)
        elif nm == 'half':
            B, _ = onehot(half[sel], 4)
        pos[nm] = at; at += B.shape[1]
        blocks.append(B)
    M = sp.hstack(blocks, format='csr')
    norms = np.sqrt(np.asarray(M.multiply(M).sum(axis=0)).ravel())
    Z = (M @ sp.diags(1.0 / norms)).tocsr()
    t0 = time.time()
    res = lsqr(Z, y, atol=1e-14, btol=1e-14, conlim=1e14, iter_lim=20000)
    theta = res[0] / norms
    we = theta[pos['winter']:pos['winter'] + 29]
    sc = {('%g' % lv): float(theta[pos['snow'] + k]) for k, lv in enumerate(snow_levels)} if 'snow' in terms else {}
    tc = float(theta[pos['temp']]) if 'temp' in terms else None
    grad = np.abs(M.T @ (y - M @ theta)).max()
    return we, sc, tc, f'stop {res[1]}, {res[2]} iterations, largest |column . residual| {grad:.1e}, {time.time() - t0:.0f} s'


def compare(label, we, listed, info, extra=''):
    listed = np.array(listed)
    assert len(listed) == 30 and listed[0] == 0.0
    d = np.abs(we - listed[1:]).max()
    print(f'{label}: largest difference of a winter effect {d:.1e} {extra}; {info}', flush=True)
    return d


worst = 0.0
if 'months' in parts:
    for m in (11, 12, 1, 2):
        sel = ok & (month == m)
        assert int(sel.sum()) == J['months'][str(m)]['checklists_used']
        for bird, key in (('card', 'cardinal_M0'), ('junc', 'junco_M0')):
            y = z[bird][sel].astype(float)
            we, _, _, info = fit(sel, y, [])
            worst = max(worst, compare(f'months {m} {key}', we, J['months'][str(m)][key], info))

if 'winter' in parts:
    sel = ok & djf
    assert int(sel.sum()) == J['winter']['checklists_used']
    assert len(set(loc[sel].tolist())) == J['winter']['sites']
    share = [float(np.mean(snow[sel & (winter == w)] > 0)) for w in range(1994, 2024)]
    print('snow share: largest difference', np.abs(np.array(share) - np.array(J['winter']['snow_share'])).max())
    for bird, key in (('card', 'cardinal'), ('junc', 'junco')):
        y = z[bird][sel].astype(float)
        for model, terms in (('M0', ['month']), ('M1', ['month', 'snow']), ('M2', ['month', 'snow', 'effort', 'half'])):
            we, sc, _, info = fit(sel, y, terms)
            extra = ''
            if model == 'M2':
                js = J['winter'][key]['snow_coefficients_M2']
                assert sorted(js) == sorted(sc), (js, sc)
                ds = max(abs(js[k] - sc[k]) for k in sc)
                extra = f'(snow coefficients {ds:.1e})'
                worst = max(worst, ds)
            worst = max(worst, compare(f'winter {key} {model}', we, J['winter'][key][model], info, extra))

if 'temperature' in parts:
    T = {}
    for f in os.listdir(noaa):
        s, m = f[:-4].split('-')
        rows = [l.split(',') for l in open(os.path.join(noaa, f)).read().splitlines()[3:] if l.strip()]
        T[('US-' + s, int(m))] = {int(a[:4]): float(b) for a, b in rows}
    have = {k[0] for k in T}
    sel = ok & djf & np.isin(st, sorted(have))
    assert int(sel.sum()) == J['temperature']['checklists_used']
    tvec = np.full(len(loc), np.nan)
    for s in sorted(have):
        for m in (12, 1, 2):
            d = T[(s, m)]
            first = 1994 if m == 12 else 1995
            base = sum(d[y] for y in range(first, first + 30)) / 30.0
            for w in range(1994, 2024):
                cy = w if m == 12 else w + 1
                tvec[sel & (st == s) & (month == m) & (winter == w)] = d[cy] - base
    assert not np.isnan(tvec[sel]).any()
    y = z['card'][sel].astype(float)
    for model, terms in (('M0', ['month']), ('M2', ['month', 'snow', 'effort', 'half']),
                         ('M3', ['month', 'snow', 'effort', 'half', 'temp'])):
        we, _, tc, info = fit(sel, y, terms, tvec)
        extra = ''
        if model == 'M3':
            dt = abs(tc - J['temperature']['cardinal']['temperature_coefficient_M3'])
            extra = f'(temperature coefficient {dt:.1e})'
            worst = max(worst, dt)
        worst = max(worst, compare(f'temperature cardinal {model}', we, J['temperature']['cardinal'][model], info, extra))

print('largest difference over the parts', parts, ':', worst)
