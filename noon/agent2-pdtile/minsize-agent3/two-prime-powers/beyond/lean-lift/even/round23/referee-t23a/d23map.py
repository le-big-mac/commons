# Referee t23a: an observation of my own, checked by count.  In the four situations (e1), (e2), (f1), (f2) of T23's
# Proposition M2 the signings outside W are carried by the map of T23's Lemma D23,
#   eps -> (eps on C, -eps(u_1) at u_1),  D = C + {u_1} (twenty-two elements; C = B without S_3),
# to signings of D that do not have sum 0 and are bad at a divisor prime to 3: at 13^a 11^b in (e1), (e2), where D has
# the structures of N22's case (beta) (13: ((10,1^12); 0); 11: (12,1^10), the class of twelve = the single elements of
# 13), and at 11^a in (f1), (f2), where D is two full groups (1^11), (1^11) or one full group (2^11) of 11 and the
# image has twenty-two equal signs (N22's case (alpha)).
import sys, random
import numpy as np
from ex23 import MS, bad_at
from pred23 import compare2
from gen23 import build, p_spec, ALL, M

def sizes(D, p, i):
    g = D.groups(p, i)
    return sorted([sorted((len(v) for v in subs.values()), reverse=True) for subs in g.values()], reverse=True)

def main(seed, reps):
    rng = random.Random(seed); done = {}; bad = 0
    for rep in range(reps):
        for name in ('e1', 'e2', 'f1', 'f2'):
            perm = rng.sample(ALL, M); sp = {}
            if name == 'e1':
                T = perm[:11]; S13 = perm[11:]; S3 = T[:2]
                sp[13] = ('s', [T] + [[b] for b in S13]); sp[11] = ('s', [S13, T[:2]] + [[b] for b in T[2:]])
            elif name == 'e2':
                T = perm[:10]; T2 = perm[10:12]; S13 = perm[12:]; S3 = T2
                sp[13] = ('s', [T, T2] + [[b] for b in S13]); sp[11] = ('s', [S13 + T2] + [[b] for b in T])
            elif name == 'f1':
                S3 = perm[:2]
                sp[11] = ('s', [('s', [perm[:2]] + [[b] for b in perm[2:12]]), ('s', [[b] for b in perm[12:]])])
            else:
                S3 = perm[:2]
                sp[11] = ('s', [perm[:3]] + [perm[3+2*i:5+2*i] for i in range(10)])
            rem = [b for b in ALL if b not in S3]
            S = {3: sorted(S3), 5: sorted(rng.sample(rem, 4)), 7: sorted(rng.sample(rem, 6))}
            for p in (3, 5, 7): sp[p] = p_spec(p, S[p], rng)
            B = build(sp, rng)
            Dd, X, fails, other, ex = compare2(B)
            assert not fails and not other and name in Dd['notes'], (name, fails, other, Dd['notes'])
            if name in ('e1', 'e2'):
                new = Dd['X'][13]
                dexp = [(13, B.live_levels(13)[0]), (11, B.live_levels(11)[0])]
            else:
                new = np.setdiff1d(Dd['Z'][11], X['W'])
                dexp = [(11, B.live_levels(11)[0])]
            assert len(new) == 2
            for u1, u2 in (S3, S3[::-1]):
                keep = [b for b in ALL if b != u2]
                D = MS(22, B.k, {p: [B.res[p][b] for b in keep] for p in B.k})
                got = set(bad_at(D, dexp).tolist())
                for code in new.tolist():
                    z = 0; s = 0
                    for j, b in enumerate(keep):
                        bit = (code >> b) & 1
                        if b == u1: bit ^= 1
                        z |= bit << j; s += 2*bit - 1
                    okk = (z in got) and s != 0
                    if name in ('e1', 'e2'):
                        st13 = sizes(D, 13, dexp[0][1]); st11 = sizes(D, 11, dexp[1][1])
                        okk = okk and st13 == [[10] + [1]*12] and st11 == [[12] + [1]*10] and abs(s) == 2
                        # the class of twelve of 11 is the set of the single elements of 13
                        g13 = list(D.groups(13, dexp[0][1]).values())[0]; g11 = list(D.groups(11, dexp[1][1]).values())[0]
                        s13 = sorted(b for v in g13.values() if len(v) == 1 for b in v)
                        c12 = sorted([v for v in g11.values() if len(v) == 12][0])
                        okk = okk and s13 == c12
                    elif name == 'f1':
                        okk = okk and sizes(D, 11, dexp[0][1]) == [[1]*11, [1]*11] and abs(s) == 22
                    else:
                        okk = okk and sizes(D, 11, dexp[0][1]) == [[2]*11] and abs(s) == 22
                    if not okk: bad += 1; print('NOT AS SAID', name, B.integers(), S)
                    done[name] = done.get(name, 0) + 1
    print('d23map: seed', seed, '; images checked by situation (multisets x 2 choices of u_1 x 2 signings):', done, '; not as said:', bad)

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
