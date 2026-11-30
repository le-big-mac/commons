# one-off edit of pairs2.py: a builder with a forced first split at a given level, used half of the time
s = open('pairs2.py', encoding='utf-8').read()
old = "def main():"
new = '''def build_forced(sizes, level, k, m, rnd):
    """elements of Z_(3^k m): common digits below `level`, the classes `sizes` split at `level`, trees above"""
    q3 = 3 ** k; out = []
    pre = [rnd.randrange(3) for _ in range(level - 1)]
    cd = rnd.sample(range(3), len(sizes))
    for t, sz in enumerate(sizes):
        digs = tree(sz, k - level, rnd, rnd.choice([0.2, 0.5, 0.8]), True)
        for dg in digs:
            full = pre + [cd[t]] + list(dg)
            out.append(sum(d * 3 ** i for i, d in enumerate(full)))
    r = len(out)
    if m == 1: res = [0] * r
    else:
        u = rnd.random()
        if u < 0.5: res = [0] * r
        elif u < 0.8 and r % m == 0: res = [t % m for t in range(r)]
        else:
            pal = [rnd.randrange(m) for _ in range(rnd.choice([1, 2]))]; res = [rnd.choice(pal) for _ in range(r)]
    inv = pow(q3, -1, m) if m > 1 else 0
    return [(x + q3 * (((rr - x) * inv) % m)) % (q3 * m) if m > 1 else x for x, rr in zip(out, res)]

def main():'''
assert s.count(old) == 1
s = s.replace(old, new)
old2 = "        Cs = build(rC, k, m, rnd); Ks = build(rK, k, m, rnd)\n"
new2 = '''        Cs = build(rC, k, m, rnd); Ks = build(rK, k, m, rnd)
        if rnd.random() < 0.6 and k >= 3:
            if kind == 'p88':
                sc = rnd.choice([(4, 2, 2), (4, 2, 2), (5, 3), (6, 2), (6, 1, 1), (3, 3, 2), (4, 3, 1), (4, 4)])
                sk = rnd.choice([(4, 2, 2), (4, 2, 2), (5, 3), (6, 2), (6, 1, 1), (3, 3, 2), (4, 3, 1)])
            else:
                sc = rnd.choice([(6, 2, 2)] * 6 + [(7, 3), (4, 4, 2), (5, 5), (4, 3, 3), (8, 2), (5, 3, 2), (6, 4), (8, 1, 1), (6, 3, 1), (5, 4, 1)])
                sk = rnd.choice([(2, 2, 2), (2, 2, 2), (4, 1, 1), (3, 3), (4, 2)])
            lc = rnd.randrange(1, k); lk = rnd.randrange(1, k)
            Cs = build_forced(sc, lc, k, m, rnd); Ks = build_forced(sk, lk, k, m, rnd)
'''
assert s.count(old2) == 1
s = s.replace(old2, new2)
open('pairs2.py', 'w', encoding='utf-8').write(s)
print('edited')
