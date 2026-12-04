# Which other spellings go with the two hands?  For each pair of spellings, how its share moves between the two halves of a gathering as the share of "doe, goe, here" moves.
# usage: python -I score_more.py [OUT dir with lines.tsv and pages.tsv, default ~/folio/out]      (needs numpy)
# For a regular gathering g: x = (share of doe, goe, here in pages 7 to 12) less (the same in pages 1 to 6), from Hinman's three words.
# For a pair of spellings with tokens in both halves of g: d = (share of the second form in pages 7 to 12) less (the same in pages 1 to 6); weight n1*n2/(n1+n2).
# beta = the slope of d on x over the gatherings, by weighted least squares with an intercept (the intercept takes whatever differs between first and second halves as such).
# beta +1: the second form goes wholly with the doe-goe-here hand; -1: wholly with the do-go-heere hand; 0: it takes no notice.
import sys, os, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import folio as F, pairs as P
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/folio/out'); SEED = 20261204; NB = 1000; NLOTS = 100; NBL = 300; MING = 15
ALL = [(c, a, b) for c, v in P.PAIRS.items() for a, b in v] + [('kin', a, b) for a, b in P.KIN] + [('kin2', a, b) for a, b in P.KIN2]
forms = [f for c, a, b in ALL for f in (a, b)]; assert len(forms) == len(set(forms)), 'a form stands in two pairs'
pages, c3, _ = F.load(OUT, ('l', 'p'), F.H3); _, cw, n_lines = F.load(OUT, ('l', 'p'), [(a, b) for c, a, b in ALL])
reg = [(n, s) for n, s, k, r in F.quires() if r]; G = len(reg)
def half(counts, s, lo, hi, npairs):
    t = np.zeros((npairs, 2))
    for k in range(lo, hi):
        for col in (1, 2):
            for i, (a, b) in counts.get((s + k, col), {}).items(): t[i, 0] += a; t[i, 1] += b
    return t
H3h = [(half(c3, s, 0, 6, 3), half(c3, s, 6, 12, 3)) for n, s in reg]
idx = lambda t: (t[0, 1] + t[1, 1] + t[2, 0]) / t.sum()
x = np.array([idx(b) - idx(a) for a, b in H3h]); assert all(a.sum() >= 5 and b.sum() >= 5 for a, b in H3h)
Wh = [(half(cw, s, 0, 6, len(ALL)), half(cw, s, 6, 12, len(ALL))) for n, s in reg]
n1 = np.array([a.sum(1) for a, b in Wh]); n2 = np.array([b.sum(1) for a, b in Wh])            # gatherings x pairs
with np.errstate(invalid='ignore', divide='ignore'):
    p1 = np.array([a[:, 1] for a, b in Wh]) / n1; p2 = np.array([b[:, 1] for a, b in Wh]) / n2; w = np.where((n1 > 0) & (n2 > 0), n1 * n2 / (n1 + n2), 0.0)
d = np.where(w > 0, p2 - p1, 0.0)
def slope(xv, dm, wm):
    """weighted slopes with an intercept; xv: (g,), dm and wm: (g, k) -> (k,)"""
    sw = wm.sum(0); sw = np.where(sw > 0, sw, np.nan); xb = (wm * xv[:, None]).sum(0) / sw; db = (wm * dm).sum(0) / sw
    num = (wm * (xv[:, None] - xb) * (dm - db)).sum(0); den = (wm * (xv[:, None] - xb) ** 2).sum(0)
    with np.errstate(invalid='ignore', divide='ignore'): return num / den
def ranges(xv, dm, wm, nb, rng):
    out = np.empty((nb, dm.shape[1]))
    for t in range(nb):
        g = rng.integers(0, G, G); out[t] = slope(xv[g], dm[g], wm[g])
    return np.nanpercentile(out, 2.5, axis=0), np.nanpercentile(out, 97.5, axis=0)
beta = slope(x, d, w); lo, hi = ranges(x, d, w, NB, np.random.default_rng(SEED)); ng = (w > 0).sum(0); scored = ng >= MING
clear = scored & ((lo > 0) | (hi < 0))
# the classes, pooled: one slope for all the pairs of a class
def class_slope(xv, cols):
    X = np.repeat(xv[:, None], len(cols), 1).ravel(); return slope(X, d[:, cols].ravel()[:, None], w[:, cols].ravel()[:, None])[0]
def class_range(cols, rng):
    out = []
    for t in range(NB):
        g = rng.integers(0, G, G); X = np.repeat(x[g][:, None], len(cols), 1).ravel(); out.append(slope(X, d[g][:, cols].ravel()[:, None], w[g][:, cols].ravel()[:, None])[0])
    return np.nanpercentile(out, 2.5), np.nanpercentile(out, 97.5)
# halves swapped by lot: how many pairs stand clear when the gatherings' x is given a sign by lot
rng = np.random.default_rng(SEED + 1); lots = []
real = [i for i, (c, a, b) in enumerate(ALL) if c not in ('kin', 'kin2') and scored[i]]
for t in range(NLOTS):
    xs = x * rng.choice([-1.0, 1.0], G); l2, h2 = ranges(xs, d[:, real], w[:, real], NBL, rng); lots.append(int(((l2 > 0) | (h2 < 0)).sum()))
