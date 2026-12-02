# Referee's test driver: builds multisets with a given structure at a level of 5 and residues modulo the other
# primes aimed at the signings that the statements bound, counts exactly (refcount.py) and asserts (reflib.py).
# usage: refrun.py FAMILY MODULUS SEED SECONDS
import sys, time, random
from reflib2 import analyse, Refuted, v5
from refstruct import all_structures, case_of, tool1, EXC_M, C5_KEYS

fam, n, seed, budget = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
rng = random.Random(seed)
a5 = v5(n)
rest = n // 5 ** a5
others = []                      # prime powers of the part prime to 5
q = 2
r = rest
while r > 1:
    q += 1
    if r % q == 0:
        pw = 1
        while r % q == 0:
            r //= q; pw *= q
        others.append((q, pw))

def crt(res, mods):
    x, m = 0, 1
    for rr, qq in zip(res, mods):
        t = ((rr - x) * pow(m, -1, qq)) % qq
        x += m * t; m *= qq
    return x

def place5(groups, i, lower='none', sub=None):
    """groups: list of lists of class sizes.  Returns (five-residues, classes (lists of element indices), groups (lists of classes))."""
    five, classes, grp = [], [], []
    ng = len(groups)
    for g, sizes in enumerate(groups):
        if i == 1:
            assert ng == 1
            pre = 0
        elif i == 2:
            assert ng <= 5
            pre = g
        else:
            assert i == 3
            if lower == 'none':
                pre = g // 4 + 5 * (g % 4)
            elif lower == 'j1':
                assert ng == 5
                pre = g + 5 * rng.randrange(5)
            elif lower == 'u1':
                assert 5 <= ng <= 20
                pre = (g % 5) + 5 * (g // 5)
            elif lower == 'j2':
                assert ng == 5
                pre = rng.randrange(1) + 5 * g
        digits = rng.sample(range(5), len(sizes))
        mine = []
        for t, s in zip(digits, sizes):
            base = pre + 5 ** (i - 1) * t
            mode = (sub or (lambda s: rng.choice(['same', 'same', 'split5', 'two'])))(s)
            cl = []
            hi0 = [rng.randrange(5) for _ in range(a5 - i)]
            hi1 = [rng.randrange(5) for _ in range(a5 - i)]
            off = rng.randrange(5)
            for e in range(s):
                x = base
                for lev in range(i + 1, a5 + 1):
                    if mode == 'same':
                        dgt = hi0[lev - i - 1]
                    elif mode == 'split5':
                        dgt = (off + e) % 5 if lev == i + 1 else hi0[lev - i - 1]
                    else:
                        dgt = (hi0 if e % 2 else hi1)[lev - i - 1]
                    x += 5 ** (lev - 1) * dgt
                cl.append(len(five)); five.append(x)
            classes.append(cl); mine.append(cl)
        grp.append(mine)
    return five, classes, grp

def res7_modes(classes, plan=None):
    """residues modulo 7 for every element, a mode for each class"""
    r0, r1 = rng.randrange(7), rng.randrange(7)
    out = {}
    for ci, cl in enumerate(classes):
        mode = plan[ci] if plan else rng.choice(['one0', 'one0', 'one1', 'oneR', 'seven', 'comp', 'pairs', 'rand', 'two', 'tail', 'comp5'])
        s = len(cl)
        if mode == 'one0': rs = [r0] * s
        elif mode == 'one1': rs = [r1] * s
        elif mode == 'oneR': rs = [rng.randrange(7)] * s
        elif mode == 'seven':
            o = rng.randrange(7); rs = [(o + e) % 7 for e in range(s)]
        elif mode == 'comp':
            order = [(r0 + k) % 7 for k in (1, 2, 3, 4, 5, 6, 0)]; rs = [order[e % 7] for e in range(s)]
        elif mode == 'comp5':
            order = [(r0 + k) % 7 for k in (1, 2, 3, 4, 5)]; rs = [order[e % 5] for e in range(s)]
        elif mode == 'tail':
            order = [(r0 + 6) % 7, r0]; rs = [order[e % 2] for e in range(s)]
        elif mode == 'pairs':
            rs = []
            while len(rs) < s:
                x = rng.randrange(7); rs += [x, x]
            rs = rs[:s]
        elif mode == 'two':
            x, y = rng.randrange(7), rng.randrange(7); k = rng.randrange(s + 1); rs = [x] * k + [y] * (s - k)
        elif mode == 'nine':        # nine in r0+1, the others in r0+2 .. r0+5 (for the lower level of (13,5,2,2,2))
            rs = [(r0 + 1) % 7] * 9 + [(r0 + 2 + e) % 7 for e in range(s - 9)]
        elif mode == 'c443':        # sixteen with a single element: three in r0, two in each other residue
            rs = [r0] * 3 + [(r0 + 1 + (e % 6)) % 7 for e in range(s - 3)]
        elif isinstance(mode, tuple) and mode[0] == 'tailk':   # k elements in r0+6, the others in r0
            rs = [(r0 + 6) % 7] * mode[1] + [r0] * (s - mode[1])
        else: rs = [rng.randrange(7) for _ in range(s)]
        for e, x in zip(cl, rs):
            out[e] = x
    return [out[e] for e in range(len(out))]

def other_res(m, r7):
    """residues modulo the prime powers other than 5 for the m elements"""
    cols = []
    for (p, pw) in others:
        if p == 7:
            if pw == 7: col = list(r7)
            else:
                k = rng.randrange(4)
                if k == 0: col = [x for x in r7]
                elif k == 1: col = [x + 7 * rng.randrange(pw // 7) for x in r7]
                elif k == 2:
                    t = [rng.randrange(pw // 7) for _ in range(7)]; col = [x + 7 * t[x] for x in r7]
                else: col = [x + 7 * (e % 7) for e, x in enumerate(r7)]
        elif p == 11:
            k = rng.randrange(4)
            if k <= 1: col = [0] * m
            elif k == 2:
                lst = [0] * 4 + [x for x in range(1, 11) for _ in range(2)]; rng.shuffle(lst); col = lst[:m]
            else: col = [rng.randrange(3) for _ in range(m)]
        else:
            k = rng.randrange(3)
            if k == 0: col = [0] * m
            elif k == 1: col = [rng.randrange(2) for _ in range(m)]
            else: col = [e % p for e in range(m)]
        cols.append(col)
    return cols

def assemble(five, cols):
    mods = [5 ** a5] + [pw for (_, pw) in others]
    return [crt([five[e]] + [c[e] for c in cols], mods) for e in range(len(five))]

def perturb(cols, kmax=3):
    cols = [list(c) for c in cols]
    for _ in range(rng.randrange(0, kmax + 1)):
        ci = rng.randrange(len(cols)); e = rng.randrange(len(cols[ci]))
        cols[ci][e] = rng.randrange(others[ci][1])
    return cols

structs, _ = all_structures()
bycase = {}
for s in structs:
    bycase.setdefault(case_of(*s), []).append(s)

def groups_of(full, outside, g):
    """the list of groups: full groups, then the classes outside dealt into g groups (at most four classes each)"""
    gl = [list(G) for G in full]
    if g:
        while True:
            parts = [[] for _ in range(g)]
            idx = list(range(len(outside))); rng.shuffle(idx)
            for k, j in enumerate(idx):
                parts[k if k < g else rng.randrange(g)].append(outside[j])
            if all(1 <= len(p) <= 4 for p in parts):
                break
        gl += parts
    return gl

def gen():
    """one multiset of the family: (B, tag)"""
    if fam == 'exc':
        kind = rng.choice('abcdo6')
        i = rng.choice([2, 3]) if a5 >= 3 else 2
        sub = lambda s: 'same'
        if kind == 'a':
            groups = [[13, 3, 1, 1, 1], [1, 1, 1, 1, 1]]; plan = ['comp', 'one0', 'one0', 'one0', 'one0'] + ['one1'] * 5
        elif kind == 'b':
            groups = [[13, 1, 1, 1, 1], [3, 1, 1, 1, 1]]; plan = ['comp', 'one0', 'one0', 'one0', 'one0'] + ['one1'] * 5
        elif kind == 'c':
            groups = [[13, 1, 1, 1, 1], [1, 1, 1, 1, 1], [2]]; plan = ['comp'] + ['one0'] * 4 + ['one1'] * 5 + ['oneR']
        elif kind == 'd':
            groups = [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [14]]; plan = ['one0'] * 5 + ['one1'] * 5 + ['seven']
        elif kind == 'o':
            groups = [[15, 1, 1, 1, 1], [1, 1, 1, 1, 1]]; plan = ['c443'] + ['one0'] * 4 + ['one1'] * 5
        else:
            groups = [[2, 2, 2, 2, 2], [14]]; plan = ['one0'] * 5 + ['seven']
        five, classes, grp = place5(groups, i, 'none', sub)
        style = rng.randrange(4)
        r7 = res7_modes(classes, plan if style <= 2 else None)
        cols = other_res(len(five), r7)
        if style >= 1:
            cols = perturb(cols)
        return assemble(five, cols), 'exc-' + kind
    if fam == 'c5':
        kind = rng.choice('AB')
        if a5 >= 3:
            i, lower = rng.choice([(2, 'j1'), (3, 'j1'), (3, 'j2'), (3, 'none')])
        else:
            i, lower = 2, 'j1'
        sub = lambda s: 'same'
        if kind == 'A':
            groups = [[9, 1, 1, 1, 1], [1, 1, 1, 1, 1], [2], [2], [2]]
            plan = [['nine'], ['comp5'] * 5, ['tail'], ['tail'], ['tail']]
        else:
            groups = [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [10], [2], [2]]
            plan = [['comp5'] * 5, ['comp5'] * 5, [('tailk', rng.choice([1, 1, 3, 5, 7, 9]))], ['tail'], ['tail']]
        five, classes, grp = place5(groups, i, lower, sub)
        # residues modulo 7 by GROUP (the classes of the lower level): one plan entry for a whole group or one for each class
        gcl = []
        gplan = []
        for gi, g in enumerate(grp):
            if len(plan[gi]) == 1:
                gcl.append([e for c in g for e in c]); gplan.append(plan[gi][0])
            else:
                # the five single elements of a group (1^5): five residues r0+1 .. r0+5
                gcl.append([e for c in g for e in c]); gplan.append('comp5')
        style = rng.randrange(4)
        if style <= 2:
            r7g = res7_modes(gcl, gplan)
            r7 = [0] * len(five)
            pos = 0
            flat = [e for cl in gcl for e in cl]
            # res7_modes returns residues indexed by element number (the classes cover all elements)
            r7 = r7g
        else:
            r7 = res7_modes(classes, None)
        cols = other_res(len(five), r7)
        if style >= 1:
            cols = perturb(cols)
        return assemble(five, cols), 'c5-' + kind + '-' + lower + str(i)
    if fam in ('M', 'E+', 'V'):
        pool = bycase[fam]
        while True:
            if fam != 'V' and rng.random() < 0.5:
                top = sorted(pool, key=lambda s: -tool1(s[0], s[1]))[:25]
                full, outside, g = rng.choice(top)
            else:
                full, outside, g = rng.choice(pool)
            ng = len(full) + g
            if a5 >= 3 and rng.random() < 0.5:
                i = 3
                if ng <= 16: break
            else:
                i = 2
                if ng <= 4: break
        groups = groups_of(full, outside, g)
        five, classes, grp = place5(groups, i, 'none')
        r7 = res7_modes(classes, None)
        cols = other_res(len(five), r7)
        return assemble(five, cols), fam
    if fam == 'C':
        pool = bycase['C']
        while True:
            if rng.random() < 0.5:
                full, outside, g = rng.choice(sorted(pool, key=lambda s: -tool1(s[0], s[1]))[:12])
            else:
                full, outside, g = rng.choice(pool)
            ng = len(full) + g
            if a5 >= 3:
                i = 3; lower = rng.choice(['none', 'u1', 'u1'] + (['j1', 'j2'] if ng == 5 else []))
                break
            elif ng == 5:
                i = 2; lower = 'j1'
                break
        groups = groups_of(full, outside, g)
        five, classes, grp = place5(groups, i, lower, lambda s: 'same')
        if rng.random() < 0.5:
            gcl = [[e for c in gg for e in c] for gg in grp]
            r7 = res7_modes(gcl, None)
        else:
            r7 = res7_modes(classes, None)
        cols = other_res(len(five), r7)
        return assemble(five, cols), 'C-' + lower + str(i)
    if fam == 'top':
        # (4,4,4,2,2) with a class of eight: (4,4,4,4,4,2,2) at 7 and (4,2^10) at 11, dealt at random
        groups = [[4, 4, 4, 2, 2], [8]]
        five, classes, grp = place5(groups, 2, 'none', lambda s: 'same')
        l7 = [x for x, k in zip(range(7), (4, 4, 4, 4, 4, 2, 2)) for _ in range(k)]; rng.shuffle(l7)
        cols = []
        for (p, pw) in others:
            if p == 7: cols.append(l7)
            elif p == 11:
                l11 = [0] * 4 + [x for x in range(1, 11) for _ in range(2)]; rng.shuffle(l11); cols.append(l11)
            else: cols.append([0] * 24)
        return assemble(five, cols), 'top'
    raise SystemExit('unknown family')

# ---- walk: from a built multiset of the family, change one or two residues modulo the primes other than 5 (the level
# of 5 and its structure stay), keep the change when the small sets (T'', X_j, the higher levels) and then |N'| do not
# shrink; every multiset on the way passes through all assertions of its case.
_assemble0 = assemble
LAST = [None]
def assemble(five, cols):
    LAST[0] = (list(five), [list(c) for c in cols])
    return _assemble0(five, cols)

def obj(info):
    return (info.get('Tpp', 0) + info.get('Xj', 0) + info.get('Thigh', 0)) * 100000 + info['N']

t0 = time.time()
count = 0
fails = 0
starts = 0
best = {}
def note(tag, info):
    key = (tag.split('-')[0] + '-' + tag.split('-')[1] if '-' in tag else tag, info['case'], str(info.get('st')))
    d = best.setdefault(key, {'count': 0, 'N': 0, 'Tpp': 0, 'Xj': 0, 'Thigh': 0, 'N-P': 0})
    d['count'] += 1
    for k in ('N', 'Tpp', 'Xj', 'Thigh'):
        d[k] = max(d[k], info.get(k, 0))
    d['N-P'] = max(d['N-P'], info['N'] - info.get('P', 0))
while time.time() - t0 < budget:
    B, tag = gen()
    five, cols = LAST[0]
    try:
        info = analyse(B, n)
    except Refuted as ex:
        print('REFUTED:', ex, flush=True); fails += 1; count += 1
        continue
    count += 1; starts += 1
    note(tag, info)
    cur = obj(info)
    for step in range(30):
        if time.time() - t0 >= budget:
            break
        c2 = [list(c) for c in cols]
        for _ in range(rng.choice([1, 1, 2])):
            ci = rng.randrange(len(c2)); e = rng.randrange(24)
            if rng.random() < 0.5:
                c2[ci][e] = rng.randrange(others[ci][1])
            else:
                c2[ci][e] = c2[ci][rng.randrange(24)]
        B2 = _assemble0(five, c2)
        try:
            info2 = analyse(B2, n)
        except Refuted as ex:
            print('REFUTED:', ex, flush=True); fails += 1; count += 1
            continue
        count += 1
        note(tag, info2)
        o2 = obj(info2)
        if o2 >= cur:
            cols, cur = c2, o2
print('walk, family %s on Z_%d, seed %d: %d multisets (%d starts), %d refuted, %.0f s' % (fam, n, seed, count, starts, fails, time.time() - t0))
for k, d in sorted(best.items()):
    print('  ', k, d)
