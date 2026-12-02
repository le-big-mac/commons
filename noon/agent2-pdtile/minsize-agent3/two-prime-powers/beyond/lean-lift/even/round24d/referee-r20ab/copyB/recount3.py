"""copy B: part 3 of R20a's text recounted from the author's output files; structure recomputed from the multisets
(my own functions, from the text's definitions). Reads only; lines parsed with ast.literal_eval."""
import ast, collections, sys
D = '/home/agent3/lean/lift-check/even/round24d/r20a/'

def vp(p, n):
    k = 0
    while n % p == 0:
        n //= p; k += 1
    return k

def split_level(B, p, n):
    """first level j with more than one class modulo p^j; classes as lists of indices, largest first"""
    j = 1
    while n % p ** j == 0:
        cl = collections.defaultdict(list)
        for t, x in enumerate(B):
            cl[x % p ** j].append(t)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda c: (-len(c), c))
        j += 1
    return None, None

def first_live(B, p, n):
    """first level l at which some class modulo p^(l-1) meets all p classes modulo p^l; sizes if B is one class mod p^(l-1)"""
    l = 1
    while n % p ** l == 0:
        g = collections.defaultdict(set)
        for x in B:
            g[x % p ** (l - 1)].add(x % p ** l)
        if any(len(s) == p for s in g.values()):
            if len(g) == 1:
                c = collections.Counter(x % p ** l for x in B)
                return l, tuple(sorted(c.values(), reverse=True))
            return l, None
        l += 1
    return None, None

def struct(B, n):
    r = {}
    j0, cl = split_level(B, 3, n)
    r['j0'] = j0; r['split3'] = tuple(len(c) for c in cl)
    if r['split3'] != (20, 2, 2):
        return r
    C = [B[t] for t in cl[0]]; P = [B[t] for t in cl[1]]; Q = [B[t] for t in cl[2]]
    r['C'] = C; r['P'] = P; r['Q'] = Q
    j1, clC = split_level(C, 3, n)
    r['splitC'] = [len(c) for c in clC] if clC else [20]
    i, c5 = split_level(B, 5, n)
    r['i'] = i
    if i is not None:
        r['list5'] = tuple(len(c) for c in c5)
        q = 5 ** i
        cnt = collections.Counter(x % q for x in B)
        rp = [x % q for x in P]; rq = [x % q for x in Q]
        r['same5'] = sorted(rp) == sorted(rq)
        if r['list5'] == (6, 6, 4, 4, 4):
            if rp[0] != rp[1] or rq[0] != rq[1]:
                case = 'delta=' if r['same5'] else 'delta!='
            elif rp[0] == rq[0]:
                case = 'alpha' if cnt[rp[0]] == 4 else 'beta'
            elif cnt[rp[0]] != cnt[rq[0]]:
                case = "beta'"
            else:
                case = 'gamma'
            r['case'] = case
    r['l7'], r['sizes7'] = first_live(B, 7, n)
    r['lC7'], r['sizesC7'] = first_live(C, 7, n)
    r['v7'] = vp(7, n)
    # pairs: congruent modulo 7^k for which k
    r['Pcong7'] = [k for k in range(1, r['v7'] + 1) if (P[0] - P[1]) % 7 ** k == 0]
    r['Qcong7'] = [k for k in range(1, r['v7'] + 1) if (Q[0] - Q[1]) % 7 ** k == 0]
    r['equalpairs'] = (P[0] == P[1], Q[0] == Q[1])
    return r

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
    print('family', fam.upper(), ': input lines', len(ins), 'output lines', len(outs))
    used = [False] * len(ins)
    # match outputs to inputs in order by label and modulus
    k = 0
    for o in outs:
        while k < len(ins) and not (ins[k][0] == o['label'] and ins[k][1] == o['n']):
            k += 1
        if k == len(ins):
            print('  UNMATCHED output', o['label']); k = 0; continue
        used[k] = True
        st = struct(ins[k][2], ins[k][1])
        rows.append((fam.upper(), o, st, ins[k]))
        k += 1
    if not all(used):
        print('  inputs without an output line:', [ins[t][0] for t in range(len(ins)) if not used[t]])