print(f'{n_lines} lines; {G} regular gatherings; x (the second half\'s share of doe, goe, here less the first half\'s): {np.sum(np.abs(x) >= 0.5)} gatherings at 0.5 or more either way, mean {x.mean():+.3f}')
print(f'pairs: {len(ALL)} with the four kin; scored (tokens in both halves of {MING} gatherings or more): {int(scored.sum())}; too thin: ' + ', '.join(f'{a}/{b}' for i, (c, a, b) in enumerate(ALL) if not scored[i]))
print('\nthe pairs, class by class: tokens of each form; gatherings with tokens in both halves; beta (range); * where the range stands clear of nought')
for c in list(P.PAIRS) + ['kin', 'kin2']:
    print(f'  {c}: {P.CLASS_NAME.get(c, "kin of Hinman\'s here/heere and do/doe (checks of the instrument)" if c == "kin" else "kin of he/hee and she/shee (reported; left out of the counts)")}')
    for i, (cc, a, b) in enumerate(ALL):
        if cc == c: print(f'     {a + "/" + b:22s} {int(n1[:, i].sum() + n2[:, i].sum() - (np.array([q[1][i, 1] for q in Wh]).sum() + np.array([q[0][i, 1] for q in Wh]).sum())):5d} {int(np.array([q[1][i, 1] for q in Wh]).sum() + np.array([q[0][i, 1] for q in Wh]).sum()):5d}  {int(ng[i]):3d}  ' + (f'{beta[i]:+.3f} ({lo[i]:+.3f} to {hi[i]:+.3f}){" *" if clear[i] else ""}' if scored[i] else 'too thin'))
print('\nthe classes, pooled (one slope for all the pairs of a class, scored or not)'); CL = {}
for c in P.PAIRS:
    cols = [i for i, (cc, a, b) in enumerate(ALL) if cc == c]; b_ = class_slope(x, cols); l_, h_ = class_range(cols, np.random.default_rng(SEED + 2)); CL[c] = (b_, l_, h_); print(f'  {c:6s} {P.CLASS_NAME[c]:52s} {b_:+.3f} ({l_:+.3f} to {h_:+.3f}){" *" if l_ > 0 or h_ < 0 else ""}   pairs standing clear: {sum(1 for i in cols if clear[i] and beta[i] > 0)} above nought, {sum(1 for i in cols if clear[i] and beta[i] < 0)} below, of {sum(1 for i in cols if scored[i])} scored')
nclear = int(clear[real].sum()); big = [i for i in real if min(n1[:, i].sum() + n2[:, i].sum() - (np.array([q[1][i, 1] for q in Wh]).sum() + np.array([q[0][i, 1] for q in Wh]).sum()), np.array([q[1][i, 1] for q in Wh]).sum() + np.array([q[0][i, 1] for q in Wh]).sum()) >= 100]
print(f'\npairs outside the kin that are scored: {len(real)}; standing clear: {nclear}: ' + ', '.join(f'{ALL[i][1]}/{ALL[i][2]} {beta[i]:+.2f}' for i in sorted(real, key=lambda i: -abs(beta[i])) if clear[i]))
print(f'with the halves swapped by lot ({NLOTS} lots, {NBL} draws each): pairs standing clear, mean {np.mean(lots):.1f}, most {max(lots)}; lots with {nclear} or more: {sum(1 for v in lots if v >= nclear)}')
bigc = [i for i in big if clear[i]]; top = max(bigc, key=lambda i: abs(beta[i])) if bigc else None
print(f'pairs with both forms 100 times or more in the regular gatherings: {len(big)}; standing clear: {len(bigc)}; the largest beta in size among those: ' + (f'{ALL[top][1]}/{ALL[top][2]} {beta[top]:+.3f}' if top is not None else 'none'))
# the same on the gatherings that lie wholly in one play (the copy cannot change inside them)
play_of = {p['img']: p['play'] for p in pages.values()}; sec_of = {p['img']: p['section'] for p in pages.values()}
oneplay = np.array([len(set(play_of.get(s + k) for k in range(12) if play_of.get(s + k))) == 1 for n, s in reg]); cl = [i for i in real if clear[i]]
g1 = np.flatnonzero(oneplay); x1 = x[g1]; d1 = d[g1]; w1 = w[g1]; beta1 = slope(x1, d1, w1); rng1 = np.random.default_rng(SEED + 3); o1 = np.empty((NB, d.shape[1]))
for t in range(NB):
    g = rng1.integers(0, len(g1), len(g1)); o1[t] = slope(x1[g], d1[g], w1[g])
