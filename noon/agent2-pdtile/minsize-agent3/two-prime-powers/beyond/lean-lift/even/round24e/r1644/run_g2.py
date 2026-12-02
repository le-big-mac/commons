"""Role R1644, test run (g2): as run (g), the main placement with other structures at 7, but with Y and Z laid ALIKE
on the classes of 7 (the cases in which Lemma E7's weights 4, 3, 2 can occur): Z inside one class with two or four
elements of Y; Y and Z two and two in the same two classes; and, for single elements, three and one.
ASSERTED by cnt1644.analyse: Lemma E7 and, for N24's four lists, Remark T7 (at most 2312).
usage: run_g2.py seed"""
import sys, random
import cnt1644
rnd = random.Random(int(sys.argv[1]))
def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        q = n // m; x += r * q * pow(q, -1, m)
    return x % n
X = [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319]
C0 = [x for x in X for _ in (0, 1)]; Y0 = [3646] * 4; Z0 = [8021] * 4
LISTS = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2), (6,6,6,2,2,2,0), (8,8,2,2,2,2,0)]
ncase = 0; best = {}
for t7 in LISTS:
    done = set()
    for rep in range(60):
        k1, k2, k3 = rnd.sample(range(7), 3)
        pat = rnd.choice(['Z in one, Y two there', 'Z in one, Y four there', 'two and two alike', 'three and one alike', 'Z in one, Y two there and two apart'])
        if pat == 'Z in one, Y two there': y7, z7 = [k1, k1, k2, k2], [k1] * 4
        elif pat == 'Z in one, Y four there': y7, z7 = [k1] * 4, [k1] * 4
        elif pat == 'two and two alike': y7, z7 = [k1, k1, k2, k2], [k1, k1, k2, k2]
        elif pat == 'three and one alike': y7, z7 = [k1, k1, k1, k2], [k1, k1, k1, k2]
        else: y7, z7 = [k1, k1, k2, k3], [k1] * 4
        left = list(t7)
        for k in y7 + z7: left[k] -= 1
        key = (pat, tuple(sorted((t7[k], y7.count(k), z7.count(k)) for k in set(y7 + z7))))
        if min(left) < 0 or key in done: continue
        done.add(key)
        c7 = [k for k in range(7) for _ in range(left[k])]; rnd.shuffle(c7)
        f = lambda b, r: crt([b % 1215, r], [1215, 7])
        C = [f(b, r) for b, r in zip(C0, c7)]; Y = [f(b, r) for b, r in zip(Y0, y7)]; Z = [f(b, r) for b, r in zip(Z0, z7)]
        r = cnt1644.analyse(8505, C, Y, Z, 'g2', verbose=False)
        assert r['main']
        ncase += 1
        rr = r['S'] - r['S_PP']
        print('7:%s %s %s: outside sum 0 %d; not pure on both sides %d; |A(B)| %d; together %d; four: %s; largest number for one eta of sum +-14: %s' % (str(t7).replace(' ', ''), pat, key[1], r['outside'], rr, r['AB'], r['trade'], r['four'], r.get('maxw14A')), flush=True)
        if r['trade'] > best.get(t7, (-1,))[0]: best[t7] = (r['trade'], rr, r['AB'], r['outside'])
print('run (g2): %d multisets, every assertion passed' % ncase)
for k in LISTS:
    if k in best: print('   %s: largest (not pure on both sides) + |A(B)| met: %d = %d + %d (outside sum 0: %d)' % ((str(k).replace(' ', ''),) + best[k]))
