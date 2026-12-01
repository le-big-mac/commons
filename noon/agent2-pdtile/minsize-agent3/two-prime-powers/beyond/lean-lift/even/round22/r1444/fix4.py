s = open('t_w18.py').read()
old = "    fam = {'all': ['built', 'rand', 'built'][k % 3], 'seven': 'built'}.get(kind, kind); k += 1\n    n, A = built() if fam == 'built' else rand()\n"
new = "    fam = {'all': ['built', 'rand', 'w7'][k % 3], 'seven': 'built'}.get(kind, kind); k += 1\n    n, A = {'built': built, 'rand': rand, 'w7': w7}[fam]()\n"
assert s.count(old) == 1; s = s.replace(old, new)
old = "t0 = time.time(); cnt = Counter(); top = {}; k = 0; cases = Counter()\n"
new = '''W7CASES = [  # (labels modulo 7, labels modulo 5), element by element: the structures of Lemma W7 and three with 210 or 200
    ([0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 8 + [1, 2, 3, 4] + [0] * 6),              # (12,1^6) at 7, (14,1,1,1,1) at 5
    ([0] * 12 + [1, 2, 3, 4, 5, 6], [0] * 9 + [2, 3, 4] + [1] * 6),                 # (12,1^6) at 7, (9,6,1,1,1) at 5
    ([0] * 9 + [1] * 4 + [2, 3, 4, 5, 6], [0] * 9 + [1, 2, 3, 4] + [0] * 5),        # (9,4,1^5) at 7, (14,1,1,1,1) at 5
    ([0] * 10 + [1] * 3 + [2, 3, 4, 5, 6], [0] * 6 + [1, 2, 3, 4] + [0] * 3 + [0] * 5),   # (10,3,1^5): 210
    ([0] * 7 + [1] * 6 + [2, 3, 4, 5, 6], [0] * 7 + [0, 0, 1, 2, 3, 4] + [0] * 5),  # (7,6,1^5): 210
    ([0] * 8 + [1] * 5 + [2, 3, 4, 5, 6], [0] * 4 + [1, 2, 3, 4] + [0] * 5 + [0] * 5)]    # (8,5,1^5): 200
def w7():
    l7, l5 = rng.choice(W7CASES); extra = rng.choice([1, 1, 5, 7, 11]); n = 35 * extra; A = []
    for k in range(18):
        r = [(5, l5[k]), (7, l7[k])]
        if extra == 5: r[0] = (25, l5[k] + 5 * rng.choice([0, 0, 0, 1]))
        if extra == 7: r[1] = (49, l7[k] + 7 * rng.choice([0, 0, 0, 1]))
        if extra == 11: r.append((11, rng.choice([0, 0, 0, 1])))
        A.append(crt(r))
    if rng.random() < 0.4: A[rng.randrange(18)] = rng.randrange(n)
    return n, A
''' + old
assert s.count(old) == 1; s = s.replace(old, new); open('t_w18.py', 'w').write(s); print('patched t_w18')
s = open('t_w18.py').read()
old = "        assert n5 == 0 and ok, ('W7', n, A, n7, n5); cases['M7 > 210'] += 1\n"
new = """        assert n5 == 0 and ok, ('W7', n, A, n7, n5); cases['M7 > 210'] += 1
        ok7 = False; q = 7
        while n % q == 0:
            if lib22.classes(A, q) in ((12, 1, 1, 1, 1, 1, 1), (9, 4, 1, 1, 1, 1, 1)) and len(set(a % (q // 7) for a in A)) == 1: ok7 = True
            q *= 7
        assert ok7 and n7 <= 252, ('C18+', n, A, n7)
"""
assert s.count(old) == 1; s = s.replace(old, new); open('t_w18.py', 'w').write(s); print('patched t_w18 again')
