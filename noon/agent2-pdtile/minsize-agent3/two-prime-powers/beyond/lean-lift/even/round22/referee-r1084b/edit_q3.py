s = open('s2_q3.py').read()
old = "rv = rng.integers(-2 ** 38, 2 ** 38, size=e, dtype=np.int64)"
new = "rv = rng.integers(-2 ** 56, 2 ** 56, size=e, dtype=np.int64)   # 24 terms at most in a sum of three: below 2^61"
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "    u = np.unique(s)\n    ok = len(u) == nm\n"
new2 = '''    u = np.unique(s)
    ok = len(u) == nm
    if not ok:
        # a coincidence of one projection: decide by a second, independent projection of the same multisets
        s2 = all_sums(e)
        both = np.unique(np.stack([s, s2], axis=1), axis=0)
        ok = len(both) == nm
        print(f'   e = {e}: {nm - len(u)} coincidences of the first projection; with a second projection: {nm - len(both)}', flush=True)
'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
open('s2_q3.py', 'w').write(s)
