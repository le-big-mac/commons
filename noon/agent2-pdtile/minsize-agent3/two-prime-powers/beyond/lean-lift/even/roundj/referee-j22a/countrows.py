# Referee j22a: an exact counter from the definition, and counts of multisets that the final
# texts name with their counts.  Integers only.
#
# The criterion (mine; read by nobody).  For d | n and a primitive d-th root of unity z the sum
# S = sum_b e_b z^b lies in Z[z] = Z[x]/Phi_d(x).  Write d = prod p^a.  Z[x]/Phi_d is isomorphic
# to the tensor product over p of Z[y_p]/Phi_(p^a)(y_p) by x -> prod y_p (a product of primitive
# p^a-th roots is a primitive d-th root; both rings are free of rank phi(d) and the map is onto),
# so x^b -> tensor of y_p^(b mod p^a).  In Z[y]/Phi_(p^a), with f = (p-1)p^(a-1): y^j is a basis
# vector for j < f, and y^(f+s) = -sum_(t<p-1) y^(t p^(a-1) + s) for 0 <= s < p^(a-1), because
# Phi_(p^a)(y) = sum_(t<p) y^(t p^(a-1)).  So S = 0 exactly if the integer vector
# sum_b e_b v_b is 0, v_b the tensor of these coordinate vectors.  The sum vanishes at one
# primitive d-th root exactly if at all of them (the e_b are integers).  The signings are met
# in two halves: for every divisor, the left half sums and the negated right half sums are
# matched as whole integer vectors (no hashing to a smaller value), and one bit a signing is kept.
import re, sys, random, itertools
import numpy as np
from math import comb

E = '/home/agent3/lean/lift-check/even/'

def factor(d):
    f = []; p = 2
    while p * p <= d:
        if d % p == 0:
            a = 0
            while d % p == 0:
                d //= p; a += 1
            f.append((p, a))
        p += 1
    if d > 1: f.append((d, 1))
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n):
        ds = [x * p ** k for x in ds for k in range(a + 1)]
    return sorted(ds)

def vec(b, fac):
    """sparse coordinate vector of x^b in the tensor basis: dict index-tuple -> integer"""
    cur = {(): 1}
    for p, a in fac:
        q = p ** a; f = (p - 1) * p ** (a - 1); j = b % q
        if j < f:
            comp = {j: 1}
        else:
            s = j - f
            comp = {t * p ** (a - 1) + s: -1 for t in range(p - 1)}
        cur = {k + (i,): c * ci for k, c in cur.items() for i, ci in comp.items()}
    return cur

def matrix(B, d):
    """rows: the elements of B; columns: the different nonzero coordinate columns"""
    fac = factor(d)
    res = sorted(set(b % d for b in B))
    vs = {r: vec(r, fac) for r in res}
    cols = {}
    for t, r in enumerate(res):
        for k, c in vs[r].items():
            cols.setdefault(k, [0] * len(res))[t] = c
    distinct = sorted(set(tuple(c) for c in cols.values() if any(c)))
    V = np.array(distinct, dtype=np.int16).T.reshape(len(res), len(distinct))   # len(res) x r
    idx = {r: t for t, r in enumerate(res)}
    return np.array([V[idx[b % d]] for b in B], dtype=np.int16).reshape(len(B), len(distinct))

def half(Vh):
    """all signed sums of the rows of Vh; row number = the signing as bits (bit i set: sign -1)"""
    S = np.zeros((1, Vh.shape[1]), dtype=np.int16)
    for i in range(Vh.shape[0]):
        S = np.concatenate([S + Vh[i], S - Vh[i]], axis=0)
    return S

def count(B, n, want_d=()):
    B = [b % n for b in B]
    m = len(B); h = m // 2
    bad = np.zeros((2 ** h, 2 ** (m - h)), dtype=bool)
    per = {}
    for d in divisors(n):
        V = matrix(B, d)
        if V.shape[1] == 0:
            # every coordinate column is zero: cannot be (x^b is never 0); guard
            raise AssertionError('empty matrix at d = %d' % d)
        SL = half(V[:h]); SR = -half(V[h:])
        table = {}
        for j in range(SR.shape[0]):
            table.setdefault(SR[j].tobytes(), []).append(j)
        cnt = 0
        for i in range(SL.shape[0]):
            js = table.get(SL[i].tobytes())
            if js:
                bad[i, js] = True; cnt += len(js)
        per[d] = cnt
    return int(bad.sum()), per

# ---------- a test of the counter against another exact method, on small cases ------------
def polydivexact(num, den):
    num = num[:]; out = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]
        assert c % den[-1] == 0
        c //= den[-1]; out[i] = c
        for k, dk in enumerate(den):
            num[i + k] -= c * dk
    assert not any(num)
    return out
_phi = {}
def cyclo(d):
    if d not in _phi:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydivexact(num, cyclo(e))
        _phi[d] = num
    return _phi[d]
def rem_power(b, d):
    P = cyclo(d); deg = len(P) - 1
    r = [0] * deg
    if deg == 0: return ()
    r[0] = 1
    if deg == 1 and d == 1:
        return (1,)
    for _ in range(b % d):
        top = r[-1]; r = [0] + r[:-1]
        if top:
            for k in range(deg):
                r[k] -= top * P[k]
    return tuple(r)
