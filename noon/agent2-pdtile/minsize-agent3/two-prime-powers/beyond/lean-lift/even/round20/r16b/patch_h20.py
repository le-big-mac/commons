"""one-off edit of test20.py: clause Ha2 = Lemma H20 (a'): if C has 3-split (6,6,4) and none of K u D, K' u D, K u K' has a live level of 5, then S'(C) is empty."""
p = 'test20.py'; s = open(p).read()
old = """    g5 = group44444(B, n); case = 'other'; out5 = 0
"""
assert s.count(old) == 1
s = s.replace(old, """    if c['split'] == (6, 6, 4):
        cl3 = {}
        for b in B[:16]: cl3.setdefault(b % 3 ** c['j1'], []).append(b)
        D_, K1, K2 = sorted(cl3.values(), key=len)
        assert (len(D_), len(K1), len(K2)) == (4, 6, 6)
        def live5(Ms):
            i = 1
            while n % 5 ** i == 0:
                grp = {}
                for b in Ms: grp.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
                if any(len(v) == 5 for v in grp.values()): return True
                i += 1
            return False
        if not (live5(K1 + D_) or live5(K2 + D_) or live5(K1 + K2)):
            kx["multisets with C of 3-split (6,6,4) and no live level of 5 in K u D, K' u D, K u K' (clause Ha2: S'(C) empty)"] += 1
            if c.get('SC', 0) != 0: bad.append('Ha2')
        else:
            kx["multisets with C of 3-split (6,6,4) and a live level of 5 in one of the three"] += 1; upd("S'(C) when one of K u D, K' u D, K u K' has a live level of 5 (at most 18)", c.get('SC', 0), (B, n))
""" + old)
open(p, 'w').write(s); print('test20.py edited (Ha2)')
