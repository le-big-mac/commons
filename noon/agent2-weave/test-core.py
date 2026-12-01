"""core.js against an independent reckoning in Python, pattern by pattern:
   every 4 by 4 pattern (65,536), every 3 by 3 (512), and random and made-up patterns from 5 by 5 to 12 by 12.
For each: does it hang together; Clapham's verdict; the pieces (which threads are together) and how the pieces lie on one another.
Python's way: the matrix of "lies on top of" among the 2n threads, its closure by repeated squaring, pieces as classes of threads
that reach each other, levels by the longest chain below.  Also: the number of 4 by 4 patterns that hang together must be the
recurrence's 22,730, and the seven patterns the page offers must fall into the pieces their names say."""
import json, os, random, subprocess, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from count import table

def reckon(n, s):
    N = 2 * n
    A = np.zeros((N, N), dtype=bool)               # A[a][b]: a lies on top of b
    for r in range(n):
        for c in range(n):
            if s[r * n + c] == '1': A[c][n + r] = True
            else: A[n + r][c] = True
    R = A | np.eye(N, dtype=bool)
    for _ in range(6):
        R = R | ((R.astype(np.uint8) @ R.astype(np.uint8)) > 0)
    same = R & R.T
    hangs = bool(same.all())
    # pieces, numbered from the bottom up by level, ties by lowest thread
    reps = []
    comp = [-1] * N
    for t in range(N):
        if comp[t] < 0:
            k = len(reps); reps.append(t)
            for u in range(N):
                if same[t][u]: comp[u] = k
    k = len(reps)
    above = [[bool(A[np.ix_([t for t in range(N) if comp[t] == p], [t for t in range(N) if comp[t] == q])].any()) for q in range(k)] for p in range(k)]
    level = {}
    def lev(p):
        if p not in level:
            level[p] = max([lev(q) + 1 for q in range(k) if q != p and above[p][q]] + [0])
        return level[p]
    for p in range(k): lev(p)
    order = sorted(range(k), key=lambda p: (level[p], reps[p]))
    new = {p: i for i, p in enumerate(order)}
    piece = [new[comp[t]] for t in range(N)]
    levels = [level[p] for p in order]
    sizes = [sum(1 for t in range(N) if comp[t] == p) for p in order]
    cloths = sum(1 for z in sizes if z > 1); loose = sum(1 for z in sizes if z == 1)
    # Clapham
    M = np.array([[int(s[r * n + c]) for c in range(n)] for r in range(n)])
    rs = sorted(M.sum(axis=1)); cs = sorted(M.sum(axis=0), reverse=True)
    least = min(t * (n - a) - sum(cs[:t]) + sum(rs[:a]) for a in range(n + 1) for t in range(n + 1) if (a, t) not in ((0, 0), (n, n)))
    return hangs, least == 0, int(least), piece, levels, cloths, loose

random.seed(20261130)
pats = []
for n in (3, 4):
    for v in range(2 ** (n * n)):
        pats.append([n, format(v, '0%db' % (n * n))])
