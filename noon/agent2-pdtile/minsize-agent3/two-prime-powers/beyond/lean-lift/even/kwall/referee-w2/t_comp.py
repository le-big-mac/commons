# Composite m (d = 105, m = 35): decorations with E_1 not empty (W2 found none), and Proposition 1 (i), (ii) and the
# base weight on perturbations of them and of decorations on the axes of Z_35.
# usage: t_comp.py SEED SECONDS
import random, sys, time
from ev import *
from chk import *

seed, budget = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
m, d = 35, 105
C5 = [y for y in range(35) if y % 7 == 1]          # a coset of the subgroup of order 5
C7 = [y for y in range(35) if y % 5 == 1]          # a coset of the subgroup of order 7; they meet in z = 1
z = 1


def dec(spec):
    return [crt3(t, y, m) for t, y in spec]


X1 = dec([(1, y) for y in C5 if y != z] + [(1, y) for y in C7 if y != z] + [(2, z), (2, z), (0, z), (0, z)])
X2 = dec([(1, y) for y in C5 if y != z] + [(2, y) for y in C7 if y != z] + [(0, y) for y in C5 if y != z])
X3 = dec([(1, y) for y in C5 if y != z] + [(2, y) for y in C7 if y != z] + [(0, y) for y in C7 if y != z])
# axes through 0: C5' = multiples of 7, C7' = multiples of 5
A5 = [y for y in range(1, 35) if y % 7 == 0]
A7 = [y for y in range(1, 35) if y % 5 == 0]
X4 = dec([(1, y) for y in A5] + [(2, y) for y in A7] + [(0, y) for y in A5])
X5 = dec([(1, y) for y in A5] + [(2, y) for y in A7] + [(0, y) for y in A7])
X6 = dec([(1, y) for y in A5] + [(1, y) for y in A7] + [(2, 0), (2, 0)])
X7 = dec([(0, y) for y in A5 + A7] + [(1, A5[0]), (2, A5[0]), (1, A7[0]), (2, A7[0])])
named = [('X1', X1), ('X2', X2), ('X3', X3), ('X4', X4), ('X5', X5), ('X6', X6), ('X7 (W2 kind: axes, copies)', X7)]
fails, stats = [], {}
for name, D in named:
    n = [sum(1 for b in D if b % 3 == t) for t in range(3)]
    rec = check(D, d, fails, stats, 'named')
    print(name, 'D =', sorted(D), 'on Z_105, r =', len(D), 'layers', (n[1], n[2]), ' P(E0) =', rec['pE0'], ' P(E1) =', rec['pE1'],
          ' P(E)/base weight =', rec['ratio_base'], ' rhs of (i):', rec.get('rhs_i'))
sys.stdout.flush()
seen = set()
best = (Fr(0), None)
best1 = (Fr(0), None)
while time.time() - t0 < budget:
    D = list(rng.choice(named)[1])
    for _ in range(rng.choice([0, 1, 1, 2, 2, 3, 4])):
        mv = rng.random()
        i = rng.randrange(len(D))
        t, y = D[i] % 3, D[i] % m
        if mv < 0.3:
            D[i] = crt3(rng.randrange(3), y, m)
        elif mv < 0.5:
            D[i] = crt3(t, rng.choice(A5 + A7 + C5 + C7 + [0]), m)
        elif mv < 0.7:
            D.append(D[i])
        elif mv < 0.85 and len(D) > 4:
            D.pop(i)
        else:
            D.append(crt3(rng.randrange(3), rng.randrange(m), m))
    n1 = sum(1 for b in D if b % 3 == 1)
    n2 = sum(1 for b in D if b % 3 == 2)
    if n1 % 2 or n2 % 2 or len(D) > 16:
        continue
    key = tuple(sorted(D))
    if key in seen:
        continue
    seen.add(key)
    rec = check(D, d, fails, stats, 'perturbed')
    pE = rec['pE0'] + rec['pE1']
    if pE > best[0]:
        best = (pE, (sorted(D), str(rec['pE0']), str(rec['pE1'])))
    if rec['pE1'] > best1[0]:
        best1 = (rec['pE1'], (sorted(D), str(rec['pE0']), str(rec['pE1'])))
print('seed', seed, 'seconds', round(time.time() - t0), 'different perturbed decorations', len(seen))
show(stats, fails)
print('largest P(E):', best)
print('largest P(E1):', best1)
