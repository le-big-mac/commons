# Second look.  A count against Remark W20'': a class C of sixteen with 3-split (10,4,2) for which NO level of 5 is live
# has |II(C) \ F_0(C)| <= 1680 and |(II(C) u III(C)) \ F_0(C)| <= 2160 (so |Z(C)| <= 2160).
# Annealing on |(II u III) \ F_0| over such classes (the referee's counter rf.analyse16, every divisor).
# On moduli with one level of 5 the residues modulo 5 are drawn from four classes; on moduli with 25 every state with a
# live level of 5 is thrown away.  ASSERTED for every class visited: the two bounds, and |Z(C)| <= 2160.
# usage: rf2_w2.py seed seconds modulus
import sys, time, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

seed = int(sys.argv[1]); secs = float(sys.argv[2]); n = int(sys.argv[3])
rng = np.random.default_rng(seed)
k = rf.v3(n); n0 = n // 3 ** k
primes = []
q = n0
for p in (5, 7, 11, 13):
    a = 0
    while q % p == 0: q //= p; a += 1
    if a: primes.append(p ** a)
assert q == 1 and primes[0] % 5 == 0
sp = (10, 4, 2)

def crt2(a, m, b, nn):
    return (a + m * (((b - a) * pow(m, -1, nn)) % nn)) % (m * nn)

def live5(C):
    i = 1
    while n % 5 ** i == 0:
        g = {}
        for b in C: g.setdefault(b % 5 ** (i - 1), set()).add(b % 5 ** i)
        if any(len(x) == 5 for x in g.values()): return True
        i += 1
    return False

def value(state):
    C = []
    for (sz, cls, dig, res) in state:
        x = cls + sum(d * 3 ** (l + 1) for l, d in enumerate(dig))
        m = 3 ** k
        for pa, r in zip(primes, res):
            x = crt2(x, m, r, pa); m *= pa
        C += [x] * sz
    return C

def draw(j, allowed):
    if j == 0 and allowed is not None: return int(allowed[int(rng.integers(len(allowed)))])
    return int(rng.integers(primes[j]))

def move4(st):
    # as move, but the residues modulo 5 are only swapped between two pairs, and no pair is broken
    new = [[u[0], u[1], list(u[2]), list(u[3])] for u in st]
    u = new[int(rng.integers(len(new)))]; r = rng.random()
    if r < 0.45: u[2][int(rng.integers(k - 1))] = int(rng.integers(3))
    elif r < 0.7:
        j = int(rng.integers(1, len(primes))); u[3][j] = int(rng.integers(primes[j]))
    else:
        v = new[int(rng.integers(len(new)))]; u[3][0], v[3][0] = v[3][0], u[3][0]
    return new

def start(allowed):
    st = []
    for ci, s in enumerate(sp):
        for _ in range(s // 2):
            st.append([2, ci, [int(rng.integers(3)) for _ in range(k - 1)], [draw(j, allowed) for j in range(len(primes))]])
    return st

def move(st, allowed):
    new = [[u[0], u[1], list(u[2]), list(u[3])] for u in st]
    for _ in range(1 if rng.random() < 0.7 else 2):
        u = new[int(rng.integers(len(new)))]
        r = rng.random()
        if r < 0.45 and k > 1:
            u[2][int(rng.integers(k - 1))] = int(rng.integers(3))
        elif r < 0.9:
            j = int(rng.integers(len(primes))); u[3][j] = draw(j, allowed)
        else:
            v = new[int(rng.integers(len(new)))]
            if v[1] == u[1]: u[2] = list(v[2])
            u[3] = list(v[3]) if rng.random() < 0.5 else u[3]
    if rng.random() < 0.03:
        j = int(rng.integers(len(new)))
        if new[j][0] == 2:
            u = new[j]; new[j] = [1, u[1], list(u[2]), list(u[3])]; new.append([1, u[1], list(u[2]), list(u[3])])
    return new

t0 = time.time(); best = (-1, None, None); evals = 0; starts = 0; thrown = 0; fails = 0; bestII = 0
while time.time() - t0 < secs:
    allowed = None
    st = start(allowed); starts += 1
    deal = [int(t) for t in rng.permutation([0, 0, 1, 1, 2, 2, 3, 3])]
    for u, d5 in zip(st, deal): u[3][0] = d5        # the classes modulo 5 of C: (4,4,4,4), two pairs each
    C = value(st)
    if live5(C): thrown += 1; continue
    r = rf.analyse16(C, n, rng)
    if r['sp'] != sp: continue
    cur = r['XIIuIII']; temp = 30.0; stall = 0
    while time.time() - t0 < secs and stall < 400:
        st2 = move4(st); C2 = value(st2)
        if live5(C2): thrown += 1; stall += 1; continue
        r2 = rf.analyse16(C2, n, rng); evals += 1
        if r2['sp'] != sp: continue
        ok = r2['nII'] <= 1680 and r2['XIIuIII'] <= 2160 and r2['Z'] <= 2160 and r2['nIII'] <= 480
        if not ok:
            fails += 1; print('FAILURE of Remark W20\'\':', dict(II=r2['nII'], III=r2['nIII'], U=r2['XIIuIII'], Z=r2['Z']), n, C2, flush=True)
        f = rf.check16(r2)
        if f: fails += 1; print('FAILURE', f, n, C2, flush=True)
        x = r2['XIIuIII']; bestII = max(bestII, r2['nII'])
        if x > best[0]: best = (x, C2, dict(II=r2['nII'], III=r2['nIII'], Np=r2['nNp'], Z=r2['Z'], X=r2['X']))
        if x >= cur or rng.random() < math.exp((x - cur) / temp):
            stall = 0 if x > cur else stall + 1
            st, cur = st2, x
        else:
            stall += 1
        temp = max(2.0, temp * 0.995)
print("3-split (10,4,2) whose classes modulo 5 are (4,4,4,4) on Z_%d: %d classes counted, %d starts, %d states with a live level of 5 thrown away, %d seconds; largest |(II u III) \\ F_0| = %d against 2160; largest |II \\ F_0| = %d against 1680; failures: %d" % (n, evals, starts, thrown, time.time() - t0, best[0], bestII, fails))
print('   the largest:', best[2], 'C =', best[1])
