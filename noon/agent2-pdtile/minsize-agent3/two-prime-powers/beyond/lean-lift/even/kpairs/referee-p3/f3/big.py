import sys, time, random
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f3')
from rf import *
import rf
t0 = time.time()
def crt(c3, c5, c7=None, L=None):
    return next(x for x in range(L) if x % 3 == c3 and x % 5 == c5 and (c7 is None or x % 7 == c7))
def rep(name, o):
    keys = ['K', 'Kb', 'ET', 'ER', 'Kp', 't1', 'u3', 'K3p', 'K3pp', 'f', 'g1', 'g2', 'crossed', 'gam', 'KFG']
    print(name, '|', ', '.join('%s=%s' % (k, o[k]) for k in keys if k in o), '| K3(D)=', o['K'] - o['Kb'], flush=True)

# 0. the weighted evaluator against the one with every sign separate, on small random decorations
rng = random.Random(5); nval = 0
for it in range(60):
    L = rng.choice([15, 45, 63, 105, 135])
    at = [(3 * rng.randrange(L // 3) + 1, 1), (3 * rng.randrange(L // 3) + 1, 1), (3 * rng.randrange(L // 3) + 2, 1), (3 * rng.randrange(L // 3) + 2, 1)]
    at += [(3 * rng.randrange(L // 3), rng.choice([1, 2, 2, 3])) for _ in range(rng.randrange(1, 4))]
    o1 = analyze(L, at, 'validation grouped'); o2 = analyze(L, expand(at), 'validation separate')
    assert all(o1[k] == o2[k] for k in o1), (L, at)
    nval += 1
print('weighted evaluator = separate-sign evaluator on', nval, 'random decorations (all output fields equal)', flush=True)

# B1. Z_15, 24 elements, n_1 = n_2 = 10: at the all-plus signing v_3 = v_1 + 30 = v_5  (v_3 in A)
B1 = [(crt(1, 1, L=15), 6), (crt(1, 2, L=15), 4), (crt(0, 2, L=15), 2), (crt(2, 3, L=15), 6), (crt(2, 4, L=15), 4), (crt(0, 4, L=15), 2)]
c0 = dict(C)
o = analyze(15, B1, 'B1: v_3 in A, Z_15, 24 elements'); rep('B1', o)
print('   clause counters: v_3 in A:', C['dec with v_3 in A (clause used)'] - c0.get('dec with v_3 in A (clause used)', 0), ' T2(b) refined equality:', C['T2(b) refined equality'] - c0.get('T2(b) refined equality', 0), ' T2(b) plain equality:', C['T2(b) equality'] - c0.get('T2(b) equality', 0), flush=True)

# B4. Z_45: two pairs congruent modulo 9 only, over 3*B1.  D' = B1 has v_3(D') = v_5(D') at a signing; 5 does not divide f.
B4 = [(1, 1), (10, 1), (2, 1), (20, 1)] + [(3 * x, m) for x, m in B1]
c0 = dict(C)
o = analyze(45, B4, 'B4: pairs mod 9 over 3*B1, Z_45, 28 elements'); rep('B4', o)
cc = Fraction(1, 4)
print('   side form (NOT claimed) K3(D) <= t1+u3+K3(D\')/4 :', o['K'] - o['Kb'], '<=', o['t1'] + o['u3'] + cc * o['K3p'], ':', o['K'] - o['Kb'] <= o['t1'] + o['u3'] + cc * o['K3p'])
print('   Proposition 5: K3(D) =', o['K'] - o['Kb'], ' E#T + K3(D\'\')/4 =', o['ET'] + o['K3pp'] / 4, ' Theorem 2 (a) bound for K3:', o['t1'] + o['u3'] + cc * (o['Kp'] - 1), flush=True)

# B2. Z_105, 20 elements: W = {70,70},{35,35}; D_0 with class sums -4 (mod 5) and -2 (mod 7) at the all-minus signing:
#     v_15 is new at 15 and equals v_7 (a value new at 3m that is in A)
cells = [(1, 1, 2), (1, 2, 1), (2, 2, 1), (2, 3, 2), (3, 4, 2), (3, 5, 1), (4, 5, 1), (4, 6, 2), (1, 0, 1), (2, 0, 1), (3, 0, 1), (4, 0, 1)]
B2 = [(70, 1), (70, 1), (35, 1), (35, 1)] + [(crt(0, c5, c7, L=105), m) for (c5, c7, m) in cells]
c0 = dict(C)
o = analyze(105, B2, 'B2: new value at 15 in A, Z_105, 20 elements'); rep('B2', o)
print('   clause counters: new value at 3m in A:', C['dec with new value at 3m in A (clause used)'] - c0.get('dec with new value at 3m in A (clause used)', 0), ' v_3 in A:', C['dec with v_3 in A (clause used)'] - c0.get('dec with v_3 in A (clause used)', 0), flush=True)
print('   u_3 =', o['u3'], ' E#T - 1/8 =', o['ET'] - Fraction(1, 8), ' (K(F mod 35)-1)/4 =', (o['KFG'] - 1) / 4, flush=True)

# B3. gamma > 0 (Proposition 4 (iii)): single signings only (79 elements; the full count is out of reach of enumeration)
L = 105
a, a2, b, b2 = 70, 1, 50, 56
cells = [(1, 1, 9), (2, 2, 10), (3, 3, 10), (4, 4, 10), (1, 5, 4), (2, 5, 4), (0, 5, 2), (3, 6, 4), (4, 6, 4), (0, 6, 2)]
D0 =[(crt(0, c5, c7, L=105), m) for (c5, c7, m) in cells]
from math import gcd
g1 = gcd(gcd(35, b - a), b2 - a2); g2 = gcd(gcd(35, b - a2), b2 - a)
print('B3: layer', (a, a2, b, b2), 'g1, g2 =', g1, g2, ' D_0 groups:', D0, ' r =', 4 + sum(m for _, m in D0))
res = [a, a2, b, b2] + [x for x, _ in D0]
def values(signsW):
    S = np.array([list(signsW) + [m for _, m in D0]], dtype=np.float64)   # D_0 all plus
    ev = evalat(S, res, [1] * len(res), L)
    r = 4 + sum(m for _, m in D0)
    A = {int(ev[d][1][0]) for d in divisors(L) if d % 3 and ev[d][0][0] and (int(ev[d][1][0]) - r) % 2 == 0}
    T = {int(ev[d][1][0]) for d in divisors(L) if d % 3 == 0 and d % 9 and ev[d][0][0] and (int(ev[d][1][0]) - r) % 2 == 0} - A
    evF = evalat(S, [x % 35 for x in res], [-1, -1, 0, 0] + [1] * len(D0), 35)
    VF = {m: int(evF[m][1][0]) for m in divisors(35) if evF[m][0][0]}
    return A, T, VF, {d: int(ev[d][1][0]) for d in divisors(L) if ev[d][0][0]}
for name, sg in (('pattern 2 (e_a=+, e_a\'=-, e_b=e_a, e_b\'=e_a\')', (1, -1, 1, -1)), ('pattern 3 (e_b=e_a\', e_b\'=e_a)', (1, -1, -1, 1))):
    A, T, VF, vals = values(sg)
    print('   ', name, ': values of D by divisor', vals, ' A =', sorted(A), ' T =', sorted(T), ' values of F~ by divisor of 35:', VF, flush=True)
print('seconds', round(time.time() - t0, 1)); print('FAILS', len(FAILS))
for f in FAILS[:10]: print('  ', f)
for k in sorted(C):
    if not k.startswith('chk:'): print(k, C[k])
