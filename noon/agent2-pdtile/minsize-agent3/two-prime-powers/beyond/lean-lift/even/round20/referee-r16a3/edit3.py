# one-off edit of my own row20.py (second form): the referee's own claim (E) is asserted as well:
# under (4,4,4,4,4), C meeting all five classes and each pair inside a class: every signing of S has eta in E(A) AND eta' in E(A'), and |S| <= 32.
p = 'row20.py'
s = open(p).read()
reps = [
('''    N = np.zeros(1 << m, dtype=bool)
    for e in rc.divisors(n):
        if e % 3:
            a = rc.bad_at(Bl, e)
            N[a] = True
    return N & ~F0
''',
'''    N = np.zeros(1 << m, dtype=bool)
    E = np.zeros(1 << m, dtype=bool)
    for e in rc.divisors(n):
        if e % 3:
            a = rc.bad_at(Bl, e)
            N[a] = True
            if e > 1 and e % 5:
                E[a] = True
    return N & ~F0, E & ~F0
'''),
('''    NA = nprime(A, n); NA2 = nprime(A2, n)
''',
'''    NA, EA = nprime(A, n); NA2, EA2 = nprime(A2, n)
    out['EA'] = int(EA.sum()); out['EA2'] = int(EA2.sum())
    chk(out['EA'] <= 32 and out['EA2'] <= 32, "T18's Lemma N18 (a): E(A) above 32")
'''),
('''            if pin and p2in:
                chk(nS <= 64, "Lemma H20 (b): |S| > 64 with each pair inside a class")
''',
'''            if pin and p2in:
                chk(nS <= 64, "Lemma H20 (b): |S| > 64 with each pair inside a class")
                iS = np.nonzero(S)[0]
                inE = EA[(iS & 0x3FFFF) ^ (3 << 16)]; inE2 = EA2[(iS & 0xFFFF) | ((((iS >> 18) & 3) ^ 3) << 16)]
                chk(inE.all() and inE2.all(), "REFEREE'S CLAIM (E): a signing of S with eta outside E(A) or eta' outside E(A')")
                chk(nS <= 32, "REFEREE'S CLAIM (E): |S| > 32 with each pair inside a class and C meeting all five")
'''),
]
for old, new in reps:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
open(p, 'w').write(s)
print("row20.py: second form written")
