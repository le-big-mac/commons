# reftest3.py (reftest2.py with one more assertion: when the class of ten has 3-split (6,2,2) at the last level of 3 of the modulus, |W| <= 2160 + 4 m_Q and at most 8846) -- second look: the statements added after the reports, held against exact counts (refcnt.py) on the
# multisets of reftest.py's builder.  usage: reftest2.py SEED SECONDS MODE
# Asserted: Remark T (a) (|W| <= 2256 + 4 m_Q and at most 8942 when the class of ten is not of 3-split (6,2,2)),
# Remark T (b) (case (i) by the 3-split of C, and |W| <= 4 X for the X of that split), Remark T (d) (9006),
# Lemma V in place with 8 (a pair over two classes under (4,4,4,4,2)), Lemma H1 (b) with 8 there,
# Remark R'' (a) (672 and 8966 outside (4,4,4,4,2)), Remark R'' (c) (the class of two shared by the two pairs: min |N'(A)| <= 118),
# and the old statements of reftest.check.
import sys, time, json
argv = sys.argv[:]
sys.argv = ['x', argv[1], argv[2], argv[3]]
import reftest as rt
import refcnt as rc

secs = float(argv[2])
variant = argv[4] if len(argv) > 4 else ''
if variant == 'trees':
    # never the full 3-tree by decree: the 3-splits of C and of the class of ten are drawn
    _tree3 = rt.tree3
    rt.tree3 = lambda k3, j0, full, skip: _tree3(k3, j0, False, skip)
if variant == 'shared':
    # (4,4,4,4,2) modulo 5 with the class of two shared by the two pairs, one element each
    _deal = rt.deal
    _perturb = rt.perturb

    def deal2(sizes, p, place):
        if p != 5:
            return _deal(sizes, p, place)
        cls = _deal((4, 4, 4, 4, 2), 5, 'Pis2')
        cls[15], cls[16] = cls[16], cls[15]
        return cls

    def perturb2(cls, p, a, b, c):
        return cls if p == 5 else _perturb(cls, p, a, b, c)
    rt.deal = deal2
    rt.perturb = perturb2
XB ={(9, 5): 570, (6, 4, 4): 566, (6, 6, 2): 562, (8, 4, 2): 556}
NB = {(9, 5): 8966, (6, 4, 4): 8950, (6, 6, 2): 8934, (8, 4, 2): 8910}


def split10(B, n):
    k3 = rc.v_p(n, 3)
    j0 = rc.split_level(B, 3, 1, k3)
    C = [B[i] for i in rc.classes(B, 3 ** j0)[0]]
    j1 = rc.split_level(C, 3, j0 + 1, k3)
    if j1 is None:
        return None, None
    cl = rc.classes(C, 3 ** j1)
    if tuple(len(c) for c in cl) != (10, 2, 2):
        return None, None
    C10 = [C[i] for i in cl[0]]
    j2 = rc.split_level(C10, 3, j1 + 1, k3)
    if j2 is None:
        return (10,), None
    return tuple(len(c) for c in rc.classes(C10, 3 ** j2)), j2


t0 = time.time()
viol = []
cnt = {'multisets': 0, 'T(a) applied': 0, 'T(a) largest count': 0, 'T(a) largest W - 4mQ': 0, 'T(b) applied': 0, 'V in place applied': 0, 'V in place largest': 0,
       'shared class of two applied': 0, 'shared class of two largest min nA': 0, 'shared class of two largest S': 0, 'largest union of the four pieces': 0}
tb = {}
t10 = {}
while time.time() - t0 < secs and len(viol) < 30:
    n, B = rt.build()
    r = rc.pieces(B, n)
    if r is None:
        continue
    cnt['multisets'] += 1
    rt.check(n, B, r, viol)

    def bad(msg):
        viol.append(msg + ' :: Z_%d %s %s' % (n, B, json.dumps(r, default=str)))
    cnt['largest union of the four pieces'] = max(cnt['largest union of the four pieces'], r['BAD'])
    if r['T'] + r['S'] + r['W'] + r['NP'] > 9006: bad('Remark T (d) fails')
    if r['splitC'] == (10, 2, 2):
        s10, j2 = split10(B, n)
        if s10 == (6, 2, 2) and j2 == rc.v_p(n, 3):
            cnt['81 applied'] = cnt.get('81 applied', 0) + 1
            cnt['81 largest count'] = max(cnt.get('81 largest count', 0), r['BAD'])
            cnt['81 largest W - 4mQ'] = max(cnt.get('81 largest W - 4mQ', 0), r['W'] - 4 * r['mQ'])
            if r['W'] > 2160 + 4 * r['mQ']: bad('no III of the class of ten: W > 2160 + 4 m_Q')
            if r['BAD'] > 8846: bad('no III of the class of ten: more than 8846')
        key = str(s10)
        st = t10.setdefault(key, [0, 0, 0])
        st[0] += 1; st[1] = max(st[1], r['BAD']); st[2] = max(st[2], r['W'] - 4 * r['mQ'])
        if s10 != (6, 2, 2):
            cnt['T(a) applied'] += 1
            cnt['T(a) largest count'] = max(cnt['T(a) largest count'], r['BAD'])
            cnt['T(a) largest W - 4mQ'] = max(cnt['T(a) largest W - 4mQ'], r['W'] - 4 * r['mQ'])
            if r['W'] > 2256 + 4 * r['mQ']: bad('Remark T (a) fails: W')
            if r['BAD'] > 8942: bad('Remark T (a) fails: 8942')
    else:
        cnt['T(b) applied'] += 1
        sc = r['splitC']
        st = tb.setdefault(str(sc), [0, 0, 0])
        st[0] += 1; st[1] = max(st[1], r['BAD']); st[2] = max(st[2], r['W'])
        if r['W'] > 4 * XB.get(sc, 530): bad('Remark T (b) fails: W')
        if r['BAD'] > NB.get(sc, 8806): bad('Remark T (b) fails: count')
    if r['heavy'] == (4, 4, 4, 4, 2):
        if not r['Cmisses']:
            for pin, na in ((r['P2in'], r['nA']), (r['Pin'], r['nA2'])):
                if len(pin) == 2:
                    cnt['V in place applied'] += 1
                    cnt['V in place largest'] = max(cnt['V in place largest'], na)
                    if na > 8: bad('Lemma V in place with 8 fails')
            if (len(r['Pin']) == 2 or len(r['P2in']) == 2) and r['S'] > 8: bad('Lemma H1 (b), a pair over two classes, with 8 fails')
        if r['Cmisses'] == [2] and len(r['Pin']) == 2 and len(r['P2in']) == 2:
            cnt['shared class of two applied'] += 1
            cnt['shared class of two largest min nA'] = max(cnt['shared class of two largest min nA'], min(r['nA'], r['nA2']))
            cnt['shared class of two largest S'] = max(cnt['shared class of two largest S'], r['S'])
            if max(r['nA'], r['nA2']) > 118: bad("Remark R'' (c), shared class of two: |N'(A)| > 118")
print('reftest3 seed %s mode %s: %.0f seconds; violations: %d' % (argv[1], argv[3], time.time() - t0, len(viol)))
for v in viol[:30]:
    print('VIOLATION', v)
print(json.dumps(cnt))
print('case (i), by the 3-split of C (multisets, largest count outside sum 0, largest W):', json.dumps(dict(sorted(tb.items(), key=lambda kv: -kv[1][1]))))
print('C of 3-split (10,2,2), by the 3-split of the class of ten (multisets, largest count, largest W - 4 m_Q):', json.dumps(dict(sorted(t10.items(), key=lambda kv: -kv[1][1]))))
