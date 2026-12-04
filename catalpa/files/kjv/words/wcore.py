# The machinery of the study of rendering choices: the markers' states verse by verse in each version, the boundaries between books with their sides, and two measures of how far
# a target version's choices change across a boundary when two older versions are held equal.
# (Rewritten after the checker's design read, check-kjv-5.md: each marker's squared difference is divided by its own variance; a side never reaches across the older line at
#  2 Chronicles | Ezra; a second, plainer measure asks which older Bible the target goes with.)
import os, sys, csv, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import common
BOOKS = common.BOOKS; NPERM, SEED = 999, 20261204
SCALES = {'wide': (2600, 1300), 'near': (1500, 700)}          # a side is up to so many verses next to the boundary; so many are asked
H, FORM = common.hebrew(); VS = common.verses(H); NV = len(VS)
BOOK = np.array([BOOKS.index(k[0]) for k in VS]); CH = np.cumsum(np.r_[0, [(VS[i][0], VS[i][1]) != (VS[i - 1][0], VS[i - 1][1]) for i in range(1, NV)]])          # a running number for the chapter of each verse
START = [int(np.searchsorted(BOOK, b)) for b in range(len(BOOKS))] + [NV]
# the portions that a side must stay inside: a company's books, with Cambridge's cut at the older line between Tyndale's part of Matthew's Bible and Coverdale's
PORTION = ['W'] * 12 + ['C1'] * 2 + ['C2'] * 8 + ['O'] * 17; assert len(PORTION) == len(BOOKS) and BOOKS[12] == '1Chr' and BOOKS[14] == 'Ezra' and BOOKS[22] == 'Isa'
PSTART = {p: START[PORTION.index(p)] for p in ('W', 'C1', 'C2', 'O')}; PEND = {p: START[len(PORTION) - PORTION[::-1].index(p)] for p in ('W', 'C1', 'C2', 'O')}
KIND = {('W', 'C1'): 'line WC', ('C1', 'C2'): 'older line', ('C2', 'O'): 'line CO'}
UV = collections.defaultdict(list)
for i, k in enumerate(VS):
    for u in set(H[k]): UV[u].append(i)
class Markers:
    def __init__(self, path):
        self.M = list(csv.DictReader(open(path), delimiter='\t')); self.U = [np.array(UV[m['unit']]) for m in self.M]; self.unseen = [m['seen'] == '0' for m in self.M]
    def __len__(self): return len(self.M)
    def states(self, name):
        """for each marker, the state of each of its unit's verses in this version: 0 the verse has x and not y, 1 y and not x, 2 neither or both (or the version lacks the verse)"""
        E = common.english2(name); out = []
        for m, u in zip(self.M, self.U):
            x, y = m['x'], m['y']; s = np.full(len(u), 2)
            for j, i in enumerate(u):
                w = E.get(VS[i])
                if w is not None and (x in w) != (y in w): s[j] = 0 if x in w else 1
            out.append(s)
        return out
def boundaries(scale):
    """every boundary between two books with enough verses on each side; a side is the verses next to the boundary inside the book's own portion"""
    win, mn = SCALES[scale]; out = []
    for i in range(len(BOOKS) - 1):
        cut = START[i + 1]; p1, p2 = PORTION[i], PORTION[i + 1]; lo = max(cut - win, PSTART[p1]); hi = min(cut + win, PEND[p2])
        if cut - lo >= mn and hi - cut >= mn: out.append(dict(after=BOOKS[i], before=BOOKS[i + 1], lo=lo, cut=cut, hi=hi, kind=KIND.get((p1, p2), 'inside ' + p1[0])))
    return out
def shuffles(bd, rng, nperm=NPERM):
    """row 0 is the true split of the boundary's chapters (1 first side, 0 second); the other rows are shuffles of whole chapters between the sides"""
    chs = np.unique(CH[bd['lo']:bd['hi']]); pos = {c: i for i, c in enumerate(chs)}; first = np.zeros(len(chs)); first[[pos[c] for c in np.unique(CH[bd['lo']:bd['cut']])]] = 1.0
    k = int(first.sum()); S = np.zeros((nperm + 1, len(chs))); S[0] = first
    for r in range(1, nperm + 1): S[r, rng.permutation(len(chs))[:k]] = 1.0
    return S, pos
