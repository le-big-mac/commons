# Search against Lemma E666 and Theorem M: multisets of eighteen elements with classes (6,6,6) modulo 3.
# Every multiset that is looked at is counted exactly (ref18core.analyse) and every clause is ASSERTED on it:
#   cover Bad \ F0 in E u S' u (III \ F0) u N', |E| = 7184, E in II; (1) 2|S'| <= n1 n2 + n1 n3 + n2 n3; n_c in {0,4,6,8};
#   (2)-(6) |S'| <= 8, 32, 66, 66, 66 if B is one full group of a heavy structure at its first splitting level of 5;
#   (7) |S'| + |N'| <= 552; |III \ F0| <= 1248; outside F0 <= 8984; and (Lemma N18 as stated, as used in (7))
#   |N'| <= 544, 512, 482, 480, 484 under the heavy structures, <= 288 if 168 < |N_5 \ F0| <= 256, <= 456 if <= 168.
# usage: srch666.py MODULUS OBJECTIVE SEED SECONDS [START]
#   OBJECTIVE: sum (|S'|+|N'|), sp (|S'| first), bad (all bad signings), spfix:S (|S'| with the sizes modulo 5 held at S)
import sys, time, json
import numpy as np
from ref18core import analyse, factor

n = int(sys.argv[1])
obj = sys.argv[2]
seed = int(sys.argv[3])
secs = float(sys.argv[4])
start = sys.argv[5] if len(sys.argv) > 5 else 'mix'
rng = np.random.default_rng(seed)
fac = factor(n)
assert fac[0][0] == 3
pp = [p ** k for p, k in fac]          # prime powers; pp[0] is the power of 3
HEAVY = {(4, 4, 4, 4, 2): (8, 544), (6, 4, 4, 2, 2): (32, 512), (6, 6, 2, 2, 2): (66, 482), (8, 4, 2, 2, 2): (66, 480),
         (10, 2, 2, 2, 2): (66, 484)}
fixs = None
if obj.startswith('spfix:'):
    fixs = tuple(int(x) for x in obj.split(':')[1].split(','))


def crt(co):
    x, mod = 0, 1
    for r, q in zip(co, pp):
        while x % q != r:
            x += mod
        mod *= q
    return x


def five_structure(B):
    """sizes of the classes at the first level of 5 at which B meets more than one class (None if never)."""
    a = dict(fac).get(5, 0)
    for i in range(1, a + 1):
        cl = {}
        for b in B:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True))
    return None


stats = {}
ranges = {}
nseen = 0
cache = {}


def look(state):
    global nseen
    B = sorted(crt(co) for co in state)
    key = tuple(B)
    if key in cache:
        return cache[key]
    r = analyse(B, n)
    nseen += 1
    assert r['split'] == (6, 6, 6), B
    assert r['cover'] and r['E'] == 7184 and r['E_in_II'], (B, r)
    n1, n2, n3 = r['nc']
    assert all(x in (0, 4, 6, 8) for x in r['nc']), (B, r)
    assert 2 * r['Sp'] <= n1 * n2 + n1 * n3 + n2 * n3, (B, r)
    assert r['Sp'] + r['Np'] <= 552, (B, r)
    assert r['III_out'] <= 1248, (B, r)
    assert r['out'] <= 8984 and r['bad'] <= 57604, (B, r)
    s = five_structure(B)
    if s in HEAVY:
        assert r['Sp'] <= HEAVY[s][0], (B, r)
        assert r['Np'] <= HEAVY[s][1], (B, r)
    if r['N5_out'] > 256:
        assert s in HEAVY, (B, r, s)
    elif r['N5_out'] > 168:
        assert r['Np'] <= 288, (B, r)
    else:
        assert r['Np'] <= 456, (B, r)
    if sorted(r['nc']) == [8, 8, 8]:
        assert s in ((6, 3, 3, 3, 3), (5, 4, 3, 3, 3), (4, 4, 4, 3, 3)) and r['N5_out'] == 0, (B, r, s)   # the referee's remark
    rk = 'N5>256' if r['N5_out'] > 256 else ('168<N5<=256' if r['N5_out'] > 168 else 'N5<=168')
    for dct, k in ((stats, s if (s in HEAVY) else 'other'), (ranges, rk)):
        st = dct.setdefault(k, dict(cnt=0, Sp=0, Np=0, sum=0, bad=0, bSp=None, bsum=None, nv={}))
        st['cnt'] += 1
        if r['Sp'] > st['Sp']:
            st['Sp'] = r['Sp']; st['bSp'] = (B, r['Sp'], r['Np'], r['nc'])
        st['Np'] = max(st['Np'], r['Np'])
        if r['Sp'] + r['Np'] > st['sum']:
            st['sum'] = r['Sp'] + r['Np']; st['bsum'] = (B, r['Sp'], r['Np'], r['nc'])
        st['bad'] = max(st['bad'], r['bad'])
        nv = tuple(sorted(r['nc'], reverse=True))
        st['nv'][nv] = max(st['nv'].get(nv, 0), r['Sp'])
    if obj == 'sum':
        val = r['Sp'] + r['Np']
    elif obj == 'bad':
        val = r['bad']
    else:
        val = r['Sp'] * 1000 + (n1 * n2 + n1 * n3 + n2 * n3) + 0.001 * r['Np']
    if len(cache) < 200000:
        cache[key] = val
    return val


