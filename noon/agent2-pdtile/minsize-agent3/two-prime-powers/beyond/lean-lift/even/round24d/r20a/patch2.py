s = open('gen.py').read()
a = s.index("def small(n, rnd, style):"); b = s.index("for n in (315, 1155, 3465, 2205, 15015, 525):")
new = '''def small(n, rnd, style):
    k3 = rlib.v(3, n); m3 = 3 ** k3
    mods = [p ** k for p, k in rlib.factor(n // m3).items()]
    pool3 = sorted(rnd.sample(range(m3 // 3), min(m3 // 3, 2)))
    pool = [sorted(rnd.sample(range(m), min(m, rnd.choice([2, 3, 5, 7])))) for m in mods]
    def el(c3, res=None):
        res = [rnd.choice(pl) for pl in pool] if res is None else res
        return crt([c3 + 3 * rnd.choice(pool3)] + res, [m3] + mods), res
    C = [el(0)[0] for _ in range(10)]
    C = C + C if style % 2 == 0 else C + [el(0)[0] for _ in range(10)]
    p, rp = el(1); q, rq = el(2)
    if style % 3 == 0:
        P = [p, p]; Q = [q, q]
    elif style % 3 == 1:
        P = [p, el(1)[0]]; Q = [q, el(2)[0]]
    else:
        p2, rp2 = el(1)
        P = [p, p2]; Q = [el(2, rp)[0], el(2, rp2)[0]]        # P' has the residues of P at every e prime to 3
    return C + P + Q
'''
s = s[:a] + new + s[b:]
open('gen.py', 'w').write(s)
print('RESULT: patched gen.py')
