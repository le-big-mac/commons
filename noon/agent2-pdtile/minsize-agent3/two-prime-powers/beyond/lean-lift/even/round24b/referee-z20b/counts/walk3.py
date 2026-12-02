# walk2.py -- the counts copy.  As walk.py, from a start read from a file ((modulus, multiset), the order of the elements kept),
# with the classes modulo 3 kept, and optionally only through multisets in which Z meets N' ("needN").
# usage: walk2.py KIND SECONDS SEED STARTFILE [needN]     KIND: p106 (828), c16k (2226), c12k (146), c14k (580)
import sys, time, random, math
from zc20 import analyze, factor
KIND = sys.argv[1]; SECS = float(sys.argv[2]); SEED = int(sys.argv[3]); n, C0 = eval(open(sys.argv[4]).read())
needN = len(sys.argv) > 5 and sys.argv[5] == 'needN'
rng = random.Random(SEED)
fac = factor(n); mods = [p**k for p, k in fac]; assert fac[0][0] == 3; a3 = fac[0][1]
BOUND = {'p106': 828, 'c16k': 2226, 'c12k': 146, 'c14k': 580}[KIND]; T = {'p106': 5.0, 'c16k': 8.0, 'c12k': 2.5, 'c14k': 5.0}[KIND]
# walk3.py: walk2.py with the moves of the residues prime to 3 kept to the prime powers named in the sixth argument
# (e.g. "7": only the residues modulo 7 move, so that a signing planted at 55 stays in N'); 5 moves in 100 change a
# residue modulo 3^a.  usage: walk3.py KIND SECONDS SEED STARTFILE needN|free Q1,Q2,...
FREE = [mods.index(int(q)) for q in sys.argv[6].split(',')]
def crt(res):
    x = 0; M = 1
    for r, q in zip(res, mods):
        x = x + M * (((r - x) * pow(M, -1, q)) % q); M *= q
    return x % M
def values(st): return [crt(r) for r in st]
def move(st):
    st = [list(r) for r in st]
    i = rng.randrange(len(st)); J = [i]
    if rng.random() < 0.4: J = [k for k in range(len(st)) if st[k] == st[i]]
    c = 0 if (len(mods) == 1 or rng.random() < 0.05) else rng.choice(FREE)
    if c == 0:
        old = st[i][0]
        if rng.random() < 0.4: new = rng.choice([st[k][0] for k in range(len(st)) if st[k][0] % 3 == old % 3])
        else: new = (old + rng.choice([1, 2]) * 3**rng.randrange(1, a3)) % 3**a3
        for k in J: st[k][0] = new
    else:
        new = rng.randrange(mods[c]) if rng.random() < 0.5 else st[rng.randrange(len(st))][c]
        for k in J: st[k][c] = new
    return st
t0 = time.time()
st0 = [[b % q for q in mods] for b in C0]
r0 = analyze(n, values(st0)); split0 = r0['split']
print('start on Z_%d: %s: split %s, |Z| = %d, Z in N\' = %d, III minus F_0 = %d, III minus (F_0 u N\') = %d' % (n, sorted(values(st0)), split0, r0['Z'], r0['Z_in_Np'], r0['III_out_F0'], r0['III_out_F0_Np']), flush=True)
evals = 0; meetN = 0; above = 0; best = r0['Z']; bestC = sorted(values(st0)); bestN = -1; bestNC = None; maxin = 0; walks = 0
while time.time() - t0 < SECS:
    st, cur = st0, r0['Z']; stall = 0; walks += 1
    while stall < 120 and time.time() - t0 < SECS:
        st2 = move(st)
        if st2 == st: continue
        C = values(st2); r = analyze(n, C); evals += 1
        if r['split'] != split0: continue
        v = r['Z']; zin = r['Z_in_Np']
        if zin > 0:
            meetN += 1; maxin = max(maxin, zin)
            if v > bestN: bestN = v; bestNC = (sorted(C), zin)
        if v > best: best = v; bestC = sorted(C)
        if v > BOUND:
            above += 1; print('ABOVE the number %d: |Z| = %d on Z_%d: %s (in N\': %d)' % (BOUND, v, n, sorted(C), zin), flush=True)
        if needN and zin == 0: stall += 1; continue
        if v >= cur or rng.random() < math.exp((v - cur) / T):
            stall = 0 if v > cur else stall + 1
            st, cur = st2, v
        else: stall += 1
print('%s%s on Z_%d, seed %d, %.0f s: %d multisets counted in %d walks (3-split %s kept); |Z| against the number %d: largest met %d (%s the number) on %s' % (KIND, ' needN' if needN else '', n, SEED, time.time() - t0, evals, walks, split0, BOUND, best, 'ABOVE' if best > BOUND else 'not above', bestC))
print('   multisets in which Z meets N\': %d; the largest |Z| among them: %d on %s; the largest number of signings of Z in N\': %d; counts above the number: %d' % (meetN, bestN, bestNC, maxin, above))
