s = open('test10b.py').read()
old = "def report(tag):"
new = '''SPLITS = [p for p in BOUND if len(p) > 1]
def gen_cls(n, rng):
    """the 3-split chosen first, then every class gets trees of its own for 3, 5 and 7 (or a common tree)"""
    f, mods, coef = crt_maker(n); a3 = f[3]; pat = rng.choice(SPLITS)
    lv = rng.randint(1, a3); base = rng.randrange(3 ** (lv - 1)); digs = rng.sample(range(3), len(pat))
    idx = list(range(m)); rng.shuffle(idx); cls = []; k = 0
    for sz in pat: cls.append(idx[k:k + sz]); k += sz
    res = {p: [0] * m for p in f}
    for c, dg in zip(cls, digs):
        sub = tree_res(3, a3 - lv, len(c), rng) if a3 > lv else [0] * len(c)
        for t, i in enumerate(c): res[3][i] = base + dg * 3 ** (lv - 1) + 3 ** lv * sub[t]
    for p in f:
        if p == 3: continue
        if rng.random() < 0.3: res[p] = tree_res(p, f[p], m, rng)
        else:
            for c in cls:
                sub = tree_res(p, f[p], len(c), rng)
                for t, i in enumerate(c): res[p][i] = sub[t]
    B = [0] * m
    for (p, a), cf in zip(f.items(), coef):
        for i in range(m): B[i] = (B[i] + cf * res[p][i]) % n
    return B
def report(tag):'''
assert s.count(old) == 1; s = s.replace(old, new)
old = "mods = [9, 15, 21, 27, 35, 45, 45, 63, 75, 105, 105, 135, 147, 175, 225, 315, 315, 525, 735, 945, 1575] if mode == 'rand' else [9, 15, 21, 27, 35, 45, 63, 75, 105]"
new = "mods = [9, 15, 21, 27, 35, 45, 45, 63, 75, 105, 105, 135, 147, 175, 225, 315, 315, 525, 735, 945, 1575] if mode == 'rand' else ([9, 15, 21, 27, 35, 45, 63, 75, 105] if mode == 'unif' else [15, 45, 45, 75, 105, 135, 225, 315, 315, 525, 675, 945, 1575])"
assert s.count(old) == 1; s = s.replace(old, new)
old = "B = gen_struct(n, rng) if mode == 'rand' else [rng.randrange(n) for _ in range(m)]"
new = "B = gen_struct(n, rng) if mode == 'rand' else (gen_cls(n, rng) if mode == 'cls' else [rng.randrange(n) for _ in range(m)])"
assert s.count(old) == 1; s = s.replace(old, new)
s = s.replace("usage: test10b.py ex N [SECONDS] | rand SEED SECONDS | unif SEED SECONDS", "usage: test10b.py ex N [SECONDS] | rand SEED SECONDS | unif SEED SECONDS | cls SEED SECONDS (added later: split first)")
open('test10b.py', 'w').write(s); print('ok')
