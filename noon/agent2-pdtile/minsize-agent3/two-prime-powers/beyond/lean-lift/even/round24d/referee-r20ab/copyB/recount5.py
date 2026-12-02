"""copy B: the structure at 7 of the 38 multisets with |Z(C)| = 31850, from the multisets themselves (FORM, shapes, live levels),
and the arithmetic of statements 9 and 11"""
import ast, collections
from math import comb
D = '/home/agent3/lean/lift-check/even/round24d/r20a/'
ns = {}
src = open('recount3.py').read(); src = src[:src.index('rows = []')]
exec(compile(src, 'head', 'exec'), ns)
struct = ns['struct']; split_level = ns['split_level']; vp = ns['vp']

def live_levels(X, p, n):
    out = []
    for l in range(1, vp(p, n) + 1):
        g = collections.defaultdict(set)
        for x in X:
            g[x % p ** (l - 1)].add(x % p ** l)
        if any(len(s) == p for s in g.values()):
            out.append(l)
    return out

def form_levels(U, Ub, n):
    """Z20's FORM(l): each of U and U' has, in every class modulo 7^(l-1) that it meets, the same number of elements
    in each of the seven classes modulo 7^l"""
    out = []
    for l in range(1, vp(7, n) + 1):
        ok = True
        for V in (U, Ub):
            for r in set(x % 7 ** (l - 1) for x in V):
                cnt = [sum(1 for x in V if x % 7 ** l == r + t * 7 ** (l - 1)) for t in range(7)]
                if len(set(cnt)) != 1:
                    ok = False
        if ok:
            out.append(l)
    return out

rows = []
for fam in 'abcdef':
    ins = []
    for line in open(D + 'fam-%s.txt' % fam):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        label, n, bs = [x.strip() for x in line.split('|')]
        ins.append((label, int(n), [int(x) for x in bs.split()]))
    outs = [ast.literal_eval(l) for l in open(D + 'fam-%s.txt.out' % fam) if l.strip()]
    for inp, o in zip(ins, outs):
        rows.append((fam.upper(), o, struct(inp[2], inp[1]), inp))
stat = collections.Counter(); fails = []
for fam, o, st, inp in rows:
    if st.get('case') != 'alpha' or o['splitC'] != [8, 6, 6]:
        continue
    n = o['n']; C, P, Q = st['C'], st['P'], st['Q']; B = C + P + Q
    j1, cl = split_level(C, 3, n)
    K8, K6, K6b = [[C[t] for t in c] for c in cl]
    fl = form_levels(K8 + K6, K8 + K6b, n)
    lvC = live_levels(C, 7, n); lvB = live_levels(B, 7, n)
    shape = None
    if fl:
        l = fl[0]
        shape = 'A' if len(set(x % 7 ** (l - 1) for x in C)) == 1 else 'B'
    key = (o['Z'], o['XW'], tuple(fl), shape, tuple(lvC), tuple(lvB), st['sizes7'])
    stat[key] += 1
    # Z = 31850 exactly if FORM for some l? (Proposition 5+ with Theorem 6 (c): Y_E not empty iff FORM; Z = 31850 needs also Y_5 = 72)
    if (o['Z'] > 31848) and len(fl) != 1:
        fails.append(('Z>31848 without exactly one FORM level', o['label']))
    if o['XW'] > 31848:
        l = fl[0]
        if (P[0] - P[1]) % (3 ** j1 * 7 ** l) or (Q[0] - Q[1]) % (3 ** j1 * 7 ** l):
            fails.append(('P7 (c): pair not congruent modulo 3^j1 7^l', o['label']))
        if l not in lvC:
            fails.append(('P7 (c): level l not live for C', o['label']))
        if st['sizes7'] == (4, 4, 4, 4, 4, 2, 2):
            lB = st['l7']
            cntB = collections.Counter(x % 7 ** l for x in B)
            if not (l == lB and shape == 'A' and st['sizesC7'] == (4, 4, 4, 2, 2, 2, 2) and P[0] % 7 ** l != Q[0] % 7 ** l
                    and cntB[P[0] % 7 ** l] == 4 and cntB[Q[0] % 7 ** l] == 4 and o['S'] <= 7202 and o['total_out'] <= 501450):
                fails.append(('X7 (c)', o['label']))
    if o['Z'] > 31848 and o['XW'] <= 31848:
        l = fl[0]
        if (P[0] - P[1]) % 7 ** l == 0 and (Q[0] - Q[1]) % 7 ** l == 0:
            fails.append(('Z = 31850, pairs congruent modulo 7^l, yet XW = 31848 (not against P7, which is one direction)', o['label']))
print('case alpha with C of 3-split (8,6,6): (|Z(C)|, X_W, FORM levels, shape, live levels of 7 of C, of B, list of B at its first live level) : multisets')
for k, c in sorted(stat.items(), key=lambda kv: (-kv[0][0], -kv[1])):
    print('  ', k, ':', c)
print('failures:', fails)
print('multisets (all families) whose B has more than one live level of 7:', sum(1 for r in rows if len(live_levels(r[3][2], 7, r[1]['n'])) > 1),
      '; under the list in case alpha with XW > 31848:', sum(1 for r in rows if r[2].get('case') == 'alpha' and r[1]['XW'] > 31848 and len(live_levels(r[3][2], 7, r[1]['n'])) > 1))
# arithmetic of statements 9, 11
T = 2 * comb(20, 11)
chk = {
 'T': (T, 335920), 'R24 (i)': (T + 4 * 31848 + 7714 + 30928, 501954), 'X7 (a)': (T + 4 * 31850 + 7714 + 28872 + 2016, 501922),
 'X7 (b)': (T + 127400 + 7714 + 28872 + 1920 + 8, 501834), 'X7 (c)': (T + 127400 + 7202 + 30928, 501450), '7202': (7200 + 514 - 512, 7202),
 '512': (2 * comb(4, 3) ** 4, 512), 'beta not (16,2,2)': (T + 4 * 32346 + 4366 + 30928, 500598), 'beta Z1': (T + 4 * 32428 + 4366 + 30928, 500926),
 'beta Y20': (T + 4 * 32362 + 4366 + 30928, 500662), 'beta Thm 7': (T + 4 * 32872 + 4366 + 30928, 502702), 'iv': (T + 4 * 32872 + 514 + 30928, 498850),
 'v': (T + 4 * 32872 + 2248 + 30928, 500584), 'total': (2704156 + 501954, 3206110), 'i with 31847': (T + 4 * 31847 + 7714 + 30928, 501950),
 '467775': (3 ** 5 * 5 ** 2 * 7 * 11, 467775), 'map delta with 5174 and Z1': (T + 4 * 32428 + 5174 + 30928, 501734), 'map delta with 5174, Thm 7': (T + 4 * 32872 + 5174 + 30928, 503510),
 'map 501542': (T + 127400 + 7294 + 30928, 501542), 'map 501798': (T + 127400 + 7200 + 350 + 30928, 501798), 'map 38602': (7714 + 30888, 38602), 'F0': (comb(24, 12), 2704156),
 'largest S for which delta closes with Thm 7 alone': (501954 - T - 4 * 32872 - 30928, 3618)}
for k, (a, b) in chk.items():
    print('  %-48s %d %s %d' % (k, a, '==' if a == b else '!=', b))
print('RESULT: done')
