#!/usr/bin/env python3
# Are the two heaps more than chance? The nineteen declination errors (printed less true, seconds; from the locked score-real.out), cut at the
# place that parts them best into two groups: the share of their whole spread (sum of squares about the mean) that lies between the two groups.
# The same for nineteen figures drawn from one Gaussian heap, 200,000 times; and for the widest gap between neighbours, in units of the spread.
import re, os, numpy as np
t = open(os.path.expanduser('~/ceres/out/score-real.out')).read(); t = t[t.index('the rows against the truth'):]; e = []
for l in t.split('\n'):
    m = re.match(r'\s+(1801-\d\d-\d\d)\s+([-+]\d+\.\d)(x?)\s+([-+]\d+\.\d)(x?)', l)
    if m and not m.group(5): e.append(float(m.group(4)))
    if len(e) == 19: break
e = np.array(e); assert len(e) == 19
def best(v):
    s = np.sort(v, axis=-1); n = s.shape[-1]; tot = ((s - s.mean(-1, keepdims=True)) ** 2).sum(-1); out = np.zeros(s.shape[:-1]); cut = np.zeros(s.shape[:-1], int)
    for k in range(2, n - 1):          # at least two in each group
        a, b = s[..., :k], s[..., k:]; bet = k * (a.mean(-1) - s.mean(-1)) ** 2 + (n - k) * (b.mean(-1) - s.mean(-1)) ** 2; r = bet / tot; cut = np.where(r > out, k, cut); out = np.maximum(out, r)
    return out, cut
def gap(v): s = np.sort(v, axis=-1); return np.diff(s, axis=-1).max(-1) / s.std(-1, ddof=1)
r0, k0 = best(e[None, :]); g0 = gap(e[None, :]); s = np.sort(e)
print(f'the nineteen figures: {" ".join(f"{x:+.1f}" for x in s)}')
print(f'best cut: the {int(k0[0])} lowest and the {19 - int(k0[0])} highest; the share of the spread between the two groups {r0[0]:.3f}; the widest gap between neighbours {np.diff(s).max():.1f} sec, {g0[0]:.2f} times the spread')
rng = np.random.default_rng(3); Z = rng.standard_normal((200000, 19)); r, _ = best(Z); g = gap(Z)
print(f'nineteen figures from one Gaussian heap, 200,000 times: the share between the best two groups is {np.median(r):.3f} in the middle and {r0[0]:.3f} or more in {(r >= r0[0]).mean() * 100:.1f} in 100; the widest gap is {g0[0]:.2f} times the spread or more in {(g >= g0[0]).mean() * 100:.1f} in 100')
# and with the heaps in RUNS of nights: how often do the best two groups of a chance set of nineteen fall into so few runs in time as these (the high nights here form 2 runs)?
order = np.argsort(np.argsort(e)); high = e >= 4.0; runs0 = int(np.sum(np.diff(high.astype(int)) != 0))
def runs(v):
    s = np.sort(v, axis=-1); _, cut = best(v); thr = np.take_along_axis(s, cut[:, None], axis=-1); h = v >= thr; return (np.diff(h.astype(int), axis=-1) != 0).sum(-1)
rr = runs(Z); print(f'the high nights change state {runs0} times along the nineteen nights; chance sets cut the same way change state {np.median(rr):.0f} times in the middle, and {runs0} times or fewer in {(rr <= runs0).mean() * 100:.1f} in 100; a share of {r0[0]:.3f} or more AND so few changes: {((r >= r0[0]) & (rr <= runs0)).mean() * 100:.2f} in 100')
