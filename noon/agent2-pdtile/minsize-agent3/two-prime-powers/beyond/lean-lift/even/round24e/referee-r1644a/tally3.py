ms = []
for f in ('t_main-1.out', 't_main-2.out', 't_kind-1.out', 't_main49-1.out'):
    n0 = len(ms)
    for line in open(f): ms.append(eval(line))
    print(f, len(ms) - n0)
L7 = [(4,4,4,4,4,2,2), (6,4,4,4,2,2,2), (6,6,4,2,2,2,2), (8,4,4,2,2,2,2), (8,6,2,2,2,2,2), (10,4,2,2,2,2,2), (12,2,2,2,2,2,2)]
print('multisets in the main placement, second look:', len(ms), '; by modulus:', sorted((n, sum(1 for r in ms if r['n'] == n)) for n in set(r['n'] for r in ms)))
seven = [r for r in ms if r['list7'] is not None]
print('B one full group at 7 with one of the seven lists:', len(seven), '; by list:', [sum(1 for r in seven if r['list7'] == s) for s in L7], '; with W > 0:', sum(1 for r in seven if r['W'] > 0), '; |R| = W:', sum(1 for r in seven if r['R'] == r['W']), '; |R| < W:', sum(1 for r in seven if r['R'] < r['W']))
print('largest |R| by list:', [max(r['R'] for r in seven if r['list7'] == s) for s in L7], '; largest |A(B)| by list:', [max(r['AB'] for r in seven if r['list7'] == s) for s in L7], '; largest |R| + |A(B)| by list:', [max(r['R'] + r['AB'] for r in seven if r['list7'] == s) for s in L7])
print('with a signing of the kind 11 or 13 in E(A):', sum(1 for r in ms if r['otherkind_eta'] > 0), ', of them with B one of the seven lists:', sum(1 for r in seven if r['otherkind_eta'] > 0), '; largest |R| among them:', max(r['R'] for r in ms if r['otherkind_eta'] > 0))
rest = [r for r in ms if r['list7'] is None]
print('not one of the seven lists:', len(rest), '; first live level of 7:', sorted((str(l), sum(1 for r in rest if str(r['l7']) == str(l))) for l in set(str(r['l7']) for r in rest)), '; largest |A_7| at that level:', max(r['A7'] for r in rest), '; largest |A(B)|:', max(r['AB'] for r in rest), '; largest |R|:', max(r['R'] for r in rest))
print('largest |R| + |A(B)| of all:', max(r['R'] + r['AB'] for r in ms), '; largest count outside sum 0:', max(r['out'] for r in ms), '; counts of 8706 for S\' outside N\'(B):', sum(1 for r in ms if r['SN'] == 8706))
# a multiset with the three necessary conditions of Statement 14 and a small count
c = [r for r in ms if r['n'] == 1155 and r['list7'] == (8,4,4,2,2,2,2) and r.get('y7') == (4,0,0,0,0,0,0) and r.get('z7') == (4,0,0,0,0,0,0) and r['AB'] == 1800]
print('main placement, (8,4,4,2,2,2,2) at 7 with Y u Z its class of eight, |A(B)| = 1792 + 8 on Z_1155:', len(c), 'multisets; their counts outside sum 0:', sorted(set(r['out'] for r in c)), '; |R|:', sorted(set(r['R'] for r in c)), '; III°:', sorted(set(r['IIIo'] for r in c)))
