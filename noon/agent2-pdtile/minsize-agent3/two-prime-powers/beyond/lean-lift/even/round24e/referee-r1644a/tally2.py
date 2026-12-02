# Lemma S+ on the counts of my first look (both unions heavy): S' outside N'(B) at most F + e + 6t(a) + 6t(a'), no term 2
import rformulas as rf
H20 = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)}
rs = []
for f in ('run_named.out', 'run_named2.out', 't_row24-1.out', 't_row24-2.out', 't_row24-3.out'):
    for line in open(f): rs.append(eval(line))
both = [r for r in rs if r['heavy'] and r['A'][0] == 'heavy' and r['Ap'][0] == 'heavy']
eq = 0; kinds = {}
for r in both:
    a = tuple(sorted(r['A'][1], reverse=True)); a2 = tuple(sorted(r['Ap'][1], reverse=True))
    e = 512 if (a in H20 or a2 in H20) else 768
    b = r['F'] + e + 6 * rf.t_of(a) + 6 * rf.t_of(a2)
    assert r['SN'] <= b, r
    eq += int(r['SN'] == b)
    k = ('(4,4,4,4,4) twice' if a == a2 == (4,4,4,4,4) else '(4,4,4,4,4) beside another list' if (4,4,4,4,4) in (a, a2) else 'neither (4,4,4,4,4)')
    kinds[k] = kinds.get(k, 0) + 1
print('first look: multisets with both unions heavy:', len(both), '; S\' outside N\'(B) at most the bound without the term 2 in all; equal to it in', eq, '; by kind:', kinds)
ms = []
for f in ('t_main-try.out' if False else 't_main-1.out', 't_main-2.out', 't_kind-1.out'):
    try:
        for line in open(f): ms.append(eval(line))
    except FileNotFoundError: pass
print('second look: multisets in the main placement on file:', len(ms), '; S\' outside N\'(B) at most 8706 in all:', all(r['SN'] <= 8706 for r in ms), '; equal to 8706 in', sum(1 for r in ms if r['SN'] == 8706))
L7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
for s in L7:
    rr = [r for r in ms if r['list7'] == s]
    if rr: print(s, ': multisets', len(rr), '; with W > 0:', sum(1 for r in rr if r['W'] > 0), '; |R| = W in', sum(1 for r in rr if r['R'] == r['W']), ', |R| < W in', sum(1 for r in rr if r['R'] < r['W']), '; largest |R|', max(r['R'] for r in rr), '; largest |A(B)|', max(r['AB'] for r in rr), '; largest |R| + |A(B)|', max(r['R'] + r['AB'] for r in rr), '; other kinds present in', sum(1 for r in rr if r['otherkind_eta'] > 0))
rr = [r for r in ms if r['list7'] is None]
print('not one of the seven lists: multisets', len(rr), '; largest |R|', max(r['R'] for r in rr), '; largest |A_7(B)| at the first live level', max(r['A7'] for r in rr), '; largest |A(B)|', max(r['AB'] for r in rr), '; largest |R| + |A(B)|', max(r['R'] + r['AB'] for r in rr), '; with other kinds:', sum(1 for r in rr if r['otherkind_eta'] > 0), '; first live levels of 7:', sorted(set(str(r['l7']) for r in rr)))
print('all: largest |R| + |A(B)|:', max(r['R'] + r['AB'] for r in ms), '; largest count outside sum 0:', max(r['out'] for r in ms), '; moduli:', sorted(set(r['n'] for r in ms)))
