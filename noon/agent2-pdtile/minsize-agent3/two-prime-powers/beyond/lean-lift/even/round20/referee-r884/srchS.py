# referee's search: multisets with classes (8,8,4) modulo 3 on Z_(3*5^a*7^b); objective = bad signings outside F_0
# (= |E u S' u N'| there; with the 3-tree of the brief's multiset III adds 4512 at 9 and 27 whatever the residues of 5, 7).
import sys, time, random, math
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
from reflib import *
seed = int(sys.argv[1]); a5 = int(sys.argv[2]); b7 = int(sys.argv[3]); limit = float(sys.argv[4]); mode = sys.argv[5]
random.seed(seed)
P5 = 5**a5; P7 = 7**b7; n = 3 * P5 * P7
divs = divisors(n)
def crt(c, r5, r7):
    for x in range(n):
        if x % 3 == c and x % P5 == r5 and x % P7 == r7: return x
table = {}
def elem(c, r5, r7):
    k = (c, r5, r7)
    if k not in table: table[k] = crt(c, r5, r7)
    return table[k]
cls = [0]*8 + [1]*8 + [2]*4
cache = {}
def f(state):
    B = sorted(elem(cls[i], state[i][0], state[i][1]) for i in range(20))
    key = tuple(B)
    if key in cache: return cache[key], B
    r = pieces(B, n)
    v = 26656 + r['S']          # objective: |S'| (printed as "beyond E")
    if r['S'] > 448 or r['out'] - 26656 > 2288: print('NOTE', r['S'], r['Np'], r['SuN'], r['out'], B, flush=True)
    cache[key] = v
    return v, B
start_best = [135, 135, 650, 650, 1351, 1351, 1627, 1627, 1678, 1678, 1729, 1729, 2655, 2655, 3350, 3350, 3690, 3690, 4320, 4320]
def from_multiset(Bm):
    st = [None]*20; pos = {0: 0, 1: 8, 2: 16}
    # classes by size: residues mod 3 with 8, 8, 4 elements
    byc = {}
    for b in Bm: byc.setdefault(b % 3, []).append(b)
    order = sorted(byc.values(), key=lambda c: -len(c))
    i = 0
    for c in order:
        for b in c:
            st[i] = (b % P5, b % P7); i += 1
    return st
def rand_state():
    # pairs with a random heavy-ish structure
    st = []
    pal5 = [random.randrange(P5) for _ in range(random.choice([5, 6, 7, 9]))]
    pal7 = [random.randrange(P7) for _ in range(random.choice([3, 5, 7]))]
    for i in range(10):
        v = (random.choice(pal5), random.choice(pal7)); st += [v, v]
    return st
best = (0, None); count = 0; t0 = time.time(); nstart = 0
hist = {}
while time.time() - t0 < limit:
    nstart += 1
    if mode == 'near' or (mode == 'mix' and nstart % 2 == 1):
        st = from_multiset(start_best)
        for _ in range(random.randrange(0, 5)):
            i = 2 * random.randrange(10); v = (random.randrange(P5), random.randrange(P7)); st[i] = v; st[i+1] = v
    else:
        st = rand_state()
    cur, B = f(st); count += 1
    T = 40.0
    for step in range(350):
        if time.time() - t0 > limit: break
        new = list(st)
        r = random.random()
        i = random.randrange(20)
        grp = [i] if r < 0.25 else [i - i % 2, i - i % 2 + 1]
        which = random.random()
        r5, r7 = st[grp[0]]
        if which < 0.35: r5 = (r5 - r5 % 5 + random.randrange(5)) % P5 if a5 > 1 else random.randrange(5)
        elif which < 0.6: r5 = random.randrange(P5)
        elif which < 0.7:
            j = random.randrange(20); r5 = st[j][0]
        elif which < 0.9: r7 = random.randrange(P7)
        else:
            j = random.randrange(20); r7 = st[j][1]
        for g in grp: new[g] = (r5, r7)
        val, Bn = f(new); count += 1
        if val >= cur or random.random() < math.exp((val - cur) / T):
            st, cur, B = new, val, Bn
            if cur > best[0]:
                best = (cur, B); print('new best', cur, 'S+N beyond E', cur - 26656, n, B, 'start', nstart, 'step', step, flush=True)
        T = max(2.0, T * 0.985)
    hist[cur] = hist.get(cur, 0) + 1
print('seed', seed, 'n', n, 'mode', mode, 'starts', nstart, 'counts', count, 'distinct', len(cache), 'seconds', round(time.time() - t0), 'best out', best[0], 'that is', best[0] - 26656, 'beyond E;', best[1])
print('final values of the starts', sorted(hist.items()))
