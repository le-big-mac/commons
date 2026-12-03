# one-off edit of jbig.py before its first run: matmul in chunks (memory), a smaller spread design, a cap on the tuples
p = 'jbig.py'
t = open(p).read()
old = """    for d in divisors(n):
        V = powvecs(d)[[v % d for v in vals]]
        bad[d] = ~np.any(sums @ V, axis=1)
    Nm = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(L):
        Nm |= bad[d]
    Nprime = int(W[Nm & ~bad[1]].sum())"""
new = """    for d in divisors(n):
        V = powvecs(d)[[v % d for v in vals]]
        bd = np.empty(sums.shape[0], dtype=bool)
        for a in range(0, sums.shape[0], 200000):
            bd[a:a + 200000] = ~np.any(sums[a:a + 200000] @ V, axis=1)
        bad[d] = bd
    Nm = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(L):
        Nm |= bad[d]
    Nprime = int(W[Nm & ~bad[1]].sum())"""
assert t.count(old) == 1
t = t.replace(old, new)
old = """    out.append(('the same on Z_105, heavy class spread', [1, 36, 71] + [(1 + 21 * i) % 105 for i in range(1, 5)] + [(1 + 15 * j) % 105 for j in range(1, 7)], [h - 2 * (h // 3), h // 3, h // 3] + [2] * 10, 105))
"""
new = """    h = m - 16
    out.append(('heavy class of 25 spread on Z_75 + pairs for 5, two levels', [7, 32, 12, 17, 22, 2, 8, 9, 10, 11], [h - h // 2, h // 2, 2, 2, 2, 2, 2, 2, 2, 2], 75))
"""
assert t.count(old) == 1
t = t.replace(old, new)
old = """            if sum(mults) != m:
                continue
"""
new = """            if sum(mults) != m:
                continue
            tup = 1
            for mu in mults:
                tup *= mu + 1
            if tup > 1500000:
                continue
"""
assert t.count(old) == 1
t = t.replace(old, new)
open(p, 'w').write(t)
print('edited')
