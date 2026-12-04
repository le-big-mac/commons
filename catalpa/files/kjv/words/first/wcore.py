# The machinery of the study of rendering choices: the markers' states verse by verse in each version, the boundaries between books with their windows, and the test of one marker at one boundary.
import os, sys, csv, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
BOOKS = common.BOOKS; WIN, MIN, NPERM, PCLEAR, SEED = 1500, 700, 999, 0.01, 20261204
H, FORM = common.hebrew(); VS = common.verses(H); IDX = {k: i for i, k in enumerate(VS)}; NV = len(VS)
BOOK = np.array([BOOKS.index(k[0]) for k in VS]); CH = np.cumsum(np.r_[0, [(VS[i][0], VS[i][1]) != (VS[i - 1][0], VS[i - 1][1]) for i in range(1, NV)]])          # a running number for the chapter of each verse
START = [int(np.searchsorted(BOOK, b)) for b in range(len(BOOKS))] + [NV]
CO = [common.COMPANY(b) for b in BOOKS]; CSTART = {c: START[CO.index(c)] for c in 'WCO'}; CEND = {c: START[len(CO) - CO[::-1].index(c)] for c in 'WCO'}
MARKS = list(csv.DictReader(open(os.path.dirname(os.path.abspath(__file__)) + '/out/markers.tsv'), delimiter='\t'))
UV = collections.defaultdict(list)
for i, k in enumerate(VS):
    for u in set(H[k]): UV[u].append(i)
UIDX = [np.array(UV[m['unit']]) for m in MARKS]
def states(name):
    """for each marker, the state of each of its unit's verses in this version: 0 the verse has x and not y, 1 y and not x, 2 neither or both (or the version lacks the verse)"""
    E = common.english2(name); out = []
    for m, u in zip(MARKS, UIDX):
        x, y = m['x'], m['y']; s = np.full(len(u), 2)
        for j, i in enumerate(u):
            w = E.get(VS[i])
            if w is not None:
                hx, hy = x in w, y in w
                if hx != hy: s[j] = 0 if hx else 1
        out.append(s)
    return out
def boundaries(win=None, mn=None):
    win = WIN if win is None else win; mn = MIN if mn is None else mn
    """every boundary between two books with 700 verses or more on each side inside the two books' own companies; a side is the 1,500 verses next to the boundary, or as many as the company's portion has"""
    out = []
    for i in range(len(BOOKS) - 1):
        cut = START[i + 1]; lo = max(cut - win, CSTART[CO[i]]); hi = min(cut + win, CEND[CO[i + 1]])
        if cut - lo >= mn and hi - cut >= mn: out.append(dict(after=BOOKS[i], before=BOOKS[i + 1], lo=lo, cut=cut, hi=hi, kind='line ' + CO[i] + CO[i + 1] if CO[i] != CO[i + 1] else 'inside ' + CO[i]))
    return out
