# Referee (section E, its own and unrefereed): tuples of classes of eight and six with the EXACT levels.
# For a class t with split level j_t and a common divisor d, v = v_3(d):
#   v < j_t: only signings of sum 0 (at most Z_t);  v = j_t: at most (Oe, ze);  v > j_t: at most (Og, zg)
#   (numbers of signings outside F_0 / of sum 0 that are bad at some d with that v).
# From the lines of T16's proof of Lemma S8 (eight) and from T18's Lemma K6 as it stands (six).
from itertools import product

# type: (O_stmt, z_stmt, Zfull, Oe, ze, Og, zg); z_stmt = the statement's M or |Z>=| (Zfull where O is empty)
EIGHT = {
    '(8)': [(0, 70, 70, 0, 70, 0, 70)],
    '(7,1)': [(0, 70, 70, 0, 0, 0, 0)],
    '(6,2)': [(4, 40, 70, 0, 40, 4, 40)],
    '(5,3)': [(8, 6, 70, 0, 0, 8, 6)],
    '(4,4)': [(0, 70, 70, 0, 36, 0, 36)],
    '(6,1,1)': [(k, 8 - k, 70, k, 8 - k, 0, 0) for k in range(0, 9)],
    '(5,2,1)': [(0, 70, 70, 0, 0, 0, 0)],
    '(4,3,1)': [(6, 0, 70, 6, 0, 0, 0)],
    '(4,2,2)': [(8, 24, 70, 8, 24, 0, 24)],
    '(3,3,2)': [(6, 4, 70, 2, 0, 4, 4)],
}
SIX = {
    '(6)': [(0, 20, 20, 0, 20, 0, 20)],
    '(5,1)': [(0, 20, 20, 0, 0, 0, 0)],
    '(3,2,1)': [(0, 20, 20, 0, 0, 0, 0)],
    '(4,2)': [(0, 20, 20, 0, 12, 0, 12)],
    '(3,3)': [(2, 2, 20, 0, 2, 2, 2)],     # ze = 2 from the statement's |Z>=| <= 2 (the proof has 0)
    '(4,1,1)': [(2, 0, 20, 2, 0, 0, 0)],
    '(2,2,2)': [(2, 8, 20, 2, 8, 0, 8)],
}

def positions(ranks):
    # relative positions of v: for each class '<', '=', '>'
    out = []
    rs = sorted(set(ranks))
    for rho in rs:
        out.append(tuple('=' if r == rho else ('>' if r < rho else '<') for r in ranks))   # v equal to that level
        out.append(tuple('>' if r <= rho else '<' for r in ranks))                         # v above it, below the next
    return out

def bound(objs, ranks, refined=True):
    k = len(objs)
    pos = positions(ranks)
    tot = 0
    for S in product([0, 1], repeat=k):
        if not any(S):
            continue
        js = max(ranks[t] for t in range(k) if S[t])
        orig = 1
        for t in range(k):
            O, z, Zf = objs[t][:3]
            orig *= O if S[t] else (z if (ranks[t] <= js and O > 0) else Zf)
        if not refined:
            tot += orig
            continue
        ref = 0
        for p in pos:
            term = 1
            for t in range(k):
                O, z, Zf, Oe, ze, Og, zg = objs[t]
                if S[t]:
                    term *= {'<': 0, '=': Oe, '>': Og}[p[t]]
                else:
                    term *= {'<': Zf, '=': ze, '>': zg}[p[t]]
            ref += term
        tot += min(orig, ref)
    return tot

def best(fams, refined=True):
    b = (-1, None)
    names = [list(f.keys()) for f in fams]
    for combo in product(*names):
        for objs in product(*[fams[i][combo[i]] for i in range(len(fams))]):
            for ranks in product(range(len(fams)), repeat=len(fams)):
                v = bound(objs, ranks, refined)
                if v > b[0]:
                    b = (v, combo, [o[:2] for o in objs], ranks)
    return b

print('eight and six, the plain expression (T16 Lemma P86: 224):', best([EIGHT, SIX], False))
print('eight and six, with the exact levels (T16 Remark P86\': 208):', best([EIGHT, SIX], True))
print('eight and eight, with the exact levels (my 752):', best([EIGHT, EIGHT], True))
print('eight, six, six, the plain expression (Lemma P866: 5120):', best([EIGHT, SIX, SIX], False))
r = best([EIGHT, SIX, SIX], True)
print('eight, six, six, with the exact levels:', r)
print('   row (8,6,6): 27232 + 850 + %d + 2178 = %d (above 34434 by %d)' % (r[0], 27232 + 850 + r[0] + 2178, 27232 + 850 + r[0] + 2178 - 34434))