print('all rows', len(rows))
print('by family', dict(collections.Counter(r[0] for r in rows)))
print('by modulus', sorted(collections.Counter(r[1]['n'] for r in rows).items()))
# output against my structure
bad = 0
for fam, o, st, inp in rows:
    if st['split3'] != (20, 2, 2):
        print('NOT (20,2,2):', fam, o['label']); bad += 1; continue
    for key in ('j0', 'splitC'):
        if o[key] != st[key]:
            print('DIFF', key, fam, o['label'], o[key], st[key]); bad += 1
    if ('list5' in o) != ('list5' in st) or ('list5' in o and tuple(o['list5']) != st['list5']):
        print('DIFF list5', fam, o['label'], o.get('list5'), st.get('list5')); bad += 1
    oc = o.get('case'); sc = st.get('case')
    oc = {'delta': 'delta!='}.get(oc, oc)
    if oc != sc:
        print('DIFF case', fam, o['label'], oc, sc); bad += 1
    if 'l7' in o and (o['l7'] != st['l7'] or (o['sizes7'] is not None and tuple(o['sizes7']) != st['sizes7']) or ((o['sizes7'] is None) != (st['sizes7'] is None))):
        print('DIFF l7', fam, o['label'], o['l7'], o['sizes7'], st['l7'], st['sizes7']); bad += 1
    if o['total_out'] > o['T'] + o['S'] + o['W'] + o['Np']:
        print('COVER fails', fam, o['label']); bad += 1
    if (o['total_out'] == o['T'] + o['S'] + o['W'] + o['Np']) != o['disjoint']:
        print('DIFF disjoint', fam, o['label']); bad += 1
print('structure differences between the output lines and my recomputation:', bad)
tot = [r[1]['total_out'] for r in rows]
print('largest total', max(tot), 'met on', sum(1 for t in tot if t == max(tot)), 'moduli', sorted(set(r[1]['n'] for r in rows if r[1]['total_out'] == max(tot))))
print('rows with total 501954 by family:', dict(collections.Counter(r[0] for r in rows if r[1]['total_out'] == 501954)))
print("rows with 'equality' key:", dict(collections.Counter(r[0] for r in rows if r[1].get('equality'))))
keys = collections.defaultdict(set)
for fam, o, st, inp in rows:
    keys[fam].add(frozenset(o.keys()))
allk = set().union(*[set(k) for s in keys.values() for k in s])
for fam in 'ABCDEF':
    print('keys in family', fam, ': LA in every line:', all('LA' in k for k in keys[fam]), '; LA in some:', any('LA' in k for k in keys[fam]),
          '; equality in some:', any('equality' in k for k in keys[fam]), '; trade in some:', any('trade' in k for k in keys[fam]),
          '; V22A/V22Ab in some:', any(('V22A' in k or 'V22Ab' in k) for k in keys[fam]), '; same5 in every line with list5:', all(('same5' in k) or ('list5' not in k) for k in keys[fam]))

def rng(vals):
    vals = list(vals)
    return str(min(vals)) if min(vals) == max(vals) else '%d to %d' % (min(vals), max(vals))

print()
print('UNDER THE LIST (6,6,4,4,4):', sum(1 for r in rows if r[2].get('list5') == (6, 6, 4, 4, 4)))
bound = {'alpha': 501954, 'beta': 500662, "beta'": 498850, 'gamma': 498850, 'delta!=': 498850, 'delta=': 500584}
for case in ('alpha', 'beta', "beta'", 'gamma', 'delta!=', 'delta='):
    rs = [r for r in rows if r[2].get('case') == case]
    if not rs:
        print(case, 'none'); continue
    o = [r[1] for r in rs]
    print(case, '| n', len(rs), '| total', rng(x['total_out'] for x in o), '| S', rng(x['S'] for x in o), '| S5', rng(x['S5'] for x in o),
          '| S-S5', rng(x['S'] - x['S5'] for x in o), '| XW', rng(x['XW'] for x in o), '| Z', rng(x['Z'] for x in o), '| Np', rng(x['Np'] for x in o),
          '| splits', sorted(set(tuple(x['splitC']) for x in o), reverse=True), '| families', dict(collections.Counter(r[0] for r in rs)),
          '| all within bound', all(x['total_out'] <= bound[case] for x in o), '| max S', max(x['S'] for x in o))
