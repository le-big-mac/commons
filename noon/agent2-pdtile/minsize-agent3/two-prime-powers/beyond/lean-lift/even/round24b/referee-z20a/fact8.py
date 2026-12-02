# Referee z20a: Fact 8 and the planner's multiset, by my own counter (zdef.py), with the floating-point control at every divisor.
import sys, json
import numpy as np
import zdef, parts

rng = np.random.default_rng(20261201)


def crt2(a, ma, b, mb):
    for x in range(a, ma * mb, ma):
        if x % mb == b:
            return x
    raise ValueError


# the planner's construction: data copied from round24/plan/climb25.py (REC and r25a); C = [crt(r81, r25)] on Z_2025
r25a = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15, (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,
        (45270, 0): 20, (45270, 1): 22, (66912, 0): 20, (66912, 1): 22, (55557, 0): 3, (55557, 1): 3, (42759, 0): 3, (42759, 1): 3,
        (17205, 0): 4, (17205, 1): 4, (79602, 0): 4, (79602, 1): 4}
keys = sorted(r25a)
plan = sorted(crt2((p // 3) % 81, 81, r25a[(p, k)], 25) for p, k in keys)

A = [1717, 5654, 5654, 5879, 5879, 7503, 7503, 9020, 9420, 9550, 10203, 10203, 10360, 10507, 11980, 12127, 12422, 12790, 12822, 13462]
Bm = [209, 209, 515, 640, 787, 915, 1045, 1082, 1450, 1482, 1698, 1698, 1717, 1833, 1833, 1855, 2002, 2122, 2819, 2819]
Cm = [261, 978, 978, 1677, 1677, 2115, 2430, 3027, 3027, 4375, 5931, 6076, 8346, 8750, 9078, 9078, 10451, 10620, 10935, 14016]
Dm = [10, 25, 27, 27, 27, 27, 55, 101, 101, 101, 101, 101, 101, 145, 153, 153, 153, 153, 175, 190]
sets = [("Fact 8 (a)", A, 14175), ("Fact 8 (b)", Bm, 2835), ("Fact 8 (c)", Cm, 14175), ("Fact 8 (d)", Dm, 225), ("planner (climb25 data)", plan, 2025)]
print("planner's multiset as built from climb25.py's data: %s; Fact 8 (a) modulo 2025, sorted: %s; equal: %s" % (plan, sorted(x % 2025 for x in A), plan == sorted(x % 2025 for x in A)))
which = sys.argv[1:] 
for name, C, n in sets:
    if which and not any(w in name for w in which):
        continue
    line, P = zdef.report(name, C, n, rng, floatcheck=True)
    print(line)
    for p in (5, 25, 7, 11):
        if n % p == 0:
            cls = {}
            for b in C:
                cls[b % p] = cls.get(b % p, 0) + 1
            print("   classes modulo %d: %s" % (p, sorted(cls.values(), reverse=True)))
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
