# copy T: the author's recount of the referees' multisets (families G, I) against the referees' own outputs
import ast, glob
R = '/home/agent3/lean/lift-check/even/round24d/r20a/'
A = '/home/agent3/lean/lift-check/even/round24d/referee-r20aa/'
M = '/home/agent3/lean/lift-check/even/round24d/referee-r20ab/'
def loadout(fn): return [ast.literal_eval(l) for l in open(fn) if l.startswith('{')]
def loadin(fn):
    out = []
    for l in open(fn):
        l = l.strip()
        if not l or l.startswith('#'): continue
        lab, n, bs = l.rsplit('|', 2)
        out.append((lab.strip(), int(n), sorted(int(x) for x in bs.split())))
    return out
# referee r20aa's outputs by label (several files may hold a label; they must agree)
aa = {}
for fn in sorted(glob.glob(A + '*.out')):
    try:
        for r in loadout(fn):
            if 'label' in r and 'total_out' in r:
                aa.setdefault(r['label'], []).append((fn.split('/')[-1], r))
    except Exception as e:
        pass
tot = same = miss = 0; diffs = []
for fam in 'gi':
    for r in loadout(R + 'r2-fam-%s.txt.out' % fam):
        lab = r['label']
        if ' r20aa ' not in lab: continue
        key = lab.split(' r20aa ', 1)[1]
        tot += 1
        if key not in aa: miss += 1; diffs.append(('no line of the referee', key[:50])); continue
        ok = True
        for fn, q in aa[key]:
            pairs = [('total_out', 'total_out'), ('T', 'T'), ('S', 'S'), ('Sp', 'Sp'), ('W', 'W'), ('Np', 'Np'), ('NpA', 'NpA'), ('NpAb', 'NpAp'), ('excA', 'excA'), ('excAb', 'excAp'), ('excPA', 'excPA'), ('excPAb', 'excPAp'), ('twoA', 'twoA'), ('twoAb', 'twoAp'), ('AA', 'AAA'), ('AAb', 'AAAp')]
            for a, b in pairs:
                if b in q and r[a] != q[b]: ok = False; diffs.append((key[:50], a, r[a], q[b], fn))
            sp = [s for s in q.get('sp', []) if s.get('i') == r.get('i')]
            if sp:
                if sp[0].get('S5') != r.get('S5'): ok = False; diffs.append((key[:50], 'S5', r.get('S5'), sp[0].get('S5'), fn))
                c = {'delta': 'delta!='}.get(r.get('case'), r.get('case'))
                if 'case' in sp[0] and r.get('case') is not None and sp[0]['case'] != c: ok = False; diffs.append((key[:50], 'case', r.get('case'), sp[0]['case'], fn))
        same += ok
print('referee r20aa: lines of families G and I:', tot, '; found in its outputs and equal on every common key:', same, '; not found:', miss)
for d in diffs[:20]: print('   ', d)
# referee r20ab's (ours): by the multiset
mine = {}
for fn in ['in-record.txt', 'in-mine.txt', 'in-extra.txt', 'in-three.txt', 'in-red.txt']:
    ins = loadin(M + fn)
    outs = []
    for ofn in {'in-record.txt': ['out-record.txt'], 'in-mine.txt': ['out-mine.txt', 'out-mine-b.txt'], 'in-extra.txt': ['out-extra.txt'], 'in-three.txt': ['out-three.txt'], 'in-red.txt': ['out-red.txt']}[fn]:
        outs += loadout(M + ofn)
    assert len(ins) == len(outs), (fn, len(ins), len(outs))
    for (lab, n, B), o in zip(ins, outs):
        assert o['n'] == n
        mine[(n, tuple(B))] = (lab, o)
hit = 0
for fam in 'abcdefghi':
    ins = loadin(R + 'r2-fam-%s.txt' % fam); outs = loadout(R + 'r2-fam-%s.txt.out' % fam)
    for (lab, n, B), r in zip(ins, outs):
        k = (n, tuple(B))
        if k in mine:
            hit += 1
            ml, o = mine[k]
            eq = all(r[a] == o[b] for a, b in [('total_out', 'out'), ('T', 'T'), ('S', 'S'), ('W', 'W'), ('Np', 'Np'), ('XW', 'XW'), ('Z', 'Z'), ('NpA', 'A_Np'), ('NpAb', 'Ap_Np'), ('excA', 'A_Exc'), ('AA', 'A_AA'), ('AAb', 'Ap_AA'), ('twoA', 'A_eta_twice'), ('twoAb', 'Ap_eta_twice')])
            print('  same multiset:', fam.upper(), '|', lab[:60], '| ours:', ml[:50], '|', r['total_out'], '=', r['T'], '+', r['S'], '+', r['W'], '+', r['Np'], '| ours', o['out'], '| equal on 14 keys:', eq)
print('multisets of the author\'s second runs that are multisets of our first-look counts:', hit)
print('RESULT: comparison printed')