print()
tr = [r for r in rows if r[2].get('case') == 'alpha' and r[1]['XW'] > 31848]
print('TRADE: case alpha with XW > 31848:', len(tr), '; XW values', sorted(set(r[1]['XW'] for r in tr)), '; families', dict(collections.Counter(r[0] for r in tr)),
      "; with key 'trade':", sum(1 for r in tr if r[1].get('trade')))
print('largest total with XW > 31848:', max(r[1]['total_out'] for r in tr), [ (r[0], r[1]['label'], r[1]['n']) for r in tr if r[1]['total_out'] == max(x[1]['total_out'] for x in tr)])
print('XW > 31848 outside case alpha:', [(r[0], r[1]['label'], r[2].get('case'), r[2].get('list5')) for r in rows if r[1]['XW'] > 31848 and r[2].get('case') != 'alpha'])
print('Z > 31848 anywhere outside case alpha:', [(r[0], r[1]['label'], r[2].get('case'), r[2].get('list5'), r[1]['Z']) for r in rows if r[1]['Z'] > 31848 and r[2].get('case') != 'alpha'])
by7 = collections.defaultdict(list)
for r in tr:
    by7[r[2]['sizes7'] if r[2]['sizes7'] else ('not one group' if r[2]['l7'] else 'no live level')].append(r)
X7 = {(4, 4, 4, 4, 4, 2, 2): 501450, (6, 4, 4, 4, 2, 2, 2): 501834, (6, 6, 4, 2, 2, 2, 2): 501834, (8, 4, 4, 2, 2, 2, 2): 501834}
for key, rs in sorted(by7.items(), key=lambda kv: -len(kv[1])):
    o = [r[1] for r in rs]
    b = X7.get(key, 501922)
    print(' ', key, '| n', len(rs), '| total', rng(x['total_out'] for x in o), '| S', rng(x['S'] for x in o), '| Np', rng(x['Np'] for x in o), '| X7 bound', b,
          '| all within', all(x['total_out'] <= b for x in o), '| l7', sorted(set(r[2]['l7'] for r in rs)), '| v7(n)', sorted(set(r[2]['v7'] for r in rs)),
          '| moduli', sorted(set(x['n'] for x in o)), '| families', dict(collections.Counter(r[0] for r in rs)))
print('  the (4,4,4,4,4,2,2) rows:')
for r in by7.get((4, 4, 4, 4, 4, 2, 2), []):
    o = r[1]
    print('    ', r[0], o['label'], '| n', o['n'], '| total', o['total_out'], '= T', o['T'], '+ S', o['S'], '+ W', o['W'], '+ Np', o['Np'], '| disjoint', o['disjoint'], '| XW', o['XW'], 'Z', o['Z'], '| case', r[2]['case'], '| sizesC7', r[2]['sizesC7'], '| P cong mod 7^k for k in', r[2]['Pcong7'], r[2]['Qcong7'])
print()
# P7 from the other side
oth = [r for r in rows if r[2].get('case') == 'alpha' and r[1]['Z'] == 31850 and (1 not in r[2]['Pcong7'] or 1 not in r[2]['Qcong7'])]
print('P7 other side: case alpha, Z = 31850, a pair with its elements in two classes modulo 7:', len(oth), '; XW values', sorted(set(r[1]['XW'] for r in oth)))
for r in oth:
    print('   ', r[0], r[1]['label'], '| n', r[1]['n'], '| XW', r[1]['XW'], '| total', r[1]['total_out'], '| l7', r[2]['l7'], r[2]['sizes7'], '| P', r[2]['Pcong7'], 'Q', r[2]['Qcong7'])