def pooled(bd, ms, T, C1, C2, rng, only=None, detail=False):
    """The marker measure at one boundary.  For each marker the unit's verses on the two sides with the target's state 0 or 1 are sorted into the nine cells of the two held versions'
    states (one cell if nothing is held).  In a cell with N verses, X of them with x, n1 on the first side with x1 of them x: s = x1 - n1 X / N, and its variance when the cell's x are
    dealt among its verses by lot is v = n1 n2 X (N - X) / (N^2 (N - 1)).  For the marker S and V are the sums of s and v over the cells, I the sum of n1 n2 / N.
    A marker takes part if it has 20 eligible verses or more in the two sides together.  Q is the mean of S^2 / V over the markers with V above nought.
    The same is reckoned for shuffles of whole chapters between the sides (one shuffle serves all markers).  c is the shuffles' mean Q; p the share of shuffles with Q as large.
    E = the sum over the markers of (S^2 - c V), over the sum of I^2: the mean square of a marker's step in its share of x that is beyond chance; the step is E's square root with E's sign."""
    S, pos = shuffles(bd, rng); lo, hi = bd['lo'], bd['hi']; Qsum = np.zeros(len(S)); Ksum = np.zeros(len(S)); obs = []
    for j in range(len(ms)):
        if only is not None and not only[j]: continue
        u = ms.U[j]; a, b = np.searchsorted(u, lo), np.searchsorted(u, hi); t = T[j][a:b]; el = t < 2
        if el.sum() < 20: continue
        ix = u[a:b][el]; t = t[el]; cell = (3 * C1[j][a:b][el] + C2[j][a:b][el]) if C1 is not None else np.zeros(len(ix), int); row = np.array([pos[c] for c in CH[ix]])
        Nn = np.zeros((S.shape[1], 9)); X = np.zeros((S.shape[1], 9)); np.add.at(Nn, (row, cell), 1); np.add.at(X, (row, cell), t == 0); N, Xt = Nn.sum(0), X.sum(0)
        n1 = S @ Nn; x1 = S @ X; n2 = N - n1; ok = N >= 2; Ns = np.where(ok, N, 2.0)
        s = np.where(ok, x1 - n1 * Xt / Ns, 0.0).sum(1); v = np.where(ok, n1 * n2 * Xt * (N - Xt) / (Ns * Ns * (Ns - 1)), 0.0).sum(1); I = np.where(ok, n1 * n2 / Ns, 0.0).sum(1)
        use = v > 0; Qsum += np.where(use, s * s / np.where(use, v, 1), 0.0); Ksum += use
        if use[0]:
            both = (n1[0] > 0) & (n2[0] > 0); m1, m2 = float(n1[0][both].sum()), float(n2[0][both].sum())
            obs.append((j, float(s[0]), float(v[0]), float(I[0]), int(m1), int(m2), float(x1[0][both].sum() / m1) if m1 else float('nan'), float((Xt - x1[0])[both].sum() / m2) if m2 else float('nan')))
    if Ksum[0] == 0: return dict(used=0, E=float('nan'), step=float('nan'), p=float('nan'), ratio=float('nan'), per=[])
    Q = Qsum / np.where(Ksum > 0, Ksum, 1); c = float(Q[1:].mean()); p = (1 + int((Q[1:] >= Q[0] - 1e-12).sum())) / len(S)
    E = sum(s * s - c * v for j, s, v, I, *_ in obs) / sum(I * I for j, s, v, I, *_ in obs); per = [(j, s / I, s / np.sqrt(c * v), m1, m2, s1, s2) for j, s, v, I, m1, m2, s1, s2 in obs] if detail else []
    return dict(used=int(Ksum[0]), E=float(E), step=float(np.sign(E) * np.sqrt(abs(E))), p=p, ratio=float(Q[0] / c) if c > 0 else float('nan'), per=per)
def going(bd, ms, T, C1, C2, rng, only=None):
    """The plainer measure at one boundary: over the verses where the two held versions have different words of a marker (one has x and the other y) and the target has one of them,
    all markers pooled, the share in which the target has the FIRST held version's word; first side less second.  p (two-sided) by the same kind of shuffles of whole chapters."""
    S, pos = shuffles(bd, rng); lo, hi = bd['lo'], bd['hi']; n = np.zeros(S.shape[1]); g = np.zeros(S.shape[1])
    for j in range(len(ms)):
        if only is not None and not only[j]: continue
        u = ms.U[j]; a, b = np.searchsorted(u, lo), np.searchsorted(u, hi); t = T[j][a:b]; c1 = C1[j][a:b]; c2 = C2[j][a:b]; k = (t < 2) & (c1 < 2) & (c2 < 2) & (c1 != c2)
        if not k.any(): continue
        row = np.array([pos[c] for c in CH[u[a:b][k]]]); np.add.at(n, row, 1); np.add.at(g, row, t[k] == c1[k])
    n1 = S @ n; g1 = S @ g; n2 = n.sum() - n1; g2 = g.sum() - g1
    with np.errstate(divide='ignore', invalid='ignore'): d = np.where((n1 > 0) & (n2 > 0), g1 / np.where(n1 > 0, n1, 1) - g2 / np.where(n2 > 0, n2, 1), 0.0)
    p = (1 + int((np.abs(d[1:]) >= abs(d[0]) - 1e-12).sum())) / len(S)
    return dict(d=float(d[0]), p=p, n1=int(n1[0]), n2=int(n2[0]), s1=float(g1[0] / n1[0]) if n1[0] else float('nan'), s2=float(g2[0] / n2[0]) if n2[0] else float('nan'))
def run(ms, T, C1, C2, scale, seed=SEED, only=None, detail=False, with_going=True):
    """both measures at every boundary of a scale: [(boundary, marker measure, going measure or None)]"""
    rng = np.random.default_rng(seed); out = []
    for bd in boundaries(scale): out.append((bd, pooled(bd, ms, T, C1, C2, rng, only=only, detail=detail), going(bd, ms, T, C1, C2, rng, only=only) if with_going and C1 is not None else None))
    return out
def show(tab, title):
    print(title); print(f'   {"boundary":14s} {"kind":10s} {"verses":>11s}  markers    step  times chance     p    |  goes with the first held version: first side, second side (verses), difference, p')
    for bd, r, g in tab:
        gs = f'{g["s1"]:.3f} ({g["n1"]:4d})  {g["s2"]:.3f} ({g["n2"]:4d})  {g["d"]:+.3f}  {g["p"]:.3f}' if g else ''
        print(f'   {bd["after"] + " | " + bd["before"]:14s} {bd["kind"]:10s} {bd["cut"] - bd["lo"]:5d} {bd["hi"] - bd["cut"]:5d}   {r["used"]:5d}   {r["step"]:+.3f}   {r["ratio"]:8.2f}   {r["p"]:.3f}  |  {gs}')