def test(j, bd, T, C1, C2, rng):
    """marker j at boundary bd: target states T, and the states of two older versions C1, C2 to hold equal (None, None for no holding).
    Returns None if the marker is not scored there, else (difference of the share of x, first side less second, weighed over the cells; p by shuffling whole chapters between the sides; n first side; n second side; share first; share second)"""
    u = UIDX[j]; a, b = np.searchsorted(u, bd['lo']), np.searchsorted(u, bd['hi']); ix = u[a:b]; t = T[j][a:b]; el = t < 2
    if el.sum() < 2 * 20: return None
    ix, t = ix[el], t[el]; cell = (3 * C1[j][a:b][el] + C2[j][a:b][el]) if C1 is not None else np.zeros(len(ix), int)
    chs, inv = np.unique(CH[ix], return_inverse=True); first = np.zeros(len(chs), bool); first[inv[ix < bd['cut']]] = True
    Nn = np.zeros((len(chs), 9)); X = np.zeros((len(chs), 9)); np.add.at(Nn, (inv, cell), 1); np.add.at(X, (inv, cell), t == 0); Nt, Xt = Nn.sum(0), X.sum(0)
    def stat(S):
        n1 = S @ Nn; x1 = S @ X; n2 = Nt - n1; x2 = Xt - x1; use = (n1 > 0) & (n2 > 0); w = Nt * use
        with np.errstate(divide='ignore', invalid='ignore'): d = np.where(use, x1 / np.where(n1 > 0, n1, 1) - x2 / np.where(n2 > 0, n2, 1), 0.0); tot = w.sum(-1); D = np.where(tot > 0, (w * d).sum(-1) / np.where(tot > 0, tot, 1), 0.0)
        return D, (n1 * use).sum(-1), (n2 * use).sum(-1), (x1 * use).sum(-1), (x2 * use).sum(-1)
    D, n1, n2, x1, x2 = stat(first.astype(float)[None, :]); D, n1, n2, x1, x2 = float(D[0]), float(n1[0]), float(n2[0]), float(x1[0]), float(x2[0])
    if n1 < 20 or n2 < 20 or x1 + x2 < 5 or (n1 + n2) - (x1 + x2) < 5: return None
    k = int(first.sum()); S = np.zeros((NPERM, len(chs)))
    for r in range(NPERM): S[r, rng.permutation(len(chs))[:k]] = 1.0
    Dp = stat(S)[0]; p = (1 + int((np.abs(Dp) >= abs(D) - 1e-12).sum())) / (NPERM + 1)
    return D, p, int(n1), int(n2), x1 / n1, x2 / n2
def table(T, C1, C2, seed=SEED):
    """every marker at every boundary: {boundary index: [(marker index, D, p, n1, n2, share1, share2) for the markers scored there]}"""
    rng = np.random.default_rng(seed); out = {}
    for bi, bd in enumerate(boundaries()):
        rows = []
        for j in range(len(MARKS)):
            r = test(j, bd, T, C1, C2, rng)
            if r is not None: rows.append((j,) + r)
        out[bi] = rows
    return out
def show(tab, title):
    print(title); print(f'   {"boundary":14s} {"kind":9s} {"verses":>11s}  scored  clear   rate')
    for bi, bd in enumerate(boundaries()):
        rows = tab[bi]; nc = sum(1 for r in rows if r[2] <= PCLEAR)
        print(f'   {bd["after"] + " | " + bd["before"]:14s} {bd["kind"]:9s} {bd["cut"] - bd["lo"]:5d} {bd["hi"] - bd["cut"]:5d}   {len(rows):4d}   {nc:4d}   {nc / max(len(rows), 1):.3f}')
def counts(tab): return {bi: sum(1 for r in rows if r[2] <= PCLEAR) for bi, rows in tab.items()}

