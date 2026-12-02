# Copy A: the record's residues against the clauses of Remark R24'' (no signings counted here).
from collections import Counter
n = 467775
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
assert len(B) == 24 and n == 3**5 * 5**2 * 7 * 11
def classes(M, q):
    d = {}
    for b in M:
        d.setdefault(b % q, []).append(b)
    return d
def split_level(M, p=3, top=6):
    for j in range(1, top + 1):
        if len(classes(M, p**j)) > 1:
            return j
    return None
def tree(M, depth=0, lab=''):
    j = split_level(M)
    if j is None:
        print('  ' * depth + '%s %d elements, never split (equal modulo 243): %s' % (lab, len(M), sorted(set(M))))
        return
    cl = classes(M, 3**j)
    print('  ' * depth + '%s %d elements, split level %d, sizes %s' % (lab, len(M), j, sorted((len(v) for v in cl.values()), reverse=True)))
    if len(M) > 2:
        for r, v in sorted(cl.items(), key=lambda kv: -len(kv[1])):
            tree(v, depth + 1)
j0 = split_level(B)
cl = classes(B, 3**j0)
sizes = sorted((len(v) for v in cl.values()), reverse=True)
print('j0 =', j0, '3-split', sizes)
big = [v for v in cl.values() if len(v) == 20][0]
pairs = [v for v in cl.values() if len(v) == 2]
C = big; P, Pp = pairs
print('P =', P, 'P\' =', Pp)
for q, name in ((5, '5'), (25, '25'), (7, '7'), (11, '11')):
    c = classes(B, q)
    print('B modulo', name, 'sizes', sorted((len(v) for v in c.values()), reverse=True),
          '| class of P:', len(c[P[0] % q]), 'P in one class:', P[0] % q == P[1] % q,
          '| class of P\':', len(c[Pp[0] % q]), 'P\' in one class:', Pp[0] % q == Pp[1] % q,
          '| P and P\' in the same class:', P[0] % q == Pp[0] % q)
    cc = classes(C, q)
    print('   C modulo', name, 'sizes', sorted((len(v) for v in cc.values()), reverse=True), 'classes met', len(cc))
print('3-tree of C:')
tree(C)
j1 = split_level(C)
cc3 = classes(C, 3**j1)
K8 = [v for v in cc3.values() if len(v) == 8][0]
K6s = [v for v in cc3.values() if len(v) == 6]
c5 = classes(B, 5)
six = [v for v in c5.values() if len(v) == 6]
four = [v for v in c5.values() if len(v) == 4]
for D in six:
    print('class of six modulo 5:', sorted(D), 'modulo 25 sizes', sorted(Counter(b % 25 for b in D).values(), reverse=True),
          '| single elements in K8:', sorted(b for b in D if Counter(x % 25 for x in D)[b % 25] == 1) == sorted(b for b in D if b in K8),
          '| elements in the two K6:', [sum(1 for b in D if b in K) for K in K6s])
for F in four:
    print('class of four modulo 5:', sorted(F), 'in C:', all(b in C for b in F), '| inside K8, K6, K6\':', [sum(1 for b in F if b in K) for K in [K8] + K6s])
print('pairs equal:', P[0] == P[1], Pp[0] == Pp[1])
