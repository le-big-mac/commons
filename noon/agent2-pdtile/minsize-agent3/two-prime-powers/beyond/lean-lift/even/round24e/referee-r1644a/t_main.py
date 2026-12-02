# Second look: multisets in the main placement with every list at 7 (the laying with the largest W, other layings with W > 0,
# random layings), with (4,2^10) at 11, with two full groups or other elements at the second level of 7, and at full size.
import sys, random, time
from itertools import product
import refcnt as rc, mainlib as ml
seed = int(sys.argv[1]); budget = float(sys.argv[2]); random.seed(seed)
out = open('t_main-%d.out' % seed, 'w')
BEST = [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in range(2)]
def vec4(k):
    o = []
    def rec(pre, left, slots):
        if slots == 1: o.append(pre + (left,)); return
        for x in range(left + 1): rec(pre + (x,), left - x, slots - 1)
    rec((), 4, k); return o
V7 = vec4(7)
LAY = {}
for s in ml.L7:
    pos = []; best = 0
    for y in V7:
        if any(y[g] > s[g] for g in range(7)): continue
        for z in V7:
            if any(y[g] + z[g] > s[g] for g in range(7)): continue
            w = ml.Wval(s, y, z)
            if w > 0: pos.append((w, y, z))
    pos.sort(reverse=True); LAY[s] = pos
def build(s7, y7, z7, n3, eleven, align):
    # 5-part: Y, Z residue 0; C in classes 1..4 four each
    c5 = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4
    cls7 = random.sample(range(7), 7)
    c7 = [cls7[g] for g in range(7) for _ in range(s7[g] - y7[g] - z7[g])]
    yv7 = [cls7[g] for g in range(7) for _ in range(y7[g])]; zv7 = [cls7[g] for g in range(7) for _ in range(z7[g])]
    if align == 'rand': random.shuffle(c7)
    elif align == 'pairs':      # the two elements of a pair of 7 in one class of 5 where possible: sort c7 and deal by columns
        pass
    if n3 == 243:
        c3 = [b % 243 for b in BEST]; random.shuffle(c3); y3 = [3646 % 243] * 4; z3 = [8021 % 243] * 4
    else:
        c3 = [0] * 16; y3 = [1] * 4; z3 = [2] * 4
    mods = [n3, 5, 7]; cols = [c3 + y3 + z3, c5 + [0] * 8, c7 + yv7 + zv7]
    if eleven:
        r11 = [c for c, k in zip(random.sample(range(11), 11), (4,) + (2,) * 10) for _ in range(k)]; random.shuffle(r11)
        mods.append(11); cols.append(r11)
    n = 1
    for m in mods: n *= m
    el = [rc.crt([c[k] for c in cols], mods) for k in range(24)]
    return n, el[:16], el[16:20], el[20:]
def build49(kind):
    # the first live level of 7 is the second: B in two classes modulo 7
    c5 = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [0] * 8
    if kind == 'two':     # ((4,4,4,4,2,2,2); 2): twenty-two elements one full group at level 2, two others
        d = [g for g, k in enumerate((4,4,4,4,2,2,2)) for _ in range(k)]; random.shuffle(d)
        r49 = [0 + 7 * x for x in d] + [1, 1]
    elif kind == 'odd2':  # two full groups with odd sizes at level 2: (11,1^6) and (1^7)
        r49 = [0] * 11 + [7 * x for x in range(1, 7)] + [1 + 7 * x for x in range(7)]
    else:                 # (5,5,3,3,1,1,1)+(1^7)? sizes of one parity: (3,3,3,3,3,1,1) = 17 and (1^7)
        r49 = [7 * g for g, k in enumerate((3,3,3,3,3,1,1)) for _ in range(k)] + [1 + 7 * x for x in range(7)]
    idx = list(range(24)); random.shuffle(idx)
    r = [0] * 24
    for k, p in enumerate(idx): r[p] = r49[k]
    mods = [3, 5, 49]; cols = [[0] * 16 + [1] * 4 + [2] * 4, c5, r]
    el = [rc.crt([c[k] for c in cols], mods) for k in range(24)]
    return 735, el[:16], el[16:20], el[20:]
t0 = time.time(); res = []; k = 0
plan = []
for s in ml.L7: plan.append(('top', s))
for s in ml.L7: plan.append(('top11', s))
for s in ml.L7: plan.append(('second', s))
plan += [('49', 'two'), ('49', 'odd2'), ('49', 'odd3'), ('full', ml.L7[3]), ('full', ml.L7[0]), ('full', ml.L7[4]), ('full', ml.L7[5])]
while time.time() - t0 < budget:
    kind, s = plan[k] if k < len(plan) else (random.choice(['pos', 'pos', 'rand', 'rand7', '49']), random.choice(ml.L7))
    k += 1
    if kind == '49':
        n, C, Y, Z = build49(s if s in ('two', 'odd2', 'odd3') else random.choice(['two', 'odd2', 'odd3'])); nm = '49 ' + str(s)
    elif kind == 'rand7':   # random residues modulo 7
        c5 = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4 + [0] * 8; r7 = [random.randrange(7) for _ in range(24)]
        el = [rc.crt([[0] * 16 + [1] * 4 + [2] * 4][0][q:q + 1] + [c5[q], r7[q]], [3, 5, 7]) for q in range(24)]
        n, C, Y, Z = 105, el[:16], el[16:20], el[20:]; nm = 'random residues modulo 7'
    else:
        pos = LAY[s]
        if kind in ('top', 'top11', 'full'): w, y, z = pos[0]
        elif kind == 'second':
            w, y, z = next(((w, y, z) for w, y, z in pos if w < pos[0][0]), pos[0])
        elif kind == 'pos': w, y, z = random.choice(pos)
        else:
            cand = [(0, y, z) for y in random.sample(V7, 40) for z in random.sample(V7, 40) if all(y[g] + z[g] <= s[g] for g in range(7))]
            w, y, z = random.choice(cand)
        n, C, Y, Z = build(s, y, z, 243 if kind == 'full' else 3, kind == 'top11' or (kind == 'pos' and random.random() < .3), 'rand')
        nm = '%s list7=%s y7=%s z7=%s' % (kind, s, y, z)
    t1 = time.time()
    r = ml.analyze_main(n, C, Y, Z, nm, out); res.append(r)
    print(k, nm, 'n =', n, '| R', r['R'], 'W', r.get('W'), '| A(B)', r['AB'], '| A_7', r['A7'], '| outside sum 0', r['out'], '| other kinds', r['otherkind_eta'], '| s', round(time.time() - t1, 1)); sys.stdout.flush()
print('multisets in the main placement:', len(res), '; seconds', round(time.time() - t0, 1), '; no assertion failed')
for s in ml.L7:
    rr = [r for r in res if r['list7'] == s]
    if rr: print(s, ': multisets', len(rr), '; largest |R|', max(r['R'] for r in rr), '; |R| = W in', sum(1 for r in rr if r['R'] == r['W']), '; largest |A(B)|', max(r['AB'] for r in rr), '; largest |R| + |A(B)|', max(r['R'] + r['AB'] for r in rr), '; largest count', max(r['out'] for r in rr))
rr = [r for r in res if r['list7'] is None]
if rr: print('not one of the seven lists: multisets', len(rr), '; largest |R|', max(r['R'] for r in rr), '; largest |A_7|', max(r['A7'] for r in rr), '; largest |A(B)|', max(r['AB'] for r in rr), '; largest |R| + |A(B)|', max(r['R'] + r['AB'] for r in rr))
