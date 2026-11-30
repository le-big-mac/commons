# Every way of dealing each of the five heavy structures of 5 to three classes of six (all 3 x 5 matrices with row
# sums 6 and the column sums of the structure, up to permuting rows and equal columns), each LIFTED to a modulus
# 3 * 5^a * 7 with a family of placements modulo 7 (and modulo 25), then climbs from the best ones.
# Every multiset is counted exactly (ref18core.analyse) and every clause is asserted on it (function look).
# usage: deal666.py MODULUS SEED SECONDS_FOR_CLIMBS OBJECTIVE(sp|sum)
import sys, time, itertools
import numpy as np
from ref18core import analyse, factor

n = int(sys.argv[1])
seed = int(sys.argv[2])
secs = float(sys.argv[3])
obj = sys.argv[4]
rng = np.random.default_rng(seed)
fac = factor(n)
pp = [p ** k for p, k in fac]
assert pp[0] == 3 and pp[1] % 5 == 0 and pp[2] == 7
HEAVY = {(4, 4, 4, 4, 2): (8, 544), (6, 4, 4, 2, 2): (32, 512), (6, 6, 2, 2, 2): (66, 482), (8, 4, 2, 2, 2): (66, 480),
         (10, 2, 2, 2, 2): (66, 484)}


def crt(co):
    x, mod = 0, 1
    for r, q in zip(co, pp):
        while x % q != r:
            x += mod
        mod *= q
    return x


def five_structure(B):
    a = dict(fac).get(5, 0)
    for i in range(1, a + 1):
        cl = {}
        for b in B:
            cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True))
    return None


stats = {}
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
    assert r['out'] <= 8984 and r['bad'] <= 57604, (B, r)
    s = five_structure(B)
    assert s in HEAVY, (B, s)
    assert r['Sp'] <= HEAVY[s][0], (B, r)
    assert r['Np'] <= HEAVY[s][1], (B, r)
    assert r['N5_out'] > 256, (B, r)
    st = stats.setdefault(s, dict(cnt=0, Sp=0, Np=0, sum=0, bSp=None, bsum=None, nv={}))
    st['cnt'] += 1
    if r['Sp'] > st['Sp']:
        st['Sp'] = r['Sp']; st['bSp'] = (B, r['Sp'], r['Np'], r['nc'])
    st['Np'] = max(st['Np'], r['Np'])
    if r['Sp'] + r['Np'] > st['sum']:
        st['sum'] = r['Sp'] + r['Np']; st['bsum'] = (B, r['Sp'], r['Np'], r['nc'])
    nv = tuple(sorted(r['nc'], reverse=True))
    st['nv'][nv] = max(st['nv'].get(nv, 0), r['Sp'])
    val = (r['Sp'], n1 * n2 + n1 * n3 + n2 * n3, r['Np']) if obj == 'sp' else (r['Sp'] + r['Np'], r['Sp'], 0)
    cache[key] = (val, s)
    return cache[key]


cols = [(a, b, c) for a in range(7) for b in range(7) for c in range(7)]
found = set()


def rec(start, left, rem, acc):
    if left == 0:
        if rem == (0, 0, 0):
            if tuple(sorted((sum(c) for c in acc), reverse=True)) in HEAVY:
                best = min(tuple(sorted(tuple(col[p] for p in perm) for col in acc)) for perm in itertools.permutations(range(3)))
                found.add(best)
        return
    for i in range(start, len(cols)):
        c = cols[i]
        if c[0] <= rem[0] and c[1] <= rem[1] and c[2] <= rem[2] and sum(c) % 2 == 0 and sum(c) > 0:
            rec(i, left - 1, (rem[0] - c[0], rem[1] - c[1], rem[2] - c[2]), acc + [c])


rec(0, 5, (6, 6, 6), [])
mats = sorted(found)
print('dealings of the five heavy structures up to symmetry:', len(mats), flush=True)

PATS = ['ZZZ', 'DZZ', 'ZDZ', 'ZZD', 'DDZ', 'DZD', 'ZDD', 'DZY', 'ZDY', 'YZD', 'DYZ', 'ZYD', 'YDZ', 'PPP', 'QQQ']


def lift(M, pat):
    state = []
    for c in range(3):
        res5 = [t for t in range(5) for _ in range(M[t][c])]
        for u in range(6):
            ch = pat[c]
            if ch == 'Z':
                r7 = 0
            elif ch == 'Y':
                r7 = 1
            elif ch == 'D':
                r7 = 1 + u
            elif ch == 'P':      # elements of one class modulo 5 and one class modulo 3 together
                r7 = res5[u]
            else:                # 'Q': by the class modulo 5, shifted by the class modulo 3
                r7 = (res5[u] + c) % 7
            r5 = res5[u]
            if pp[1] > 5:
                r5 += 5 * (u % 5 if ch == 'D' else 0)
            state.append([c, r5, r7])
    return state


t0 = time.time()
tops = {}
for M in mats:
    for pat in PATS:
        st = lift(M, pat)
        val, s = look(st)
        tops.setdefault(s, []).append((val, st))
print('lifted placements counted:', nseen, 'seconds', round(time.time() - t0), flush=True)


def move(state):
    new = [list(co) for co in state]
    for _ in range(int(rng.choice([1, 1, 2]))):
        t = int(rng.integers(0, 18))
        u = int(rng.integers(0, 18))
        kind = rng.random()
        if pp[1] > 5 and rng.random() < 0.4:
            # the second digit of 5: change, copy
            if kind < 0.5:
                new[t][1] = new[t][1] % 5 + 5 * (new[u][1] // 5)
            else:
                new[t][1] = new[t][1] % 5 + 5 * int(rng.integers(0, pp[1] // 5))
        else:
            if kind < 0.4:
                new[t][2] = new[u][2]
            elif kind < 0.7:
                new[t][2], new[u][2] = new[u][2], new[t][2]
            else:
                new[t][2] = int(rng.integers(0, 7))
    return new


# climbs: from the best placements of every structure, in turn, moves modulo 7 (and in the second digit of 5) only
t1 = time.time()
order = []
for s in tops:
    tops[s].sort(key=lambda x: x[0], reverse=True)
    order.append(s)
climbs = 0
k = 0
while time.time() - t1 < secs:
    s = order[k % len(order)]
    lst = tops[s]
    val, state = lst[int(rng.integers(0, min(len(lst), 12)))]
    k += 1
    climbs += 1
    stall = 0
    while stall < 120 and time.time() - t1 < secs:
        new = move(state)
        v2, s2 = look(new)
        if v2 >= val:
            stall = 0 if v2 > val else stall + 1
            state, val = new, v2
        else:
            stall += 1
    lst.append((val, state))
    lst.sort(key=lambda x: x[0], reverse=True)
    del lst[40:]
print('modulus', n, 'seed', seed, 'objective', obj, ': climbs', climbs, '; multisets counted exactly in all (every clause asserted on each):', nseen)
print('by the structure of 5: count; largest |S\'|; largest |N\'|; largest |S\'|+|N\'|; (n-vector: largest |S\'|)')
for s in sorted(stats, reverse=True):
    st = stats[s]
    print('  ', s, st['cnt'], st['Sp'], st['Np'], st['sum'], dict(sorted(st['nv'].items(), reverse=True)))
    print('      largest |S\'| at', st['bSp'])
    print('      largest sum at', st['bsum'])
print('no assertion failed')