def pooled(bd, T, C1, C2, rng, nperm=NPERM, detail=False, only=None):
    """All markers together at one boundary.  For each marker, D is the difference of the share of x (first side less second), weighed over the cells of the two older versions' states that
    have verses on both sides, each cell with the weight n1 n2 / (n1 + n2) of its eligible verses on the two sides; the marker's weight I is the sum of its cells' weights.
    A marker takes part if it has 20 eligible verses or more in the two sides together.  Q is the sum of I D^2 over the markers, divided by K, the number of markers with I above nought
    (for a marker that takes no notice of the side, I D^2 comes to about the same on average whatever I is).  The same is reckoned for nperm shuffles of whole chapters between the
    sides (one shuffle serves all markers; each shuffle has its own K).
    Returns: K; E = (Q - mean of the shuffles' Q) K / sum of I, the mean square step that is beyond chance (its square root, if above nought, is a step in shares);
    p = the share of shuffles with Q as large; Q over the shuffles' mean."""
    lo, cut, hi = bd['lo'], bd['cut'], bd['hi']; chs = np.unique(CH[lo:hi]); pos = {c: i for i, c in enumerate(chs)}; first = np.zeros(len(chs)); first[[pos[c] for c in np.unique(CH[lo:cut])]] = 1.0
    k = int(first.sum()); S = np.zeros((nperm + 1, len(chs))); S[0] = first
    for r in range(1, nperm + 1): S[r, rng.permutation(len(chs))[:k]] = 1.0
    Tsum = np.zeros(nperm + 1); Isum = np.zeros(nperm + 1); Ksum = np.zeros(nperm + 1); per = []
    for j in range(len(MARKS)):
        if only is not None and not only[j]: continue
        u = UIDX[j]; a, b = np.searchsorted(u, lo), np.searchsorted(u, hi); ix = u[a:b]; t = T[j][a:b]; el = t < 2
        if el.sum() < 20: continue
        ix, t = ix[el], t[el]; cell = (3 * C1[j][a:b][el] + C2[j][a:b][el]) if C1 is not None else np.zeros(len(ix), int); row = np.array([pos[c] for c in CH[ix]])
        Nn = np.zeros((len(chs), 9)); X = np.zeros((len(chs), 9)); np.add.at(Nn, (row, cell), 1); np.add.at(X, (row, cell), t == 0); Nt, Xt = Nn.sum(0), X.sum(0)
        n1 = S @ Nn; x1 = S @ X; n2 = Nt - n1; x2 = Xt - x1; use = (n1 > 0) & (n2 > 0); wt = np.where(use, n1 * n2 / np.where(n1 + n2 > 0, n1 + n2, 1), 0.0)          # a cell's weight: n1 n2 / (n1 + n2)
        with np.errstate(divide='ignore', invalid='ignore'): d = np.where(use, x1 / np.where(n1 > 0, n1, 1) - x2 / np.where(n2 > 0, n2, 1), 0.0)
        tot = wt.sum(1); D = np.where(tot > 0, (wt * d).sum(1) / np.where(tot > 0, tot, 1), 0.0); m1 = (n1 * use).sum(1); m2 = (n2 * use).sum(1)
        I = tot; Tsum += I * D * D; Isum += I; Ksum += tot > 0
        if detail and tot[0] > 0: per.append((j, float(D[0]), float(I[0]), int(m1[0]), int(m2[0]), float((x1 * use).sum(1)[0] / m1[0]), float((x2 * use).sum(1)[0] / m2[0]), float((np.abs(D[1:]) >= abs(D[0]) - 1e-12).mean())))
    if Ksum[0] == 0: return dict(used=0, E=float('nan'), p=float('nan'), ratio=float('nan'), per=per)
    Q = Tsum / np.where(Ksum > 0, Ksum, 1); mu = Q[1:].mean(); E = (Q[0] - mu) * Ksum[0] / Isum[0]; p = (1 + int((Q[1:] >= Q[0] - 1e-12).sum())) / (nperm + 1)
    return dict(used=int(Ksum[0]), E=float(E), p=p, ratio=float(Q[0] / mu) if mu > 0 else float('nan'), per=per)
def pooled_table(T, C1, C2, seed=SEED, detail=False, win=None, mn=None, only=None):
    rng = np.random.default_rng(seed); return [pooled(bd, T, C1, C2, rng, detail=detail, only=only) for bd in boundaries(win, mn)]
def show_pooled(tab, title, win=None, mn=None):
    print(title); print(f'   {"boundary":14s} {"kind":9s} {"verses":>11s}  markers   step   times chance      p')
    for bd, r in zip(boundaries(win, mn), tab):
        step = np.sign(r['E']) * np.sqrt(abs(r['E'])); print(f'   {bd["after"] + " | " + bd["before"]:14s} {bd["kind"]:9s} {bd["cut"] - bd["lo"]:5d} {bd["hi"] - bd["cut"]:5d}   {r["used"]:5d}   {step:+.3f}   {r["ratio"]:8.2f}     {r["p"]:.3f}')
