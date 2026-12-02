# one-off edit of my own zdef.py: boolean arrays per divisor in the place of a 64-bit mask (a modulus may have more than 63 divisors)
s = open('zdef.py').read()
a = s.index("def masks(C, n, rng, floatcheck=False):")
b = s.index("def split_level(C, n):")
new = '''def zparts(C, n, rng, floatcheck=False):
    """the sets of the definition, as boolean arrays over the signings, and the least witness divisor."""
    m = len(C)
    ds = divisors(n)
    bs = bad_sets(C, n, rng, floatcheck)
    N = 1 << m
    B = {}
    for d in ds:
        x = np.zeros(N, dtype=bool)
        x[bs[d]] = True
        B[d] = x
    F0 = B[1]
    nodiv = {}  # e prime to 3 -> the signings bad at no divisor of e
    for e in ds:
        if e % 3:
            x = np.ones(N, dtype=bool)
            for g in ds:
                if e % g == 0:
                    x &= ~B[g]
            nodiv[e] = x
    inZ = np.zeros(N, dtype=bool)
    least = np.zeros(N, dtype=np.int64)  # least witness divisor 3^j*e (0: none)
    wit_j = {}  # j -> boolean array: has a witness (j, e)
    for d in ds:  # increasing
        j = 0
        e = d
        while e % 3 == 0:
            e //= 3
            j += 1
        if j == 0:
            continue
        w = B[d] & nodiv[e]
        if j not in wit_j:
            wit_j[j] = np.zeros(N, dtype=bool)
        wit_j[j] |= w
        least[w & ~inZ] = d
        inZ |= w
    anyp = np.zeros(N, dtype=bool)   # bad at some e > 1 prime to 3
    atpow3 = np.zeros(N, dtype=bool)  # bad at some 3^j, j >= 1
    bad = np.zeros(N, dtype=bool)
    for g in ds:
        bad |= B[g]
        if g > 1 and g % 3 != 0:
            anyp |= B[g]
        if g > 1 and set(p for p, a in factor(g)) == {3}:
            atpow3 |= B[g]
    Nprime = (~F0) & anyp
    return dict(ds=ds, B=B, F0=F0, Z=inZ, least=least, wit_j=wit_j, Nprime=Nprime, atpow3=atpow3, bad=bad)


'''
s = s[:a] + new + s[b:]
open('zdef.py', 'w').write(s)
