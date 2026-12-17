"""cubic/high/make-alpha3b.py : alpha3b.py from alpha3.py, with ONE function made faster for large multiplicities (the meeting in the middle):
the look-up in the sorted table let through too many pairs by chance when the halves have millions of tries (a run of eight was
stopped on 16 December 2026 with parts stuck for twenty minutes on single graphs).  Two changes, neither of which can lose a
vector with letters only so long as the reckoning's own error stays far below the new width (the program checks the condition
of the pivots' matrix and falls back to the old width where it is large):
  (1) the look-up's width is 1e-7 a row in place of 1e-6 (the vectors' entries are right to about 1e-10; the last test of every
      entry keeps 1e-6);
  (2) every pair that the look-up names is first held against a SECOND number, the same four rows joined by other weights, for the
      same choice of letters, in whole arrays; only what passes both goes on to the 32 rows and then to all rows.
All patterns are asserted; alpha3.py is not changed."""
H = '/home/agent2/cayley-census/cubic/high/'; s = open(H + 'alpha3.py', encoding='utf-8').read()
i = s.index('def middle(M, const, m, order):'); j = s.index("rows = [l.rstrip('\\n').split('\\t') for l in open(LIST, encoding='utf-8') if l.strip()]")
NEW = '''def middle(M, const, m, order, keytol):
    """meeting in the middle: the pivots 0..h1-1 and h1..m-1; four rows joined by fixed weights into one number (the look-up), and by other weights into a second (the first sieve of the pairs)"""
    h1 = m // 2; h2 = m - h1; rows4 = order[:4]; wt = np.array([1.0, 1.7320508, 2.2360680, 3.3166248]); wt2 = np.array([2.6457513, 1.0, 3.6055513, 1.4142136]); found = []
    def table(cols, w):          # every try of some pivots: its part at the four rows, joined by the weights w (the last pivot varies fastest)
        vals = np.zeros(1)
        for j in cols: vals = (vals[:, None] + (L * float(w @ M[rows4, j]))[None, :]).reshape(-1)
        return vals
    T2 = table(range(h1, m), wt); o2 = np.argsort(T2, kind='stable'); S2 = T2[o2]; U2 = table(range(h1, m), wt2)[o2]; c0 = float(wt @ const[rows4]); c0b = float(wt2 @ const[rows4])
    quad = list(itertools.product(LETTERS, repeat=4)); combos = np.array([float(wt @ np.array(c)) for c in quad]); combos2 = np.array([float(wt2 @ np.array(c)) for c in quad]); NQ = len(quad)
    T1 = table(range(0, h1), wt); T1b = table(range(0, h1), wt2); tol = keytol * float(wt.sum()) * 2; tol2 = keytol * float(wt2.sum()) * 2; probe = order[:32]; Mp = M[probe]; cp = const[probe]; BLOCK = 20000
    def digits(idx, k):          # the letters of the tries numbered idx (an array), as an array of len(idx) by k (the last pivot varies fastest)
        out = np.zeros((len(idx), k)); idx = idx.copy()
        for jj in range(k - 1, -1, -1): out[:, jj] = L[idx % 3]; idx //= 3
        return out
    for start in range(0, len(T1), BLOCK):
        blk = T1[start:start + BLOCK]; want = (combos[None, :] - c0 - blk[:, None]).reshape(-1)          # the second half's part, for every try of the block and every choice of letters at the four rows
        lo = np.searchsorted(S2, want - tol, side='left'); hi = np.searchsorted(S2, want + tol, side='right'); cnt = hi - lo; hit = np.nonzero(cnt > 0)[0]
        if len(hit) == 0: continue
        rep = cnt[hit]; tot = int(rep.sum()); i1 = np.repeat(start + hit // NQ, rep); ci = np.repeat(hit % NQ, rep); pos = np.repeat(lo[hit], rep) + (np.arange(tot) - np.repeat(np.cumsum(rep) - rep, rep))          # every pair that the look-up names, with its choice of letters
        keep = np.abs(T1b[i1] + U2[pos] + c0b - combos2[ci]) < tol2          # the same four rows and letters, joined by the second weights
        i1 = i1[keep]; i2 = o2[pos[keep]]
        for a in range(0, len(i1), 200000):          # the pairs that stay, held against 32 rows, all at once; the few that pass, against all rows
            X = digits(i1[a:a + 200000], h1); Y = digits(i2[a:a + 200000], h2); G = X @ Mp[:, :h1].T + Y @ Mp[:, h1:].T + cp[None, :]
            ok = np.nonzero(np.all(np.min(np.abs(G[:, :, None] - L), axis=2) < TOL, axis=1))[0]
            for q in ok:
                g = M @ np.concatenate([X[q], Y[q]]) + const
                if np.all(np.min(np.abs(g[:, None] - L), axis=1) < TOL): found.append(g)
    uniq = []
    for g in found:
        if not any(np.max(np.abs(g - u)) < 1e-5 for u in uniq): uniq.append(g)
    return uniq
'''
t = s[:i] + NEW + s[j:]
reps = [
 ('"""cubic/high/alpha3.py LIST OUT [MAXLOG] [PART OF] : the alphabet search of the first list',
  '"""cubic/high/alpha3b.py LIST OUT [MAXLOG] [PART OF] : alpha3.py with a faster meeting in the middle (a narrower look-up where the pivots\' matrix is well\nconditioned, and a second number that sieves the pairs: see make-alpha3b.py); what it decides is the same.  alpha3.py\'s head follows.\ncubic/high/alpha3.py LIST OUT [MAXLOG] [PART OF] : the alphabet search of the first list'),
 ("    if m > 10: return m, middle(M, const, m, order)\n",
  "    if m > 10:\n        kappa = float(np.linalg.cond(V[piv])); return m, middle(M, const, m, order, 1e-7 if kappa < 1e4 else TOL)          # (the narrow look-up only where the reckoning's error is far below it)\n"),
]
for a, b in reps: assert t.count(a) == 1, a[:60]
for a, b in reps: t = t.replace(a, b)
compile(t, 'alpha3b.py', 'exec'); open(H + 'alpha3b.py', 'w', encoding='utf-8').write(t); print('alpha3b.py written (%d characters; alpha3.py has %d)' % (len(t), len(s)))