with np.errstate(all='ignore'): lo1 = np.nanpercentile(o1, 2.5, axis=0); hi1 = np.nanpercentile(o1, 97.5, axis=0)
sc1 = (w1 > 0).sum(0) >= MING; clear1 = sc1 & ((lo1 > 0) | (hi1 < 0)) & (np.sign(beta1) == np.sign(beta)); both = sum(1 for i in cl if clear1[i])
print(f'gatherings wholly in one play, by the files: {int(oneplay.sum())} of {G}; of the {len(cl)} pairs that stand clear, those that also stand clear with the same sign on these gatherings alone: {both}')
hist = np.array([sec_of.get(s + 5) == 'histories' for n, s in reg]); betaH = slope(x, d, w * hist[:, None])
_, cv, _ = F.load(OUT, ('l',), [(a, b) for c, a, b in ALL]); Vh = [(half(cv, s, 0, 6, len(ALL)), half(cv, s, 6, 12, len(ALL))) for n, s in reg]
v1 = np.array([a.sum(1) for a, b in Vh]); v2 = np.array([b.sum(1) for a, b in Vh])
with np.errstate(invalid='ignore', divide='ignore'): dv = np.where((v1 > 0) & (v2 > 0), np.array([b[:, 1] for a, b in Vh]) / v2 - np.array([a[:, 1] for a, b in Vh]) / v1, 0.0); wv = np.where((v1 > 0) & (v2 > 0), v1 * v2 / (v1 + v2), 0.0)
betaV = slope(x, dv, wv)
print('the pairs that stand clear, largest first: beta (range); on the one-play gatherings alone (range); on the histories alone; in verse lines alone')
for i in sorted(cl, key=lambda i: -abs(beta[i])): print(f'     {ALL[i][1] + "/" + ALL[i][2]:22s} {beta[i]:+.3f} ({lo[i]:+.3f} to {hi[i]:+.3f});  {beta1[i]:+.3f} ({lo1[i]:+.3f} to {hi1[i]:+.3f}){" *" if clear1[i] else ""};  {betaH[i]:+.3f};  {betaV[i]:+.3f}')
pos = sum(1 for i in cl if beta[i] > 0); print(f'of the pairs that stand clear, beta above nought (the second form with the doe-goe-here hand): {pos}; below: {len(cl) - pos}')
for c in ('kin', 'kin2'):
    for i, (cc, a, b) in enumerate(ALL):
        if cc == c: print(f'   {c}: {a}/{b} ' + (f'{beta[i]:+.3f} ({lo[i]:+.3f} to {hi[i]:+.3f}); gatherings {int(ng[i])}' if scored[i] else f'too thin (gatherings {int(ng[i])})'))
ix = {f'{a}/{b}': i for i, (c, a, b) in enumerate(ALL)}
def V(name, ok, text): print(f'{name}: {"HELD" if ok else "FAILED"}  ({text})')
f3 = lambda i: f'{beta[i]:+.3f} ({lo[i]:+.3f} to {hi[i]:+.3f}); gatherings {int(ng[i])}' if scored[i] else 'too thin'
print('\nthe lines, as worded'); k = ix["here's/heere's"]
V('R1', bool(scored[k] and hi[k] < 0), f"here's/heere's {f3(k)}")
V('R2', nclear >= 2 * np.mean(lots), f'{nclear} pairs stand clear; with the halves swapped by lot {np.mean(lots):.1f} on average')
V('R3', nclear >= 20, f'{nclear} pairs stand clear')
for name, key in (('R4', "has/ha's"), ('R5', 'beene/bin'), ('R6', 'yong/young')): V(name, bool(clear[ix[key]]), f'{key} {f3(ix[key])}')
V('R7', abs(CL['e'][0]) < 0.10, f'he, me, be, she, we pooled {CL["e"][0]:+.3f} ({CL["e"][1]:+.3f} to {CL["e"][2]:+.3f})' + ('; undecided: a limit of 0.10 lies inside the range' if (CL['e'][1] < -0.10 < CL['e'][2] or CL['e'][1] < 0.10 < CL['e'][2]) else ''))
V('R8', CL['y'][1] > 0 or CL['y'][2] < 0, f'-ie for -y pooled {CL["y"][0]:+.3f} ({CL["y"][1]:+.3f} to {CL["y"][2]:+.3f})')
V('R9', CL['ll'][1] <= 0 <= CL['ll'][2], f'will, shall, well pooled {CL["ll"][0]:+.3f} ({CL["ll"][1]:+.3f} to {CL["ll"][2]:+.3f})')
V('R10', CL['e2'][1] <= 0 <= CL['e2'][2], f'a final e on other words pooled {CL["e2"][0]:+.3f} ({CL["e2"][1]:+.3f} to {CL["e2"][2]:+.3f})')
V('R11', top is not None and abs(beta[top]) >= 0.4, f'the largest in size among the pairs with both forms 100 times or more that stand clear: ' + (f'{ALL[top][1]}/{ALL[top][2]} {f3(top)}' if top is not None else 'none'))
V('R12', pos > len(cl) - pos, f'of the {len(cl)} pairs that stand clear, {pos} have beta above nought and {len(cl) - pos} below')
V('R13', len(cl) > 0 and both >= 0.5 * len(cl), f'of the {len(cl)} pairs that stand clear, {both} also stand clear with the same sign on the {int(oneplay.sum())} gatherings wholly in one play')
