#!/usr/bin/env python
"""Is "the warmest day" a steady thing?
 (1) other fair ways of finding it on the same year's curves;
 (2) the years drawn again (bootstrap, the same draw of years for all
     stations, since the stations share their weather);
 (3) odd years against even years;
 (4) how flat the top of the fitted curve is;
 (5) the half-yearly wave in the two periods.
Usage: python -I steady.py OUT_DIR KL_DIR LISTING_FILE"""
import sys
import os
import math

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hotday  # noqa: E402  (my own program, in my own folder)

out, kl, listing = sys.argv[1], sys.argv[2], sys.argv[3]
W = 2 * math.pi / 365
ISLANDS = ['02115', '00619', '03631', '03032', '01963', '01759', '02201',
           '05516', '02578']
SUMMITS = ['05792', '01346', '01832', '01358', '02349', '00722']
rng = np.random.default_rng(12122026)
B = 400


def lagwrap(x):
    return (x + 182.5) % 365 - 182.5


def read_listing(path):
    st = {}
    with open(path, encoding='latin-1') as f:
        for line in f.read().split('\n')[2:]:
            p = line.split()
            if len(p) >= 8:
                st[p[0]] = (float(p[3]), float(p[4]), float(p[5]))
    return st


st = read_listing(listing)

# ---------------------------------------------------------------- read
cache = os.path.join(out, 'cache-years.npz')
if os.path.exists(cache):
    z = np.load(cache)
    stacks = {k: z[k] for k in z.files}
else:
    stacks = {}
    for name in sorted(os.listdir(kl)):
        sid = name.split('_')[2]
        data, _ = hotday.read_station(os.path.join(kl, name))
        for pname, y0, y1 in hotday.PERIODS:
            counting, curve, _ = hotday.year_curve(data, y0, y1, 0)
            if curve is None:
                continue
            S = np.full((y1 - y0 + 1, 365), np.nan)
            for y in counting:
                S[y - y0] = data[y][0]
            stacks['%s_%s' % (sid, pname)] = S
    np.savez_compressed(cache, **stacks)
ids = sorted(k[:5] for k in stacks if k.endswith('_9120'))
ids61 = sorted(k[:5] for k in stacks if k.endswith('_6190') and k[:5] in ids)
print('stations (mean, 1991-2020): %d; of them also 1961-1990: %d'
      % (len(ids), len(ids61)))
hgt = np.array([st[i][0] for i in ids])
lat = np.array([st[i][1] for i in ids])
isl = np.array([i in ISLANDS for i in ids])
smt = np.array([i in SUMMITS for i in ids])
inl = (hgt < 300) & (lat < 53.0) & ~isl
groups = [('ALL', np.ones(len(ids), bool)), ('ISLANDS', isl),
          ('SUMMITS', smt), ('INLAND LOW', inl)]
print('group sizes:', [(n, int(m.sum())) for n, m in groups])


def curve_of(S, w=None):
    """Year's curve from a stack (years x 365, nan = lacking or year not
    counting), with whole-number weights for the years."""
    have = ~np.isnan(S)
    S0 = np.where(have, S, 0.0)
    if w is None:
        w = np.ones(S.shape[0])
    num = w @ S0
    den = w @ have.astype(float)
    with np.errstate(invalid='ignore', divide='ignore'):
        return num / den


# check: my stacks give the table's figures back
tab = {}
with open(os.path.join(out, 'table.tsv')) as f:
    head = f.readline().rstrip('\n').split('\t')
    for l in f:
        p = l.rstrip('\n').split('\t')
        tab[p[0]] = dict(zip(head, p))
worst = 0.0
for i in ids:
    m = hotday.measures(hotday.fit_curve(curve_of(stacks[i + '_9120'])))
    worst = max(worst, abs(m['summer'] - float(tab[i]['summer'])),
                abs(m['winter'] - float(tab[i]['winter'])))
print('stacks against the table: greatest difference %.3f days' % worst)

# ------------------------------------------------- (1) other fair ways
days = np.arange(365)
GRID = np.arange(0, 365, 0.01)


def harm_design(t, n):
    cols = [np.ones_like(t, dtype=float)]
    for k in range(1, n + 1):
        cols += [np.cos(k * W * t), np.sin(k * W * t)]
    return np.column_stack(cols)


