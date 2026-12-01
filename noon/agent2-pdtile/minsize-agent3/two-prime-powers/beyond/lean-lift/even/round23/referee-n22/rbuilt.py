# Referee's built multisets: the structures the lemmas name, counted exactly, every clause asserted by rcheck.check.
import random, sys
import rcount as rc, rcheck as ck

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
ID = list(range(22))
def perm():
    p = ID[:]; rnd.shuffle(p); return p
def show(name, n, B, r, expect=None, key='Nprime'):
    line = '%s n = %d Nprime = %d A = %d pure5 = %d Nq = %s Aq = %s heavy = %s s7 = %s alpha = %s beta = %s' % (
        name, n, r['Nprime'], r['A'], r['pure5'], dict(sorted(r['Nq'].items())), dict(sorted(r['Aq'].items())), r['heavy'], r['s7'], r['alpha'], r['beta'])
    if expect is not None:
        assert r[key] == expect, (name, r[key], expect, sorted(B))
        line += '  [asserted %s = %d]' % (key, expect)
    print(line, flush=True)

S5 = (6,4,4,4,4); S7 = (4,4,4,4,2,2,2)
for rep in range(3):
    res = {5: ck.by_sizes(S5, perm(), 5, rnd), 7: ck.by_sizes(S7, perm(), 7, rnd)}
    B = ck.crt(res, 35); show('Z35', 35, B, ck.check(B, 35), 8204)
    res[11] = ck.by_sizes((2,) * 11, perm(), 11, rnd)
    B = ck.crt(res, 385); show('alpha (2^11)', 385, B, ck.check(B, 385), 8206)
    B2 = ck.crt({7: res[7], 11: res[11]}, 77); show('Z77 (prime to 5)', 77, B2, ck.check(B2, 77), 514)
    B3 = ck.crt({5: res[5], 11: res[11]}, 55); show('Z55 (prime to 7)', 55, B3, ck.check(B3, 55), 7694)
    # two full groups (1^11), (1^11) at the second level of 11
    p = perm(); r11 = [0] * 22
    c = rnd.sample(range(11), 2)
    for j, t in enumerate(p):
        r11[t] = c[j // 11] + 11 * ((j % 11 + rnd.randrange(1)) % 11)
    res2 = {5: res[5], 7: res[7], 121: r11}
    B = ck.crt(res2, 4235); show('alpha two full groups', 4235, B, ck.check(B, 4235), 8206)
    # beta
    p = perm()
    res3 = {5: res[5], 7: res[7], 13: ck.by_sizes((1,) * 12 + (10,), p, 13, rnd), 11: ck.by_sizes((12,) + (1,) * 10, p, 11, rnd)}
    B = ck.crt(res3, 5005); show('beta', 5005, B, ck.check(B, 5005), 8206)
    # beta broken: the class of twelve of 11 is NOT the set of single elements of 13
    q = p[:]; q[0], q[21] = q[21], q[0]
    res4 = dict(res3); res4[11] = ck.by_sizes((12,) + (1,) * 10, q, 11, rnd)
    B = ck.crt(res4, 5005); show('beta broken', 5005, B, ck.check(B, 5005), 8204)
# the heavy lists without a class of ten, with the structures of A22's last clause: the text says "attained"
for hv, num in ck.HEAVY.items():
    if hv in ck.TB:
        continue
    res = {5: ck.by_sizes(hv, perm(), 5, rnd), 7: ck.by_sizes(S7, perm(), 7, rnd), 11: ck.by_sizes((2,) * 11, perm(), 11, rnd)}
    B = ck.crt(res, 385); show('heavy %s with 514' % (hv,), 385, B, ck.check(B, 385), num + 514)
# the heavy lists with a class of at least ten: the class split again modulo 25
SUB = {10: (2,2,2,2,2), 12: (4,2,2,2,2), 14: (4,4,2,2,2)}
for hv in ck.TB:
    best = None
    for rep in range(40):
        p = perm()
        r5 = ck.by_sizes(hv, p, 5, rnd)
        big = p[:hv[0]]
        sub = ck.by_sizes(SUB[hv[0]], list(range(hv[0])), 5, rnd)
        r25 = list(r5)
        lab = {}
        for t in ID:
            if t in big:
                r25[t] = r5[t] + 5 * sub[big.index(t)]
            else:
                r25[t] = r5[t] + 5 * lab.setdefault(r5[t], rnd.randrange(5))
        res = {25: r25, 7: ck.by_sizes(S7, perm(), 7, rnd), 11: ck.by_sizes((2,) * 11, perm(), 11, rnd)}
        B = ck.crt(res, 1925); r = ck.check(B, 1925)
        if best is None or r['Nprime'] > best[0]['Nprime']:
            best = (r, B)
        if rep == 0:
            B0 = ck.crt({25: r25}, 25); r0 = ck.check(B0, 25)
            show('heavy %s with its big class split modulo 25, on Z_25' % (hv,), 25, B0, r0)
            print('    pure level', ck.HEAVY[hv], 'T higher', r0['Thigher'], '(bound %d)' % ck.TB[hv], 'T rest', r0['Trest'])
    show('heavy %s split modulo 25, with 7 and 11, best of 40 on Z_1925' % (hv,), 1925, best[1], best[0])
    print('    T higher', best[0]['Thigher'], 'T rest', best[0]['Trest'], ' the text\'s bound for the list:', ck.HEAVY[hv] + ck.TB[hv] + ck.TPP.get(hv, 0) + 514, ' B =', sorted(best[1]))
print('all built multisets passed every clause')
