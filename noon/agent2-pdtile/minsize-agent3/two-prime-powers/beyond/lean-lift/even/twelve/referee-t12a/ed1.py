p='/home/agent3/lean/lift-check/even/twelve/referee-t12a/rlib.py'
s=open(p).read()
old=s[s.index("def bad_at(B, d):"):s.index("def bad_masks")]
new='''_proj = {}
def proj(d):
    """a fixed integer combination of the columns of redrows(d): a necessary test in one column (exact),
    after which the candidates are verified with all columns."""
    if d not in _proj:
        rng = np.random.RandomState(1000 + d)
        R = redrows(d)
        w = rng.randint(1, 1 << 16, size=R.shape[1]).astype(np.float64)
        v = R @ w
        assert np.abs(v).max() < 2 ** 44
        _proj[d] = v
    return _proj[d]

def bad_at(B, d):
    """boolean mask over all 2^m signings: bad at d (exact)."""
    S = signs(len(B))
    idxs = [b % d for b in B]
    t = S @ proj(d)[idxs]
    mask = (t == 0)
    cand = np.flatnonzero(mask)
    if len(cand):
        M = redrows(d)[idxs]
        ok = ~((S[cand] @ M).any(axis=1))
        if not ok.all():
            mask[cand[~ok]] = False
    return mask

'''
s=s.replace(old,new)
s=s.replace('''def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]''','''_divs = {}
def divisors(n):
    if n not in _divs:
        _divs[n] = [d for d in range(1, n + 1) if n % d == 0]
    return _divs[n]''')
open(p,'w').write(s)