def harm_ext(curve, n):
    coef, *_ = np.linalg.lstsq(harm_design(days.astype(float), n), curve,
                               rcond=None)
    f = harm_design(GRID, n) @ coef
    return GRID[np.argmax(f)], GRID[np.argmin(f)]


def runmean(curve, width):
    half = width // 2
    ext = np.concatenate([curve[-half:], curve, curve[:half]])
    return np.convolve(ext, np.ones(width) / width, mode='valid')


def parab(y, k):
    """Top of the parabola through the three points about index k (round
    the year)."""
    a, b, c = y[(k - 1) % 365], y[k], y[(k + 1) % 365]
    den = a - 2 * b + c
    return k + (0.5 * (a - c) / den if den != 0 else 0.0)


def run_ext(curve, width):
    r = runmean(curve, width)
    return (parab(r, int(np.argmax(r))) % 365,
            parab(r, int(np.argmin(r))) % 365)


ways = [('one wave (yearly wave only)', lambda c: harm_ext(c, 1)),
        ('two waves (the table\'s way)', lambda c: harm_ext(c, 2)),
        ('three waves', lambda c: harm_ext(c, 3)),
        ('four waves', lambda c: harm_ext(c, 4)),
        ('running mean of 15 days', lambda c: run_ext(c, 15)),
        ('running mean of 31 days', lambda c: run_ext(c, 31)),
        ('running mean of 61 days', lambda c: run_ext(c, 61)),
        ('middle of warmest/coldest 91 days', lambda c: run_ext(c, 91)),
        ('the raw curve\'s own top/bottom day',
         lambda c: (float(np.argmax(c)), float(np.argmin(c))))]
curves = {i: curve_of(stacks[i + '_9120']) for i in ids}
res = {}
for name, fn in ways:
    s, w = [], []
    for i in ids:
        hi, lo = fn(curves[i])
        s.append(lagwrap(hi - 171))
        w.append(lagwrap(lo - 354))
    res[name] = (np.array(s), np.array(w))
base_s, base_w = res['two waves (the table\'s way)']
print('\n(1) OTHER WAYS on the same curves (mean, 1991-2020): medians of the '
      'lag in days')
print('    %-36s %s' % ('', '   '.join('%-10s' % g for g, _ in groups))
      + '   least..greatest (ALL)   rank corr. with the table\'s way')


