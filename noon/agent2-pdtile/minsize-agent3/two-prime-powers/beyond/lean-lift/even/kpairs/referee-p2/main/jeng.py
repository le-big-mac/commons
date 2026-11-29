# Referee's structural engine for Lemma J of kpairs/p2/result.md, written from the definitions
# (cells, places, additive form) and not from the author's programs.
# For d = p^a q^b and a decoration given by its cells (class c mod d0 = p^(a-1) q^(b-1); numbers n[i][x] at the
# places (i, x) in Z_p x Z_q, i = y mod p, x = y mod q, element = c + d0*y mod d), it computes EXACTLY
#   P(N+) = P( v_d exists, v_d = r mod 2, some cell has f not constant, some cell has g not constant ),
# which contains N_d (Lemma N of the first text) and is the event that the proof of Lemma J (ii) bounds.
# The cells are independent; inside a cell the rows are independent given one base row.  No list of signings.
from fractions import Fraction
from math import comb
from itertools import product
from collections import defaultdict
from functools import lru_cache

def cnt(n, u):
    if u > n or u < -n or (n + u) % 2: return 0
    return comb(n, (n + u) // 2)

@lru_cache(maxsize=200000)
def cell_profile(n, zero):
    """n: tuple of p tuples of q numbers.  Returns dict (F, G, par) -> probability, F = [f not constant],
    G = [g not constant], par = parity of v + (number at place (0,0)) for the zero cell (0 otherwise).
    In the zero cell the entry n[0][0] is ignored (those elements only move v)."""
    p = len(n); q = len(n[0])
    def supp(i):
        m = 1
        for x in range(q): m *= n[i][x] + 1
        return m
    cand = [i for i in range(p) if not (zero and i == 0)]
    i0 = min(cand, key=supp)
    res = defaultdict(int)
    tot = sum(n[i][x] for i in range(p) for x in range(q)) - (n[0][0] if zero else 0)
    rng = [range(-n[i0][x], n[i0][x] + 1, 2) for x in range(q)]
    for tau in product(*rng):
        w = 1
        for x in range(q): w *= cnt(n[i0][x], tau[x])
        G = 1 if any(t != tau[0] for t in tau) else 0
        S = 1; Z = 1          # rows other than the special row 0 of the zero cell
        S0 = [1, 0]; Z0 = 1   # the special row: by parity of a_0
        special = False
        for i in range(p):
            if i == i0: continue
            cols = [x for x in range(q) if not (zero and i == 0 and x == 0)]
            lo = max(-n[i][x] - tau[x] for x in cols); hi = min(n[i][x] - tau[x] for x in cols)
            s = [0, 0]; z = 0
            for a in range(lo, hi + 1):
                v = 1
                for x in cols:
                    v *= cnt(n[i][x], tau[x] + a)
                    if not v: break
                if v:
                    s[a & 1] += v
                    if a == 0: z = v
            if zero and i == 0:
                special = True; S0 = s; Z0 = z
            else:
                S *= s[0] + s[1]; Z *= z
            if S == 0: break
        if S == 0: continue
        if zero:
            for par in (0, 1):
                allw = w * S * S0[par]
                cw = w * Z * Z0 if par == 0 else 0
                pv = (tau[0] + par) & 1
                if cw: res[(0, G, pv)] += cw
                if allw - cw: res[(1, G, pv)] += allw - cw
        else:
            allw = w * S; cw = w * Z
            if cw: res[(0, G, 0)] += cw
            if allw - cw: res[(1, G, 0)] += allw - cw
    den = 2 ** tot
    return {k: Fraction(v, den) for k, v in res.items()}

def decoration(cells, p, a, q, b):
    """cells: dict c -> n (tuple of tuples).  Returns the list of elements on Z_d."""
    d0 = p ** (a - 1) * q ** (b - 1); d = d0 * p * q
    D = []
    for c, n in cells.items():
        for i in range(p):
            for x in range(q):
                y = next(y for y in range(p * q) if y % p == i and y % q == x)
                D += [(c + d0 * y) % d] * n[i][x]
    return sorted(D), d

def NS(D, p, a):
    """Property NS(p, a) from the words of section 1 of the text."""
    B = D + [0]
    blocks = set(b % p ** (a - 1) for b in B)
    Fo = 0
    for C in blocks:
        if C == 0: continue
        if sum(1 for b in D if b % p ** (a - 1) == C) % 2: Fo += 1
    for C in blocks:
        subs = [(C + p ** (a - 1) * t) % p ** a for t in range(p)]
        nums = [sum(1 for b in D if b % p ** a == s) for s in subs]
        if C != 0:
            if len(set(m % 2 for m in nums)) > 1: return False
        else:
            if any(m % 2 != Fo % 2 for s, m in zip(subs, nums) if s != 0): return False
    return True

def evaluate(cells, p, a, q, b):
    """Returns (P(N+), k, all_constant, NS, r).  The zero cell is added if absent."""
    cells = dict(cells)
    if 0 not in cells: cells[0] = tuple(tuple(0 for _ in range(q)) for _ in range(p))
    cells = {c: n for c, n in cells.items() if c == 0 or any(any(r_) for r_ in n)}
    D, d = decoration(cells, p, a, q, b)
    r = len(D); k = len(cells)
    ns = NS(D, p, a)
    allconst = True
    for c, n in cells.items():
        rows = [sum(n[i]) for i in range(p)]
        if c == 0: rows[0] += r
        if len(set(m % 2 for m in rows)) > 1: allconst = False
    # combine the independent cells
    state = {(0, 0): Fraction(1)}
    n00 = cells[0][0][0]
    for c, n in cells.items():
        prof = cell_profile(n, c == 0)
        new = defaultdict(Fraction)
        for (F, G), pr in state.items():
            for (F2, G2, pv), pr2 in prof.items():
                if c == 0 and (pv + n00) % 2 != r % 2: continue
                new[(F | F2, G | G2)] += pr * pr2
        state = new
    return state.get((1, 1), Fraction(0)), k, allconst, ns, r

def W_alpha(p, q, k):
    e = Fraction(1, 2 ** (p - 2))
    return Fraction(p - 1, 2 ** (p - 2) * 4 ** (q - 2) * 2 ** (k - 1)) * (1 + (e if k >= 2 else 0) + (k - 1) * (1 + e) / 2)
def W_beta(p, q, k):
    return Fraction(1, 2 ** (k - 1) * 2 ** (p - 2) * 4 ** (q - 2))
H6 = Fraction(4097, 8388608); H7 = Fraction(16385, 134217728)
def W_alpha57(k):
    return Fraction(1, 2) * (H6 * Fraction(1, 2 ** (k - 1)) * (1 + (Fraction(1, 8) if k >= 2 else 0))
                             + Fraction(9, 8) * (k - 1) * H7 * Fraction(4, 2 ** k))
def bound(p, q, k, allconst):
    """The bounds of Lemma J (ii) and of Lemma J' that apply."""
    if allconst:
        w = W_alpha(p, q, k)
        w2 = W_alpha57(k) if (p, q) == (5, 7) else None
    else:
        w = W_beta(p, q, k); w2 = None
    return w, w2