def brute(B, n):
    m = len(B); badset = set()
    for d in divisors(n):
        rs = [rem_power(b, d) for b in B]
        for sg in itertools.product((1, -1), repeat=m):
            if all(sum(s * r[k] for s, r in zip(sg, rs)) == 0 for k in range(len(rs[0]))):
                badset.add(sg)
    return len(badset)
rng = random.Random(2212)
tests = 0; maxbad = 0
for n in (9, 15, 21, 27, 45, 63, 75, 105, 135, 147, 225, 315):
    for _ in range(14):
        m = rng.choice((4, 6, 7, 8, 9, 10))
        vals = [rng.randrange(n) for _ in range(rng.randrange(2, 6))]
        B = [rng.choice(vals) if rng.random() < 0.75 else rng.randrange(n) for _ in range(m)]
        a, _per = count(B, n); b = brute(B, n)
        assert a == b, (B, n, a, b)
        tests += 1; maxbad = max(maxbad, a)
print('test of the counter against remainders modulo the cyclotomic polynomial, every signing and divisor:',
      tests, 'multisets of 4 to 10 elements on 12 moduli, no difference; largest count met', maxbad)

# ---------- the multisets, cut from the files -------------------------------------------
def norm(s): return re.sub(r'\s+', ' ', s)
def rd(p): return norm(open(p, encoding='utf-8').read())
def ints(s): return [int(x) for x in re.findall(r'\d+', s)]
def first_split(B, n):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for b in B: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return tuple(sorted(cl.values(), reverse=True)), j
        j += 1
    return (len(B),), None
def one(pat, text, name):
    ms = list(re.finditer(pat, text))
    assert len(ms) == 1, (name, len(ms))
    return ms[0]
cases = []
t = rd(E + 'round22/r1444/result.final.md')
m = one(r'\(`named\.out`, Z_(\d+)\)\. \[([0-9, ]+)\]: (\d+) bad signings; (\d+) outside F_0', t, 'R1444')
cases.append(('R1444 (14,4,4), "The planner\'s two multisets", the first', ints(m.group(2)), int(m.group(1)), int(m.group(3)), int(m.group(4))))
t = rd(E + 'round22/r1264/result.final.md')
m = one(r'\*\*(\d+)\*\* \((\d+) outside F_0 [^)]*\): \*\*the second referee\'s multiset\*\*, two elements at each of ([0-9, ]+) on Z_(\d+)', t, 'R1264')
cases.append(('R1264 (12,6,4), Remark L, the second referee\'s multiset', ints(m.group(3)) * 2, int(m.group(4)), int(m.group(1)), int(m.group(2))))
t = rd(E + 'round22/r1084/result.final.md')
m = one(r'\*\*(\d+)\*\* on Z_(\d+) = [^,]*, by the multiset with two elements at each of ([0-9, ]+), and \*\*(\d+)\*\* on Z_(\d+) = [^,]*, with two elements at each of ([0-9, ]+) \(', t, 'R1084')
cases.append(('R1084 (10,8,4), Remark L, on Z_8505', ints(m.group(3)) * 2, int(m.group(2)), int(m.group(1)), None))
cases.append(('R1084 (10,8,4), Remark L, on Z_93555', ints(m.group(6)) * 2, int(m.group(5)), int(m.group(4)), None))
t = rd(E + 'round22/r1066/result.final.md')
m = one(r'The eleven pairs at \[([0-9, ]+)\] on Z_(\d+) = [^ ]* \(each element twice\) have \*\*(\d+)\*\* bad signings', t, 'R1066')
cases.append(('R1066 (10,6,6), Remark B', ints(m.group(1)) * 2, int(m.group(2)), int(m.group(3)), None))
t = rd(E + 'round22/r886/result.final.md')
m = one(r'the eleven pairs on Z_(\d+) = [^ ]* at \[([0-9, ]+)\] \(each element twice\) have \*\*(\d+) bad signings\*\*, (\d+) =', t, 'R886')
cases.append(('R886 (8,8,6), Remark X', ints(m.group(2)) * 2, int(m.group(1)), int(m.group(3)), int(m.group(4))))
t = rd(E + 'roundj/brief-j-COMMON.md')
m = one(r'the eleven pairs at \[([0-9, ]+)\] on Z_93555 = [^ ]* have (\d+) \(section 38', t, 'box')
cases.append(('the box\'s multiset (the other referee\'s; here as a known value put through my counter)', ints(m.group(1)) * 2, 93555, int(m.group(2)), None))

only = sys.argv[1:]
for k, (name, B, n, said, said_out) in enumerate(cases):
    if only and str(k) not in only:
        continue
    assert len(B) == 22, (name, len(B))
    sp, lev = first_split(B, n)
    tot, per = count(B, n)
    z = per[1]
    assert z == comb(22, 11)
    print('%s: modulus %d (%d divisors); first split %s at level %s of 3; bad signings %d of %d; of sum 0: %d; outside: %d; the text has %d%s -> %s'
          % (name, n, len(divisors(n)), sp, lev, tot, 2 ** 22, z, tot - z, said,
             (' and %d outside' % said_out) if said_out else '',
             'SAME' if tot == said and (said_out is None or said_out == tot - z) else 'DIFFERENT'))
    sys.stdout.flush()