z50 = [r for r in rows if r[1]['Z'] == 31850]
print('all rows with Z = 31850:', len(z50), '; of them XW = 31850:', sum(1 for r in z50 if r[1]['XW'] == 31850), '; XW = 31848:', sum(1 for r in z50 if r[1]['XW'] == 31848), '; other XW:', sorted(set(r[1]['XW'] for r in z50) - {31848, 31850}))
print('rows with Z = 31850 and XW < 31850 where both pairs ARE congruent modulo 7:', [(r[0], r[1]['label'], r[1]['XW']) for r in z50 if r[1]['XW'] < 31850 and 1 in r[2]['Pcong7'] and 1 in r[2]['Qcong7']])
# pairs congruent modulo 7^l where l = live level of C
print()
eq = [r for r in rows if r[1]['total_out'] == 501954]
print('501954:', len(eq), [(r[0], r[1]['label'], r[1]['n'], 'equality' in r[1]) for r in eq])
print()
s16 = [r for r in rows if r[1]['splitC'] == [16, 2, 2]]
print('splitC (16,2,2):', len(s16), '; largest Z', max(r[1]['Z'] for r in s16), [(r[0], r[1]['label'], r[1]['Z'], r[2].get('case'), r[2].get('list5')) for r in s16])
print()
two = [r for r in rows if r[1]['twoA'] or r[1]['twoAb']]
print('eta not one-to-one:', len(two), sorted(set((r[1]['twoA'], r[1]['twoAb']) for r in two)), '; with |S| = N+ExcP for A or A\':', sum(1 for r in two if r[1]['S'] == r[1]['NpA'] + r[1]['excPA'] or r[1]['S'] == r[1]['NpAb'] + r[1]['excPAb']))
print('S not empty', sum(1 for r in rows if r[1]['S']), '; W not empty', sum(1 for r in rows if r[1]['W']), '; Exc(A) or Exc(A\') not empty', sum(1 for r in rows if r[1]['excA'] or r[1]['excAb']), '; not disjoint', sum(1 for r in rows if not r[1]['disjoint']))
out = [r for r in rows if r[2].get('list5') != (6, 6, 4, 4, 4)]
print('outside the list:', len(out), '; with list5 (parting at 5):', sum(1 for r in out if 'list5' in r[2]), '; never part at 5:', sum(1 for r in out if 'list5' not in r[2]),
      '; S5 not empty:', sum(1 for r in out if r[1].get('S5')), '; pairs of different residues mod 5^i:', sum(1 for r in out if 'list5' in r[2] and not r[2]['same5']))
print('largest |S - S5| over all with list5:', max(r[1]['S'] - r[1]['S5'] for r in rows if 'S5' in r[1]), '; largest AA', max(max(r[1]['AA'], r[1]['AAb']) for r in rows))
v22 = [r for r in rows if 'V22A' in r[1] or 'V22Ab' in r[1]]
print('V22 keys:', len(v22), dict(collections.Counter(r[0] for r in v22)), sorted(set([tuple(map(lambda z: tuple(z) if isinstance(z, (list, tuple)) else z, r[1][k])) for r in v22 for k in ('V22A', 'V22Ab') if k in r[1]])))
# total above 501954 anywhere? the largest outside the list
print('largest total outside the list:', max(r[1]['total_out'] for r in out))
# S14: n14 values in case alpha
print('n14 values (case alpha, l7 not None):', dict(collections.Counter(tuple(r[1]['n14']) for r in rows if 'n14' in r[1])))
print('case alpha with l7 None:', sum(1 for r in rows if r[2].get('case') == 'alpha' and r[2]['l7'] is None), '; with l7:', sum(1 for r in rows if r[2].get('case') == 'alpha' and r[2]['l7'] is not None))
# hypothesis of S14's last sentence: A one full group (4,4,4,4,2,2,2) at level l_A, pairs different residues mod 7^lA
def sizes7_of(X, n):
    return first_live(X, 7, n)
cnt = 0; viol = []
for fam, o, st, inp in rows:
    if st.get('case') != 'alpha':
        continue
    n = o['n']
    for X, Y, Z_ in ((st['C'] + st['P'], st['P'], st['Q']), (st['C'] + st['Q'], st['Q'], st['P'])):
        lA, sz = sizes7_of(X, n)
        if sz == (4, 4, 4, 4, 2, 2, 2):
            if sorted(x % 7 ** lA for x in st['P']) != sorted(x % 7 ** lA for x in st['Q']):
                cnt += 1
                if o['S'] > 7202:
                    viol.append((fam, o['label'], o['S']))
                break
print('case alpha, A or A\' one full group (4,4,4,4,2,2,2) at its first live level and pairs with different residues there:', cnt, '; with |S| > 7202:', viol)
print('RESULT: recount done')
