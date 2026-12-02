# Multisets of the row on Z_75 and Z_225 in which the union X u Z has one of the structures of T14's list at the
# SECOND level of 5 (two full groups, or one full group with further elements), Z marked at random; Y packed, or by
# the residues of X u Z, or so that Y u Z is a listed structure too. Every assertion of rrow.analyse.
import sys, random, time
from rfb import *
from rrow import analyse, line
seed = int(sys.argv[1]); budget = float(sys.argv[2])
random.seed(seed)
def lay25(groups):
    A = []
    for g, sizes in groups:
        for dgt, k in enumerate(sizes):
            A += [g + 5 * dgt] * k
    return A
listed = {
 '(4,4,2,2,2) at level 2': [(0, (4,4,2,2,2))], '(6,2,2,2,2) at level 2': [(0, (6,2,2,2,2))],
 '(5,1,1,1,1),(1,1,1,1,1)': [(0, (5,1,1,1,1)), (1, (1,1,1,1,1))],
 '(3,1,1,1,1) twice': [(0, (3,1,1,1,1)), (1, (3,1,1,1,1))],
 '(3,3,1,1,1),(1,1,1,1,1)': [(0, (3,3,1,1,1)), (1, (1,1,1,1,1))],
 '(4,2,2,2,2) + 2': [(0, (4,2,2,2,2)), (1, (2,0,0,0,0))],
 '(3,1,1,1,1),(1,1,1,1,1) + 2': [(0, (3,1,1,1,1)), (1, (1,1,1,1,1)), (2, (2,0,0,0,0))],
 '(2,2,2,2,2) + 4 equal': [(0, (2,2,2,2,2)), (1, (4,0,0,0,0))], '(2,2,2,2,2) + 2 + 2': [(0, (2,2,2,2,2)), (1, (2,2,0,0,0))],
 '(2,2,2,2,2) + 2, 2 in two groups': [(0, (2,2,2,2,2)), (1, (2,0,0,0,0)), (2, (2,0,0,0,0))],
 '(1,1,1,1,1) twice + 4 equal': [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (4,0,0,0,0))],
 '(1,1,1,1,1) twice + 2 + 2': [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (2,2,0,0,0))],
 'no full group (N_5 empty)': [(0, (4,4,2,2,0)), (1, (2,0,0,0,0))],
 '(1,1,1,1,1) + 9 (N_5 empty)': [(0, (1,1,1,1,1)), (1, (5,4,0,0,0))],
}
def crt2(a, b, q):
    # a modulo 3^k (q = 3^k), b modulo 25
    for x in range(a, q * 25, q):
        if x % 25 == b: return x
t0 = time.time(); k = 0
by = {}
mx = {}
while time.time() - t0 < budget:
    name = random.choice(list(listed))
    A = lay25(listed[name])
    u = random.randrange(1, 5); t = random.randrange(25)
    A = [(a * (1 + 5 * random.randrange(5)) * 1 + 0) % 25 for a in A] if False else A
    random.shuffle(A)
    if random.random() < 0.5:
        A.sort()   # Z = the four largest residues: whole subclasses where possible
        if random.random() < 0.5: A.reverse()
    Xr, Zr = A[:10], A[10:]
    mode = random.random()
    if mode < 0.3:
        c = random.choice(Zr); Yr = [c] * 10
    elif mode < 0.45:
        c = random.choice(Xr); Yr = [c] * 10
    elif mode < 0.7:
        # Y u Z a listed structure too, if Z fits into it
        Yr = None
        for attempt in range(40):
            A2 = lay25(listed[random.choice(list(listed))])
            rest = list(A2)
            ok = True
            for z in Zr:
                if z in rest: rest.remove(z)
                else: ok = False; break
            if ok: Yr = rest; break
        if Yr is None: Yr = [random.choice(A) for _ in range(10)]
    else:
        Yr = [random.choice(A) for _ in range(10)]
    n = random.choice([75, 75, 225])
    q = n // 25
    def three(cl, i):
        if q == 3: return cl
        return cl + 3 * random.choice([0, 0, 1, 2]) if random.random() < 0.5 else cl + 3 * (i % 3 if random.random() < 0.5 else 0)
    B = [crt2(three(0, i), r, q) for i, r in enumerate(Xr)] + [crt2(three(1, i), r, q) for i, r in enumerate(Yr)] + [crt2(three(2, i), r, q) for i, r in enumerate(Zr)]
    o = analyse(B, n)
    k += 1
    key = (name, 'N_5 empty' if o['XZ_n5'] == 0 else 'N_5 not empty, first live level %s' % o['XZ_i1'])
    v = by.setdefault(key, [0, 0, 0, 0, 0])
    v[0] += 1; v[1] = max(v[1], o['XZ_n5']); v[2] = max(v[2], o['XZ_Wt']); v[3] = max(v[3], o['SX']); v[4] = max(v[4], o['XZ_n5_w252'])
    for kk in ('Sp', 'SX', 'SY', 'SZD', 'XZ_Wt', 'YZ_Wt', 'XZ_n5_w252', 'YZ_n5_w252', 'SZD_max_per_theta1', 'IIIo', 'NP'):
        if kk not in mx or o[kk] > mx[kk][0]: mx[kk] = (o[kk], n, sorted(B))
print('seed %d: %d multisets of the row on Z_75 and Z_225, each over all 16777216 signings and every divisor; no assertion failed' % (seed, k))
print('  by the structure of X u Z at 25 (multisets; largest |N_5|; largest Wt; largest |S_X|; most signings of weight 252 in N_5):')
for key in sorted(by):
    print('   %s; %s: %s' % (key[0], key[1], by[key]))
for kk in sorted(mx):
    print('  largest %s: %d on Z_%d %s' % (kk, mx[kk][0], mx[kk][1], mx[kk][2]))
print('seconds %.0f' % (time.time() - t0))
