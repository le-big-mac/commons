# Second look: the first case of Theorem R1644+ (E(A) has a signing of the kind 11 or 13), in the main placement.
# The structure of A is the one that referee r1644b's family F4 uses (read in its program; built here by my own code):
# kind 11: a class T of ten modulo 11 (four with one residue modulo 7, six with the six others) and ten single classes
# of 11 congruent modulo 7; kind 13: T of eight (two and six) and twelve single classes of 13.  Z copies Y's residues.
import sys, random, time
import refcnt as rc, mainlib as ml
seed = int(sys.argv[1]); random.seed(seed)
out = open('t_kind-%d.out' % seed, 'w')
res = []
for rep in range(int(sys.argv[2])):
    q = 11 if rep % 2 == 0 else 13
    if q == 11: roles = [(0, 0)] * 4 + [(g, 0) for g in range(1, 7)] + [(0, c) for c in range(1, 11)]
    else: roles = [(0, 0)] * 2 + [(g, 0) for g in range(1, 7)] + [(0, c) for c in range(1, 13)]
    ysel = [0, 1, 2, 3] if (q == 11 and rep % 4 == 0) else random.sample(range(20), 4)
    rest = [i for i in range(20) if i not in ysel]; random.shuffle(rest)
    order = rest + ysel
    r7 = [roles[i][0] for i in order]; rq = [roles[i][1] for i in order]
    r7 += r7[16:20]; rq += rq[16:20]
    c5 = [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4; random.shuffle(c5)
    r5 = c5 + [0] * 8; r3 = [0] * 16 + [1] * 4 + [2] * 4
    n = 3 * 5 * 7 * q
    el = [rc.crt([r3[k], r5[k], r7[k], rq[k]], [3, 5, 7, q]) for k in range(24)]
    r = ml.analyze_main(n, el[:16], el[16:20], el[20:], 'kind %d' % q, out); res.append(r)
    print(rep, 'kind', q, 'n =', n, '| R', r['R'], '| A(B)', r['AB'], '| eta of the kind 7:', r['kind7_eta'], ', of the other kinds:', r['otherkind_eta'], '| list at 7:', r['list7'], '| A_7', r['A7']); sys.stdout.flush()
print('multisets:', len(res), '; with a signing of the kind 11 or 13 in E(A):', sum(1 for r in res if r['otherkind_eta'] > 0), '; largest |R|:', max(r['R'] for r in res), '; largest number of eta of the other kinds:', max(r['otherkind_eta'] for r in res), '; largest |R| + |A(B)|:', max(r['R'] + r['AB'] for r in res), '; no assertion failed')
