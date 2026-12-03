# second edit of reflemma.py (referee's own): print the first odd-size multisets with N' nonempty for which the bound of (J2) would hold for every class modulo L
p = 'reflemma.py'
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("""    if oddfail[0]:
        stats['odd_bound_would_fail'] += 1
""", """    if oddfail[0]:
        stats['odd_bound_would_fail'] += 1
    elif m % 2 == 1:
        BL = np.zeros(N, dtype=bool)
        for d in divisors(L):
            BL |= bad[d]
        nn = int((BL & ~F0).sum())
        if nn and stats.get('printed', 0) < 6:
            stats['printed'] = stats.get('printed', 0) + 1
            cl = {}
            for b in B:
                cl[b % L] = cl.get(b % L, 0) + 1
            hmax = max(cl.values())
            print("  odd m, N' nonempty, bound of (J2) not exceeded: n=%d m=%d B=%s |N'|=%d largest class modulo L: %d, 0.009271*c_h*2^m = %.3f" % (
                n, m, sorted(B), nn, hmax, float(S_A * c(hmax) * N)))
""")
open(p, 'w').write(s)
print("edited")