def sizes5(state):
    cl = {}
    for co in state:
        r = co[1] % 5
        cl[r] = cl.get(r, 0) + 1
    return tuple(sorted(cl.values(), reverse=True))


BRIEF = [558, 558, 646, 646, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1599, 1924, 1924, 2037, 2037, 2381, 2381]


def random_start():
    kind = start if start != 'mix' else rng.choice(['heavy', 'pairs', 'pool'])
    state = []
    if kind == 'brief':
        return [[b % q for q in pp] for b in BRIEF]
    if kind == 'heavy' or fixs:
        s = fixs if fixs else list(HEAVY)[int(rng.integers(0, 5))]
        res5 = [t for t in range(5) for _ in range(s[t])]
        rng.shuffle(res5)
        for u in range(18):
            co = [u % 3 if pp[0] == 3 else (u % 3) + 3 * int(rng.integers(0, pp[0] // 3))]
            for q in pp[1:]:
                if q % 5 == 0:
                    co.append(res5[u] + 5 * int(rng.integers(0, q // 5)) if rng.random() < 0.3 else res5[u])
                else:
                    co.append(int(rng.integers(0, min(q, 3))) if rng.random() < 0.8 else int(rng.integers(0, q)))
            state.append(co)
    elif kind == 'pairs':
        for u in range(9):
            co = [u % 3 if pp[0] == 3 else (u % 3) + 3 * int(rng.integers(0, pp[0] // 3))]
            for q in pp[1:]:
                co.append(int(rng.integers(0, q)))
            state.append(list(co)); state.append(list(co))
    else:
        pools = [[int(x) for x in rng.integers(0, q, size=int(rng.integers(2, 6)))] for q in pp]
        for u in range(18):
            co = [u % 3 if pp[0] == 3 else (u % 3) + 3 * int(rng.integers(0, pp[0] // 3))]
            for qi, q in enumerate(pp[1:], 1):
                co.append(pools[qi][int(rng.integers(0, len(pools[qi])))])
            state.append(co)
    return state


def move(state):
    new = [list(co) for co in state]
    for _ in range(int(rng.choice([1, 1, 1, 2]))):
        t = int(rng.integers(0, 18))
        qi = int(rng.integers(0, len(pp)))
        q = pp[qi]
        kind = rng.random()
        if qi == 0:
            if q == 3:
                continue
            # keep the class modulo 3, change the higher digits
            if kind < 0.5:
                u = int(rng.integers(0, 18))
                new[t][0] = new[t][0] % 3 + (new[u][0] // 3) * 3
            else:
                new[t][0] = new[t][0] % 3 + 3 * int(rng.integers(0, q // 3))
        elif fixs and q % 5 == 0:
            u = int(rng.integers(0, 18))
            if kind < 0.6:
                new[t][qi], new[u][qi] = new[u][qi], new[t][qi]
            elif q > 5:
                new[t][qi] = new[t][qi] % 5 + 5 * int(rng.integers(0, q // 5))
        else:
            u = int(rng.integers(0, 18))
            if kind < 0.45:
                new[t][qi] = new[u][qi]
            elif kind < 0.75:
                new[t][qi], new[u][qi] = new[u][qi], new[t][qi]
            else:
                new[t][qi] = int(rng.integers(0, q))
    return new


t0 = time.time()
best = -1
bestB = None
runs = 0
while time.time() - t0 < secs:
    state = random_start()
    cur = look(state)
    runs += 1
    stall = 0
    temp = 2.0 if obj != 'bad' else 6.0
    while time.time() - t0 < secs and stall < 400:
        new = move(state)
        if fixs and sizes5(new) != tuple(sorted(fixs, reverse=True)):
            continue
        val = look(new)
        if val >= cur or rng.random() < np.exp((val - cur) / temp):
            if val > cur:
                stall = 0
            else:
                stall += 1
            state, cur = new, val
        else:
            stall += 1
        if cur > best:
            best = cur
            bestB = sorted(crt(co) for co in state)
print('modulus', n, 'objective', obj, 'seed', seed, 'start', start, ': multisets counted exactly (all clauses asserted on each):', nseen,
      'restarts', runs, 'seconds', round(time.time() - t0))
print('best value of the objective', best, bestB)
for name, dct in (('by the structure of 5', stats), ('by the range of |N_5 \\ F0|', ranges)):
    print(name, ': count; largest |S\'|; largest |N\'|; largest |S\'|+|N\'|; largest number of bad signings; (n-vector: largest |S\'|)')
    for k in sorted(dct, key=str):
        st = dct[k]
        print('  ', k, st['cnt'], st['Sp'], st['Np'], st['sum'], st['bad'], dict(sorted(st['nv'].items(), reverse=True)))
        print('      largest |S\'| at', st['bSp'])
        print('      largest sum at', st['bsum'])
print('no assertion failed')
