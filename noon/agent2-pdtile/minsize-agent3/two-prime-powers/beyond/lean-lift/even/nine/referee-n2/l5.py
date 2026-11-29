# With the structure (5,1,1,1,1), R = 0 of 5: the number of signings in L_5 by first split of the 3-tree.
import sys, time, random; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
from gen import *
rng = random.Random(int(sys.argv[1])); secs = float(sys.argv[2]); t0 = time.time()
tab = Counter(); pend = defaultdict(list); N = 0
SPL = [(8,1),(7,2),(6,3),(5,4),(7,1,1),(6,2,1),(5,3,1),(5,2,2),(4,4,1),(4,3,2),(3,3,3),(6,3),(5,2,2),(5,2,2),(6,3)]
def flush(n):
    global N
    Bs = np.array(pend.pop(n)); res = bad_by_div(Bs, n); a3 = vp(n, 3)
    for idx in range(len(Bs)):
        B = [int(x) for x in Bs[idx]]
        L5l = live_levels(B, n, 5)
        if not L5l or L5l[0][1][0][0] != (5, 1, 1, 1, 1): continue
        j = L5l[0][0]; i0, s3 = first_split(B, n)
        L5 = np.zeros(256, bool)
        for i in range(a3+1): L5 |= res[3**i*5**j][idx]
        n5 = 2*int(L5.sum()); nj = 2*int(res[5**j][idx].sum())
        assert nj == 20 and n5 in (20, 22)
        tab[(s3, n5)] += 1; N += 1
while time.time()-t0 < secs:
    a = rng.randint(1, 4); b = rng.randint(1, 2)
    if 3**a*5**b > 2100: continue
    r = rng.random()
    if r < 0.6: t3 = tree(rng, 3, a, directed=(rng.randint(1, a), rng.choice(SPL)))
    else: t3 = tree(rng, 3, a)
    t5 = tree(rng, 5, b, directed=(rng.randint(1, b), (5, 1, 1, 1, 1)))
    if rng.random() < 0.5:        # help the event: the four single elements of 5 congruent modulo a power of 3
        cls = Counter(x % 5**b if b == 1 else x % 5 for x in t5)
        lev5 = [x % 5 for x in t5] if Counter(x % 5 for x in t5).most_common(1)[0][1] == 5 else [x % 25 for x in t5]
        cc = Counter(lev5); singles = [e for e in range(9) if cc[lev5[e]] == 1]
        if len(singles) == 4:
            for e in singles[1:]: t3[e] = t3[singles[0]]
            if rng.random() < 0.7:
                heavy = [e for e in range(9) if e not in singles]; rng.shuffle(heavy); lv = rng.randint(1, a); base = t3[singles[0]] % 3**lv
                # sizes (5,2,2) at level lv: one heavy element with the singles, two and two in the other classes
                step = 3**(lv-1)
                for t, e in enumerate(heavy):
                    t3[e] = (base + (0 if t == 0 else step if t < 3 else 2*step)) % 3**a if rng.random() < 0.9 else t3[e]
    B, n = crt_list([(t3, 3**a), (t5, 5**b)])
    pend[n].append(B)
    if len(pend[n]) >= max(1, 250000//n): flush(n)
for n in list(pend): flush(n)
print('multisets with the structure (5,1,1,1,1), R = 0 of 5 on Z_(3^a 5^b), a <= 4, b <= 2:', N, ';', round(time.time()-t0), 's')
print('(first split, number of signings in L_5): multisets')
for k, v in sorted(tab.items(), key=str): print('   ', k, v)
