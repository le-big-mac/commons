# Referee: the necessary conditions of Remark R22'' held against every multiset with 131498 that my family runs met
# (lines "AT 131498" of fam-*.out; the counts there are exact).  Modulus 93555 (fam-1) or 42525 (fam-2).
import re, sys, glob

tot = 0
bad = 0
nonpair = 0
for fn in sorted(glob.glob('fam-*.out')):
    n = 93555 if fn == 'fam-1.out' else 42525
    for line in open(fn):
        if not line.startswith('AT 131498'):
            continue
        B = [int(x) for x in re.findall(r'\d+', line[line.index('['):])]
        assert len(B) == 22
        tot += 1
        C, P, Pp = B[:18], B[18:20], B[20:]
        vals = len(set(B))
        if vals > 11:
            nonpair += 1

        def sizes(X, q):
            d = {}
            for x in X:
                d[x % q] = d.get(x % q, 0) + 1
            return sorted(d.values(), reverse=True)
        c = {}
        c['n multiple of 93555'] = n % 93555 == 0
        c['(6,4,4,4,4) at 5'] = sizes(B, 5) == [6, 4, 4, 4, 4]
        c['P u P\' a class of four at 5'] = len(set(x % 5 for x in P + Pp)) == 1 and sum(1 for x in B if x % 5 == P[0] % 5) == 4
        c['(4,4,4,4,2,2,2) at 7'] = sizes(B, 7) == [4, 4, 4, 4, 2, 2, 2]
        c['P u P\' a class of four at 7'] = len(set(x % 7 for x in P + Pp)) == 1 and sum(1 for x in B if x % 7 == P[0] % 7) == 4
        c['A, A\' (4,4,4,2,2,2,2) at 7'] = sizes(C + P, 7) == [4, 4, 4, 2, 2, 2, 2] and sizes(C + Pp, 7) == [4, 4, 4, 2, 2, 2, 2]
        j1 = 2
        while len(set(x % 3 ** j1 for x in C)) == 1:
            j1 += 1
        cl = {}
        for x in C:
            cl.setdefault(x % 3 ** j1, []).append(x)
        c['C has 3-split (6,6,6)'] = sorted(len(v) for v in cl.values()) == [6, 6, 6]
        lev = []
        sub = []
        for v in cl.values():
            j = j1 + 1
            while j <= 5 and len(set(x % 3 ** j for x in v)) == 1:
                j += 1
            lev.append(j)
            d = {}
            for x in v:
                d[x % 3 ** j] = d.get(x % 3 ** j, 0) + 1
            sub.append((j, sorted(d.values())))
        c['three different split levels'] = len(set(lev)) == 3 and max(lev) <= 5
        sub.sort()
        c['the two lower classes part (2,2,2) (Lemma 666)'] = sub[0][1] == [2, 2, 2] and sub[1][1] == [2, 2, 2]
        s11 = sizes(B, 11) if n % 11 == 0 else None
        c['(2^11) at 11'] = s11 == [2] * 11
        ok = all(c.values())
        if not ok:
            bad += 1
        print(fn, 'different values', vals, 'split levels', sorted(lev), 'third class parts', sub[2][1], 'all conditions:', ok, '' if ok else [k for k, v in c.items() if not v])
print('multisets with 131498 met:', tot, ' not all conditions of Remark R22\'\' (as read off here):', bad, ' with more than eleven different values:', nonpair)
