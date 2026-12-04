# Looks made after the sealed scoring of the other spellings (not sealed): a stricter test pair by pair, and the slopes outside the histories.
# usage: python -I after_perm.py   (needs numpy; reads ~/folio/out)
# For each scored pair: x is given a sign by lot in each gathering, 20,000 times, and the share of lots whose slope is as large in size as the real one is the pair's chance.
# Then the longest list of pairs that can be taken with no more than 1 in 20 of it false (Benjamini and Hochberg's rule on those chances).
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import folio as F, pairs as P
OUT = os.path.expanduser('~/folio/out'); ALL = [(c, a, b) for c, v in P.PAIRS.items() for a, b in v]
pages, c3, _ = F.load(OUT, ('l', 'p'), F.H3); _, cw, _ = F.load(OUT, ('l', 'p'), [(a, b) for c, a, b in ALL]); reg = [(n, s) for n, s, k, r in F.quires() if r]; G = len(reg)
def half(counts, s, lo, hi, k):
    t = np.zeros((k, 2))
    for j in range(lo, hi):
        for col in (1, 2):
            for i, (a, b) in counts.get((s + j, col), {}).items(): t[i, 0] += a; t[i, 1] += b
    return t
idx = lambda t: (t[0, 1] + t[1, 1] + t[2, 0]) / t.sum()
x = np.array([idx(half(c3, s, 6, 12, 3)) - idx(half(c3, s, 0, 6, 3)) for n, s in reg])
A1 = np.array([half(cw, s, 0, 6, len(ALL)) for n, s in reg]); A2 = np.array([half(cw, s, 6, 12, len(ALL)) for n, s in reg]); n1 = A1.sum(2); n2 = A2.sum(2)
with np.errstate(invalid='ignore', divide='ignore'): w = np.where((n1 > 0) & (n2 > 0), n1 * n2 / (n1 + n2), 0.0); d = np.where(w > 0, A2[:, :, 1] / n2 - A1[:, :, 1] / n1, 0.0)
scored = (w > 0).sum(0) >= 15
def slope(xm, dm, wm):
    """xm (lots, g) or (g,), dm and wm (g, k) -> (lots, k)"""
    xm = np.atleast_2d(xm); sw = wm.sum(0); xb = xm @ wm / sw; db = (wm * dm).sum(0) / sw
    num = xm @ (wm * dm) - xb * (wm * dm).sum(0) - (xm @ wm) * db + xb * db * sw; den = (xm ** 2) @ wm - 2 * xb * (xm @ wm) + xb ** 2 * sw
    with np.errstate(invalid='ignore', divide='ignore'): return num / den
beta = slope(x, d, w)[0]; rng = np.random.default_rng(20261204); LOTS = 20000; ge = np.zeros(len(ALL))
for t in range(20):
    s = rng.choice([-1.0, 1.0], (LOTS // 20, G)); b = slope(s * x, d, w); ge += (np.abs(b) >= np.abs(beta) - 1e-12).sum(0)
p = (ge + 1) / (LOTS + 1); ix = [i for i in range(len(ALL)) if scored[i]]; order = sorted(ix, key=lambda i: p[i]); m = len(ix)
k = max([j + 1 for j, i in enumerate(order) if p[i] <= 0.05 * (j + 1) / m] or [0]); keep = order[:k]
hist = np.array([pages_sec == 'histories' for pages_sec in [next((p_['section'] for p_ in pages.values() if p_['img'] == s + 5), '') for n, s in reg]])
bo = slope(x, d, w * (~hist)[:, None])[0]; bh = slope(x, d, w * hist[:, None])[0]
print(f'scored pairs: {m}; with a chance of 1 in 20 or less under the swapping, pair by pair: {sum(1 for i in ix if p[i] <= 0.05)}; of 1 in 100 or less: {sum(1 for i in ix if p[i] <= 0.01)}; of 1 in 1,000 or less: {sum(1 for i in ix if p[i] <= 0.001)}')
print(f'the longest list that can be taken with no more than 1 in 20 of it false: {k} pairs: ' + ', '.join(f'{ALL[i][1]}/{ALL[i][2]} ({p[i]:.4f})' for i in keep))
print('\nevery scored pair: beta; its chance under the swapping; beta in the histories alone; beta outside the histories')
for i in order: print(f'   {ALL[i][1] + "/" + ALL[i][2]:22s} {beta[i]:+.3f}  {p[i]:.4f}  {bh[i]:+.3f}  {bo[i]:+.3f}{"   in the stricter list" if i in keep else ""}')
