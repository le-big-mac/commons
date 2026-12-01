s = open('t_row22.py').read()
old = "t0 = time.time(); cnt = Counter(); top = {}; k = 0; skipped = 0; byfive = {}\n"
new = '''KINDS64 = [(4, 0, 0, 0, 0), (2, 2, 0, 0, 0), (2, 0, 2, 0, 0), (0, 2, 2, 0, 0), (0, 2, 0, 2, 0), (0, 0, 0, 2, 2), (2, 0, 0, 0, 2)]
def s64():
    """B one full group (6,4,4,4,4) at 5 with Y and Z of the three kinds of Lemma S64 (both sides full), mostly; pairs"""
    n = rng.choice([2835, 2835, 8505, 14175, 31185]); a = lib22.v3(n); m = n // 3 ** a
    while True:
        y = rng.choice(KINDS64); z = rng.choice(KINDS64)
        if rng.random() < 0.15: z = rng.choice([(0, 4, 0, 0, 0), (0, 0, 4, 0, 0), (2, 0, 0, 2, 0)])       # sometimes a position that is not of the three kinds
        if all(y[t] + z[t] <= (6, 4, 4, 4, 4)[t] for t in range(5)): break
    c = [(6, 4, 4, 4, 4)[t] - y[t] - z[t] for t in range(5)]
    l5 = [t for t in range(5) for _ in range(c[t] // 2)]; rng.shuffle(l5)
    l5 += [t for t in range(5) for _ in range(y[t] // 2)] + [t for t in range(5) for _ in range(z[t] // 2)]
    assert len(l5) == 11
    tpl = [list(t) for t in rng.choice(T3)]
    if rng.random() < 0.4:
        seen = {}
        for k in range(7):
            key = tuple(tpl[k]); t = seen.get(key, 0); seen[key] = t + 1; tpl[k] = tpl[k] + [t % 3]
    d3 = [sum(dg * 3 ** (e + 1) for e, dg in enumerate(tpl[k])) for k in range(7)]
    for cls in (1, 2):
        dd = [rng.randrange(3) for _ in range(4)]; y1 = cls + sum(dg * 3 ** (e + 1) for e, dg in enumerate(dd))
        d3 += [y1, y1 if rng.random() < 0.7 else y1 + 3 ** rng.choice([1, 2, 3])]
    l7 = assign(rng.choice(S7), rng.random() < 0.5); B = []
    for k in range(11):
        res = [(3 ** a, d3[k] % 3 ** a)]
        if m % 5 == 0: res.append((25 if m % 25 == 0 else 5, l5[k]))
        if m % 7 == 0: res.append((7, l7[k] % 7))
        if m % 11 == 0: res.append((11, k))
        x = crt(res); B += [x, x]
    return n, B
''' + old
assert s.count(old) == 1; s = s.replace(old, new)
old = "        fam = kinds[k % len(kinds)]; n, B = {'near': near, 'built': built}[fam]()\n"
new = "        fam = kinds[k % len(kinds)]; n, B = {'near': near, 'built': built, 's64': s64}[fam]()\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "kinds = ['near', 'built', 'built'] if kind == 'all' else [kind]\n"
new = "kinds = ['near', 'built', 'built'] if kind == 'all' else ['s64', 's64', 'built'] if kind == 'mix' else [kind]\n"
assert s.count(old) == 1; s = s.replace(old, new)
open('t_row22.py', 'w').write(s); print('patched t_row22 with s64')
