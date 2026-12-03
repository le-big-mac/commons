# edits reflemma.py (referee's own program): vectorised membership, sizes from the command line, odd-m count by multiset
p = 'reflemma.py'
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("""            pred_bad = np.fromiter((int(T[e]) in Vs[int(eta[e])] for e in range(N)), dtype=bool, count=N)
""", """            table = np.zeros((2 ** r, 2 * m + 1), dtype=bool)
            for q in range(2 ** r):
                for v in Vs[q]:
                    table[q, v + m] = True
            pred_bad = table[eta, T + m]
""")
rep("""            elif M == L:
                # odd m: would (J2) hold?
                if nNM >= S_A * c(h) * N:
                    stats['odd_bound_would_fail'] += 1
""", """            elif M == L:
                # odd m: would (J2) hold?
                if nNM >= S_A * c(h) * N:
                    oddfail[0] = True
""")
rep("""    L = n
    while L % 3 == 0:
        L //= 3
    for M in divisors(n):
        BadM = np.zeros(N, dtype=bool)
""", """    L = n
    while L % 3 == 0:
        L //= 3
    oddfail = [False]
    for M in divisors(n):
        BadM = np.zeros(N, dtype=bool)
""")
rep("""    # Remark R
    live = [""", """    if oddfail[0]:
        stats['odd_bound_would_fail'] += 1
    # Remark R
    live = [""")
rep("""    sizes = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
""", """    sizes = [int(t) for t in sys.argv[3].split(',')]
    if len(sys.argv) > 4:
        moduli = [int(t) for t in sys.argv[4].split(',')]
    print("seed", seed, "per", per, "sizes", sizes, "moduli", moduli)
""")
rep("""                if m >= 11:
                    k = max(1, k // 3)
""", "")
open(p, 'w').write(s)
print("edited")