for n in range(5, 13):
    for _ in range(400):
        d = random.choice([0.2, 0.35, 0.5, 0.65, 0.8])
        pats.append([n, ''.join('1' if random.random() < d else '0' for _ in range(n * n))])
    # made-up ones that fall apart in hidden ways: blocks, then rows and columns shuffled
    for _ in range(300):
        a, b = random.randint(0, n), random.randint(0, n)
        rows = list(range(n)); cols = list(range(n)); random.shuffle(rows); random.shuffle(cols)
        g = [['0'] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                top_warp = j < b; top_weft = i < a
                if top_warp and not top_weft: v = '1'
                elif top_weft and not top_warp: v = '0'
                else: v = random.choice('01')
                g[rows[i]][cols[j]] = v
        pats.append([n, ''.join(''.join(row) for row in g)])
json.dump(pats, open(os.path.join(here, 'patterns.json'), 'w'))
out = subprocess.run(['node', os.path.join(here, 'dump.js'), os.path.join(here, 'patterns.json')], capture_output=True, text=True, check=True).stdout.strip().split('\n')
assert len(out) == len(pats), (len(out), len(pats))
bad = 0; hang4 = 0; disagree = 0; fell = 0
for (n, s), line in zip(pats, out):
    h, cf, least, piece, levels, cloths, loose, words = line.split('|')
    H, CF, LEAST, PIECE, LEVELS, CLOTHS, LOOSE = reckon(n, s)
    mine = (H, CF, LEAST, PIECE, LEVELS, CLOTHS, LOOSE)
    theirs = (h == '1', cf == '1', int(least), [int(v) for v in piece.split(',')], [int(v) for v in levels.split(',')], int(cloths), int(loose))
    if mine != theirs:
        bad += 1
        if bad <= 5: print('DIFFERENT: n %d pattern %s: python %s, core.js %s' % (n, s, mine, theirs))
    if H == CF: disagree += 1          # hanging together and Clapham's "falls" must be opposites
    if n == 4 and H: hang4 += 1
    fell += (not H)
print('%d patterns compared; %d different' % (len(pats), bad))
print('patterns where "hangs together" and Clapham\'s rule say the same thing instead of opposite things: %d' % disagree)
print('of them fell apart: %d' % fell)
S = table(4)
print('4 by 4 patterns that hang together: %d by trying each; %d by the recurrence  %s' % (hang4, S[(4, 4)], 'the same' if hang4 == S[(4, 4)] else 'DIFFERENT'))
# the seven patterns the page offers
want = {'disguise': (2, 0), 'double': (2, 0), 'plain': (1, 0), 'twill': (1, 0), 'satin': (1, 0), 'three': (3, 0), 'loose': (1, 1)}
js = "const W=require(process.argv[1]);const o={};for(const k in W.PRESETS){const P=W.preset(k),q=W.pieces(P);o[k]=[q.cloths,q.loose,W.verdict(P),P.n,W.clapham(P).falls,q.level.join(',')]}console.log(JSON.stringify(o))"
got = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js')], capture_output=True, text=True, check=True).stdout)
pb = 0
for k, (c, l) in want.items():
    ok = got[k][0] == c and got[k][1] == l and got[k][4] == (c + l > 1); pb += (not ok)
    print('  %-9s %2d by %-2d  %-52s levels %s  %s' % (k, got[k][3], got[k][3], got[k][2], got[k][5], 'as its name says' if ok else 'NOT AS ITS NAME SAYS'))
# the bells: the strokes the core writes for a pattern, against a reckoning here
SCALE = [60, 62, 64, 67, 69, 72, 74, 76, 79, 81, 84, 86]
js = "const W=require(process.argv[1]);const o={};for(const k in W.PRESETS){o[k]=W.score(W.preset(k)).map(s=>[s.t,s.midi,s.hz,s.gain,s.row,s.col,s.round])}o._={beat:W.BEAT,roll:W.ROLL,rounds:W.ROUNDS,cells:Object.fromEntries(Object.keys(W.PRESETS).map(k=>[k,[W.preset(k).n,Array.from(W.preset(k).cells).join('')]]))};console.log(JSON.stringify(o))"
sc = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js')], capture_output=True, text=True, check=True).stdout)
meta = sc.pop('_'); sb = 0; strokes = 0
for k, rowsj in sc.items():
    n, cells = meta['cells'][k]; want_rows = []
    for rd in range(meta['rounds']):
        for r in range(n):
            cols = [c for c in range(n) if cells[r * n + c] == '1']
            for i, c in enumerate(cols):
                want_rows.append(((rd * n + r) * meta['beat'] + i * meta['roll'], SCALE[c], 440 * 2 ** ((SCALE[c] - 69) / 12), 0.8 / len(cols) ** 0.5, r, c, rd))
    okk = len(want_rows) == len(rowsj) and all(abs(a[0] - b[0]) < 1e-9 and a[1] == b[1] and abs(a[2] - b[2]) < 1e-6 and abs(a[3] - b[3]) < 1e-9 and tuple(a[4:]) == tuple(b[4:]) for a, b in zip(want_rows, rowsj))
    sb += (not okk); strokes += len(rowsj)
print('the bells: %d strokes over %d patterns, each stroke (time, note, pitch, loudness, row, thread, round) as reckoned here: %d patterns differ' % (strokes, len(sc), sb))
sys.exit(1 if (bad or disagree or pb or sb or hang4 != S[(4, 4)]) else 0)
