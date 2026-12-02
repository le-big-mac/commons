# Referee z20a: the class of twenty of section 42's multiset (twelve pairs on Z_93555) and of section 43's (the planner's, on Z_467775):
# its classes at 5, 25, 7, 11, which levels of 7 and 11 are live for it, and |Z(C)| with its parts, by my counter, on the modulus itself.
import sys, json
import numpy as np
import zdef, parts

rng = np.random.default_rng(20261201)
base = '/home/agent3/lean/lift-check/even/twenty-four/'
j42 = json.load(open(base + 'final24.json'))['24']
j43 = json.load(open(base + 'final43.json'))['24']
B42 = sorted(list(j42['pairs']) * 2)
B43 = sorted(j43['elements'])
for name, B, n in (("section 42", B42, j42['n']), ("section 43", B43, j43['n'])):
    assert len(B) == 24
    cl3 = {}
    for b in B:
        cl3.setdefault(b % 3, []).append(b)
    big = [v for v in cl3.values() if len(v) == 20]
    assert len(big) == 1
    C = big[0]
    rest = [b for b in B if b % 3 != C[0] % 3]
    print("%s: n = %d = %s; B has classes modulo 3 of sizes %s; C (twenty) = %s; the four others: %s" % (name, n, zdef.factor(n), sorted((len(v) for v in cl3.values()), reverse=True), C, rest))
    for p in (5, 25, 7, 11):
        if n % p == 0:
            def cls(X):
                d = {}
                for b in X:
                    d[b % p] = d.get(b % p, 0) + 1
                return d
            cb, cc = cls(B), cls(C)
            print("   modulo %d: B %s; C %s; classes of Z_%d met by C: %d of %d; residues of the four others: %s" % (
                p, sorted(cb.values(), reverse=True), sorted(cc.values(), reverse=True), p, len(cc), p, [b % p for b in rest]))
    line, P = zdef.report(name + ", class of twenty", C, n, rng, floatcheck=True)
    print("   " + line)
    Z = P['Z']
    for q in (7, 11):
        wq = np.zeros(len(Z), dtype=bool)
        for d in P['ds']:
            if d % q == 0:
                wq |= P['B'][d]
        print("   signings of Z(C) bad at some divisor that is a multiple of %d: %d; signings outside F_0(C) bad at a divisor > 1 prime to 15: %d" % (
            q, int((Z & wq).sum()), int(sum(1 for _ in [0]) and (np.logical_or.reduce([P['B'][d] for d in P['ds'] if d > 1 and d % 3 and d % 5]) & ~P['F0']).sum())))
    res = parts.parts3(C, n, P)
    print("   " + parts.line3(res))
    if 'info' in res:
        tab = {}
        for c, sums, kinds in res['info']:
            key = (sums, tuple(sorted(kinds.items())))
            tab[key] = tab.get(key, 0) + 1
        for key in sorted(tab):
            print("      Y: class sums %s, pairs with unequal sums (s,t): kind E? %s: %d signings" % (key[0], list(key[1]), tab[key]))
    sys.stdout.flush()
