"""copy B: more from the author's output files: the pairs in the trade multisets, case alpha by modulus, labels of family A"""
import ast, collections
D = '/home/agent3/lean/lift-check/even/round24d/r20a/'
exec_ns = {}
src = open('recount3.py').read()
src = src[:src.index('rows = []')]
exec(compile(src, 'recount3-head', 'exec'), exec_ns)
struct = exec_ns['struct']; split_level = exec_ns['split_level']; vp = exec_ns['vp']; first_live = exec_ns['first_live']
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
    assert len(ins) == len(outs)
    for inp, o in zip(ins, outs):
        assert inp[0] == o['label'] and inp[1] == o['n']
        rows.append((fam.upper(), o, struct(inp[2], inp[1]), inp))
def v3diff(pair, n):
    d = (pair[0] - pair[1]) % n
    if d == 0:
        return 'equal'
    return vp(3, d) if d % 3 == 0 else 0
print('THE 38 multisets with Z = 31850 (case alpha): label | n | XW | total | list at 7 | pairs equal? | v3 and v7 of the differences | j0, j1')
cnt_eq = collections.Counter()
for fam, o, st, inp in rows:
    if o['Z'] != 31850:
        continue
    n = o['n']; P, Q, C = st['P'], st['Q'], st['C']
    j1, _ = split_level(C, 3, n)
    dP = (P[0] - P[1]) % n; dQ = (Q[0] - Q[1]) % n
    desc = []
    for d in (dP, dQ):
        desc.append('equal' if d == 0 else 'v3=%d v7=%d v5=%d v11=%d' % (vp(3, d) if d % 3 == 0 else 0, vp(7, d) if d % 7 == 0 else 0, vp(5, d) if d % 5 == 0 else 0, vp(11, d) if d % 11 == 0 else 0))
    cnt_eq[(o['XW'], dP == 0, dQ == 0)] += 1
    print(' ', fam, o['label'], '|', n, '|', o['XW'], '|', o['total_out'], '|', st['sizes7'] if st['sizes7'] else ('not one group, l7=%s' % st['l7']), '|', desc, '| j0', st['j0'], 'j1', j1, '| lC7', st['lC7'], st['sizesC7'])
print('counts (XW, P equal elements, P\' equal elements):', dict(cnt_eq))
print()
print('case alpha by modulus: n | multisets | largest total | 467775 divides n')
bym = collections.defaultdict(list)
for fam, o, st, inp in rows:
    if st.get('case') == 'alpha':
        bym[o['n']].append(o['total_out'])
for n, ts in sorted(bym.items()):
    print(' ', n, len(ts), max(ts), n % 467775 == 0)
print('all cases of the list by modulus: n | multisets | largest total')
bym = collections.defaultdict(list)
for fam, o, st, inp in rows:
    if st.get('list5') == (6, 6, 4, 4, 4):
        bym[o['n']].append(o['total_out'])
for n, ts in sorted(bym.items()):
    print(' ', n, len(ts), max(ts))
print()
print('labels of family A with (XW, Z, total, S, Np, sizes7):')
for fam, o, st, inp in rows:
    if fam == 'A':
        print(' ', o['label'], '|', o['n'], '|', o['XW'], o['Z'], o['total_out'], o['S'], o['Np'], st['sizes7'], 'l7', st['l7'], '| pairs equal', st['equalpairs'])
print()
print('family F: pairs equal?, number of different values')
for fam, o, st, inp in rows:
    if fam == 'F':
        P, Q = st['P'], st['Q']; n = o['n']
        dP = (P[0] - P[1]) % n; dQ = (Q[0] - Q[1]) % n
        print(' ', o['label'], n, 'different values', len(set(inp[2])), '| P equal', dP == 0, 'Q equal', dQ == 0, '| v3 of differences', [vp(3, d) if d else 'equal' for d in (dP, dQ)], '| 3-adic valuation of n', vp(3, n), '| quotient of differences by 467775:', [d % 467775 for d in (dP, dQ)])
for name in ('fam-record.txt.out', 'fam-rec2.txt.out', 'fam-rec2-first.txt.out'):
    o = ast.literal_eval(open(D + name).read().strip())
    print(name, {k: o[k] for k in ('total_out', 'T', 'S', 'W', 'Np', 'XW', 'Z', 'disjoint')}, 'equality key:', o.get('equality'), 'LA key:', 'LA' in o, 'same5 key:', 'same5' in o)
print('RESULT: done')
