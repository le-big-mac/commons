"""a faster writing of the same forms in rlib.py (numpy over the residues c; the forms as rows of an array), and an exact
check of the candidates by matrix products for divisors with many forms; the criterion and the forms are the same;
control1.py is run again after it"""
s = open('rlib.py').read()
a = s.index("def myforms(B, d):"); b = s.index("class Sg:")
new = '''def myforms(B, d):
    """the forms as rows of an integer array: for every c in a product of cosets that B meets, the coefficients prod_j w_j(b, c)"""
    m = len(B)
    fd = sorted(factor(d).items())
    if not fd:
        return np.ones((1, m), dtype=np.int64)
    Bq = [np.array([b % p ** k for b in B], dtype=np.int64) for p, k in fd]
    G = [p ** (k - 1) for p, k in fd]; Ps = [p for p, k in fd]
    seen = set(); cols = []
    for i in range(m):
        key = tuple(int(Bq[j][i] % G[j]) for j in range(len(fd)))
        if key in seen:
            continue
        seen.add(key)
        opts = [key[j] + G[j] * np.arange(Ps[j], dtype=np.int64) for j in range(len(fd))]
        grids = np.meshgrid(*opts, indexing='ij')
        cs = [g.reshape(-1) for g in grids]
        W = np.ones((m, len(cs[0])), dtype=np.int64)
        for j in range(len(fd)):
            r = Bq[j][:, None]; c = cs[j][None, :]
            W *= np.where(r == c, Ps[j] - 1, np.where((r % G[j]) == (c % G[j]), -1, 0))
        cols.append(W)
    W = np.concatenate(cols, axis=1)
    W = W[:, np.any(W != 0, axis=0)]
    first = (W != 0).argmax(axis=0)
    W = W * np.sign(W[first, np.arange(W.shape[1])])
    W = np.unique(W, axis=1)
    order = np.argsort(-(W != 0).sum(axis=0), kind='stable')
    return np.ascontiguousarray(W[:, order].T)


'''
s = s[:a] + new + s[b:]
old = '''    def bad_at(self, B, d):
        forms = myforms(B, d)
        cand = self.zeros_all(list(forms[0]))
        for w in forms[1:]:
            if len(cand) == 0:
                break
            cand = self.zeros_among(list(w), cand)
        return cand
'''
new2 = '''    def bad_at(self, B, d):
        forms = myforms(B, d)
        cand = self.zeros_all([int(x) for x in forms[0]])
        for w in forms[1:65]:
            if len(cand) == 0:
                break
            cand = self.zeros_among([int(x) for x in w], cand)
        if len(forms) > 65 and len(cand):
            # the remaining forms on the remaining candidates, exactly, by matrix products
            F = forms[65:]
            sg = 1 - 2 * ((cand[:, None] >> np.arange(self.m, dtype=np.int64)[None, :]) & 1)
            pos = 0
            while pos < len(F) and len(cand):
                step = max(1, 20000000 // max(1, len(cand)))
                vals = F[pos:pos + step] @ sg.T
                keep = ~vals.any(axis=0)
                cand = cand[keep]; sg = sg[keep]
                pos += step
        return cand
'''
assert old in s
s = s.replace(old, new2)
open('rlib.py', 'w').write(s)
print('RESULT: rlib.py patched (the same forms, written with numpy; candidates checked by matrix products)')
