s=open('fam.py').read()
new='''
def gen_ns(p, q):
    """relation patterns on Z_pq whose classes modulo p all hold even numbers (NSB(p,1) holds), filled with pairs."""
    def g():
        m = rnd.choice([12, 14, 16, 18, 20, 20, 20])
        for _ in range(3000):
            f = [0] * p; gg = [0] * q
            for i in rnd.sample(range(p), rnd.choice([1, 1, 2, 2, 3, 4])): f[i] = rnd.choice([1, -1, 2, -2, 2])
            for x in rnd.sample(range(q), rnd.choice([1, 2, 2, 3])): gg[x] = rnd.choice([1, -1, 2, -2])
            pl = {}
            for i in range(p):
                for x in range(q):
                    a = f[i] + gg[x]
                    if a: pl[(i, x)] = abs(a)
            tot = sum(pl.values())
            if not (0 < tot <= m): continue
            if any(sum(a for (i, x), a in pl.items() if i == i0) % 2 for i0 in range(p)): continue
            ms = {crt(i, x, p, q): a for (i, x), a in pl.items()}
            cur = tot
            while cur < m:
                b = rnd.choice(sorted(ms)) if rnd.random() < 0.7 else rnd.randrange(p * q)
                ms[b] = ms.get(b, 0) + 2; cur += 2
            return p * q, ms
        return None
    return g

B = float'''
assert s.count('\nB = float')==1
s=s.replace('\nB = float',new,1)
old='run_family("Z_55 relations", gen_two(5, 11), 30 * B)'
assert s.count(old)==1
s=s.replace(old,'run_family("Z_35, classes modulo 5 even", gen_ns(5, 7), 40 * B)\nrun_family("Z_55, classes modulo 5 even", gen_ns(5, 11), 15 * B)\n'+old,1)
open('fam.py','w').write(s)
