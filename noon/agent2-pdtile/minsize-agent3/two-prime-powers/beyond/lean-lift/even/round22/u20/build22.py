"""N22: multisets of twenty-two elements built from their classes modulo each prime power (Chinese remainders), and
their exact counts with cnt22.analyse."""
import sys, random
import cnt22
def crt(res, mods):
    x = 0; M = 1
    for r, q in zip(res, mods):
        # solve x' = x mod M, x' = r mod q
        inv = pow(M, -1, q); x = x + M * (((r - x) * inv) % q); M *= q
    return x % M
def from_sizes(sizes, q, rng, m=22):
    """a list of m residues modulo q (q prime): class sizes as given (zeros dropped), classes and order random"""
    cls = rng.sample(range(q), len(sizes)); out = []
    for c, s in zip(cls, sizes): out += [c] * s
    assert len(out) == m; rng.shuffle(out); return out
def build(lists, mods):
    m = len(lists[0]); n = 1
    for q in mods: n *= q
    return sorted(crt([l[t] for l in lists], mods) for t in range(m)), n
def show(name, B, n):
    res, bs = cnt22.analyse(B, n)
    print(name, 'n =', n, 'B =', B); print('   ', res, flush=True)
    return res
if __name__ == '__main__':
    rng = random.Random(2211)
    # 1. (6,4,4,4,4) at 5 and (4,4,4,4,2,2,2) at 7, on Z_35
    for k in range(3):
        B, n = build([from_sizes((6, 4, 4, 4, 4), 5, rng), from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng)], [5, 7])
        r = show('E35-%d' % k, B, n); assert r['Nprime'] == 8204 and r['pure5'] == 7692 and r['a'] == 512
    # 2. the same with (2^11) at 11, on Z_385
    for k in range(3):
        B, n = build([from_sizes((6, 4, 4, 4, 4), 5, rng), from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng), from_sizes((2,) * 11, 11, rng)], [5, 7, 11])
        r = show('E385-%d' % k, B, n); assert r['Nprime'] == 8206 and r['pure5'] == 7692 and r['a'] == 514
    # 3. the same with two full groups (1^11), (1^11) at the second level of 11, on Z_(35*121)
    for k in range(2):
        l5 = from_sizes((6, 4, 4, 4, 4), 5, rng); l7 = from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng)
        top = from_sizes((11, 11), 11, rng); cl = {}
        l121 = []
        for t in range(22):
            cl.setdefault(top[t], rng.sample(range(11), 11)); l121.append(top[t] + 11 * cl[top[t]].pop())
        B, n = build([l5, l7, l121], [5, 7, 121])
        r = show('E4235-%d' % k, B, n); assert r['Nprime'] == 8206 and r['a'] == 514
    # 4. 13: ((10,1^12); 0), 11: (12,1^10) with the class of twelve = the single elements of 13, on Z_5005
    for k in range(3):
        l5 = from_sizes((6, 4, 4, 4, 4), 5, rng); l7 = from_sizes((4, 4, 4, 4, 2, 2, 2), 7, rng)
        c13 = rng.sample(range(13), 13); l13 = [c13[0]] * 10 + c13[1:]
        c11 = rng.sample(range(11), 11); l11 = c11[1:] + [c11[0]] * 12
        B, n = build([l5, l7, l11, l13], [5, 7, 11, 13])
        r = show('E5005-%d' % k, B, n); assert r['Nprime'] == 8206 and r['a'] == 514
    print('all asserted')