def rankcorr(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return np.corrcoef(ra, rb)[0, 1]


for which, label in ((0, 'SUMMER'), (1, 'WINTER')):
    print('  ' + label)
    for name, _ in ways:
        x = res[name][which]
        base = (base_s, base_w)[which]
        print('    %-36s %s   %6.1f..%6.1f          %.2f'
              % (name, '   '.join('%-10.2f' % np.median(x[m])
                                  for _, m in groups),
                 x.min(), x.max(), rankcorr(x, base)))
print('  how many distinct days does each way give over the 230 stations '
      '(summer; rounded to the whole day):')
for name, _ in ways:
    x = np.round(res[name][0]).astype(int)
    vals, cnt = np.unique(x, return_counts=True)
    top = np.argsort(cnt)[::-1][:3]
    print('    %-36s %3d distinct; commonest: %s'
          % (name, len(vals), ', '.join('lag %d at %d stations'
                                        % (vals[k], cnt[k]) for k in top)))
# largest summer lag by each way
print('  the station with the greatest summer lag, by each way:')
for name, _ in ways:
    x = res[name][0]
    k = int(np.argmax(x))
    print('    %-36s %s (%.1f)' % (name, ids[k], x[k]))

# ---------------------------------------------- (4) how flat is the top
flat01, flat05 = [], []
for i in ids:
    coef = hotday.fit_curve(curves[i])
    f = hotday.curve_value(coef, GRID)
    flat01.append((f >= f.max() - 0.1).sum() * 0.01)
    flat05.append((f >= f.max() - 0.5).sum() * 0.01)
print('\n(4) FLAT TOP: the fitted curve stays within 0.1 degree of its top '
      'for %.1f days (median; least %.1f, greatest %.1f), within 0.5 degree '
      'for %.1f days (median)'
      % (np.median(flat01), min(flat01), max(flat01), np.median(flat05)))

# ------------------------------------------------ (3) odd against even
d_s, d_w, d_o = [], [], []
for i in ids:
    S = stacks[i + '_9120']
    odd = np.array([(1991 + k) % 2 == 1 for k in range(30)], float)
    a = hotday.measures(hotday.fit_curve(curve_of(S, odd)))
    b = hotday.measures(hotday.fit_curve(curve_of(S, 1 - odd)))
    d_s.append(a['summer'] - b['summer'])
    d_w.append(a['winter'] - b['winter'])
    d_o.append(a['onewave'] - b['onewave'])
d_s, d_w, d_o = map(np.array, (d_s, d_w, d_o))
print('\n(3) ODD YEARS LESS EVEN YEARS of 1991-2020 (the table\'s way, each '
      'half 15 years or fewer):')
for nm, d in (('summer lag', d_s), ('winter lag', d_w), ('one-wave lag', d_o)):
    print('    %-13s median %6.2f  least %6.2f  greatest %6.2f  (above nought '
          'at %d of %d)' % (nm, np.median(d), d.min(), d.max(), (d > 0).sum(),
                            len(d)))

# -------------------------------------------- (2) the years drawn again
X = hotday.design(days)
PINV = np.linalg.pinv(X)            # 5 x 365
G = np.arange(0, 365, 0.1)
BG = hotday.design(G)               # 3650 x 5


def ext_many(coefs, sign):
    f = (coefs @ BG.T) * sign
    t = G[np.argmax(f, axis=1)].copy()
    c = coefs.T                      # 5 x B
    for _ in range(6):
        d1 = (W * (-c[1] * np.sin(W * t) + c[2] * np.cos(W * t))
              + 2 * W * (-c[3] * np.sin(2 * W * t) + c[4] * np.cos(2 * W * t)))
        d2 = (-W ** 2 * (c[1] * np.cos(W * t) + c[2] * np.sin(W * t))
              - 4 * W ** 2 * (c[3] * np.cos(2 * W * t)
                              + c[4] * np.sin(2 * W * t)))
        step = np.where(d2 != 0, d1 / np.where(d2 != 0, d2, 1), 0.0)
        step = np.clip(step, -0.2, 0.2)
        t = t - step
    return t % 365


def boot(period, idlist):
    """Returns arrays (B x stations) of summer, winter, onewave lags.
    Row 0 is the real sample (every year once)."""
    Wt = rng.multinomial(30, np.ones(30) / 30, size=B).astype(float)
    Wt[0] = 1.0
    S_, W_, O_ = [], [], []
    for i in idlist:
        S = stacks['%s_%s' % (i, period)]
        have = ~np.isnan(S)
        S0 = np.where(have, S, 0.0)
        num = Wt @ S0
        den = Wt @ have.astype(float)
        full = num[0] / den[0]
        with np.errstate(invalid='ignore', divide='ignore'):
            cv = num / den
        bad = ~np.isfinite(cv)
        if bad.any():
            cv[bad] = np.broadcast_to(full, cv.shape)[bad]
        coefs = cv @ PINV.T
        S_.append(lagwrap(ext_many(coefs, +1) - 171))
        W_.append(lagwrap(ext_many(coefs, -1) - 354))
        O_.append(lagwrap(np.arctan2(coefs[:, 2], coefs[:, 1]) / W % 365
                          - 171))
    return np.array(S_).T, np.array(W_).T, np.array(O_).T


def spread(x):
    return ('real %6.2f; drawn again: sd %.2f, 2.5%%..97.5%%: %6.2f..%6.2f'
            % (x[0], x[1:].std(), np.percentile(x[1:], 2.5),
               np.percentile(x[1:], 97.5)))


bs, bw, bo = boot('9120', ids)
print('\n(2) THE YEARS DRAWN AGAIN, %d times (thirty years drawn with '
      'replacement from 1991-2020, the same draw for all stations)' % (B - 1))
print('  one station\'s figure: sd over the draws, median over stations: '
      'summer %.2f, winter %.2f, one-wave %.2f days'
      % (np.median(bs[1:].std(axis=0)), np.median(bw[1:].std(axis=0)),
         np.median(bo[1:].std(axis=0))))
for nm, arr in (('summer', bs), ('winter', bw), ('onewave', bo)):
    print('  ' + nm)
    med = {}
    for g, m in groups:
        med[g] = np.median(arr[:, m], axis=1)
        print('    median of %-11s %s' % (g, spread(med[g])))
    for g in ('ISLANDS', 'SUMMITS'):
        print('    %-11s less INLAND LOW  %s' % (g, spread(med[g]
                                                        - med['INLAND LOW'])))
d = np.median(bw, axis=1) - np.median(bs, axis=1)
print('  median winter lag less median summer lag (ALL): ' + spread(d))
for g, m in groups[1:]:
    d = np.median(bw[:, m], axis=1) - np.median(bs[:, m], axis=1)
    print('  the same, %-11s: %s' % (g, spread(d)))
d = np.median(bs, axis=1) - np.median(bo, axis=1)
print('  median summer lag less median one-wave lag (ALL): ' + spread(d))
top = np.argmax(bs, axis=1)
vals, cnt = np.unique(top[1:], return_counts=True)
print('  the station with the greatest summer lag in the draws: '
      + ', '.join('%s %d times' % (ids[v], c) for v, c in zip(vals, cnt)))

# the two periods
in61 = np.array([i in ids61 for i in ids])
bs61, bw61, bo61 = boot('6190', ids61)
print('\n  1991-2020 LESS 1961-1990, the %d stations in both (the two periods '
      'drawn separately)' % len(ids61))
for nm, a, b in (('summer', bs[:, in61], bs61), ('winter', bw[:, in61], bw61),
                 ('onewave', bo[:, in61], bo61)):
    d = np.median(a - b, axis=1)
    print('    median shift of %-8s %s; below nought in %d of %d draws'
          % (nm, spread(d), (d[1:] < 0).sum(), B - 1))
    print('       stations with the later date now, real: %d of %d; in the '
          'draws: median %d, 2.5%%..97.5%%: %d..%d'
          % (((a - b)[0] > 0).sum(), len(ids61),
             np.median(((a - b)[1:] > 0).sum(axis=1)),
             np.percentile(((a - b)[1:] > 0).sum(axis=1), 2.5),
             np.percentile(((a - b)[1:] > 0).sum(axis=1), 97.5)))

# ------------------------------------- (5) the half-yearly wave, 2 periods
ph, am = {}, {}
for p, lst in (('9120', ids), ('6190', ids61)):
    for i in lst:
        coef = hotday.fit_curve(curve_of(stacks['%s_%s' % (i, p)]))
        am[(i, p)] = math.hypot(coef[3], coef[4])
        ph[(i, p)] = (math.atan2(coef[4], coef[3]) / (2 * W)) % 182.5
print('\n(5) THE HALF-YEARLY WAVE (it alone makes the warmest day differ from '
      'the yearly wave\'s crest)')
for p, lst in (('9120', ids), ('6190', ids61)):
    a = np.array([am[(i, p)] for i in lst])
    c = np.array([ph[(i, p)] for i in lst])
    # circular mean of the crest day (period 182.5)
    ang = c / 182.5 * 2 * math.pi
    cm = (math.atan2(np.sin(ang).mean(), np.cos(ang).mean())
          / (2 * math.pi) * 182.5) % 182.5
    R = math.hypot(np.sin(ang).mean(), np.cos(ang).mean())
    print('    %s: size median %.3f degrees; its crests fall on day %.1f and '
          'day %.1f of the year (circular mean over %d stations; '
          'concentration %.2f, 1 = all alike)'
          % (p, np.median(a), cm, cm + 182.5, len(lst), R))
dd = np.array([((ph[(i, '9120')] - ph[(i, '6190')] + 91.25) % 182.5) - 91.25
               for i in ids61])
print('    crest of the half-yearly wave, 1991-2020 less 1961-1990: median '
      '%.1f days, quartiles %.1f %.1f, least %.1f, greatest %.1f (a quarter '
      'turn is 45.6 days)'
      % (np.median(dd), np.percentile(dd, 25), np.percentile(dd, 75),
         dd.min(), dd.max()))
