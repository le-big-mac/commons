# Exhaustive: every multiset of EIGHT PAIRS on Z_945 with 3-split (6,6,4) whose residues modulo 105 are one of the
# multisets of pairs105.py with classes (4,4,4,2,2) modulo 5, (4,2,2,2,2,2,2) modulo 7 and S' not empty (|S'| + |N'| =
# 138 or 140), with EVERY 3-tree below the first split (levels 2 and 3 of 3: the nested partitions of the three pairs of
# K, of the three pairs of K', of the two pairs of D; relabelling the subclasses inside a group does not change "bad at
# d", by (F1) at the top level of 3 in d).  Exact counts by rfcore.  Held against 2348, the 336 and the 1872.
import sys, time, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc

t0 = time.time()
LIMIT = 640.0
def partitions_into(k, items):
    def rec(i, cur, used):
        if i == items:
            if used == k: yield tuple(cur)
            return
        if used + (items - i) < k: return
        for b in range(min(used + 1, k)):
            cur.append(b)
            yield from rec(i + 1, cur, max(used, b + 1))
            cur.pop()
    yield from rec(0, [], 0)
P5 = [p for p in partitions_into(5, 8)]
rows = [0, 0, 0, 1, 1, 1, 2, 2]
ROWRES = (1, 2, 0)
perms = []
for a in itertools.permutations(range(3)):
    for b in itertools.permutations(range(3, 6)):
        for c in itertools.permutations(range(6, 8)):
            perms.append(list(a) + list(b) + list(c)); perms.append(list(b) + list(a) + list(c))
def canon(p5, pair7):
    best = None
    for pm in perms:
        q = [p5[pm[i]] for i in range(8)]
        ren = {}; q = tuple(ren.setdefault(x, len(ren)) for x in q)
        inv = [0] * 8
        for i in range(8): inv[pm[i]] = i
        key = (q, tuple(sorted((inv[pair7[0]], inv[pair7[1]]))))
        if best is None or key < best: best = key
    return best
def crt3(a, m1, b, c):
    return next(x for x in range(a, 945, m1) if x % 5 == b and x % 7 == c)
def c7of(pair7):
    c7 = [0] * 8; nxt = 1
    for i in range(8):
        if i in pair7: c7[i] = 0
        else: c7[i] = nxt; nxt += 1
    return c7
# the bases
seen = set(); bases = []
for p5 in P5:
    sizes = sorted([2 * p5.count(b) for b in range(5)], reverse=True)
    if sizes != [4, 4, 4, 2, 2]: continue
    for pair7 in itertools.combinations(range(8), 2):
        key = canon(p5, pair7)
        if key in seen: continue
        seen.add(key)
        c7 = c7of(pair7)
        B = []
        for i in range(8):
            B += [next(x for x in range(105) if x % 3 == ROWRES[rows[i]] and x % 5 == p5[i] and x % 7 == c7[i])] * 2
        R = rc.analyse(B, 105)
        if R['Sp'] > 0: bases.append((p5, pair7, R['Sp'], R['Np']))
print('classes of pair-multisets on Z_105 with (4,4,4,2,2) at 5, (4,2,2,2,2,2,2) at 7:', len(seen), '; with S\' not empty:', len(bases),
      '; by (|S\'|, |N\'|):', {k: sum(1 for b in bases if (b[2], b[3]) == k) for k in sorted(set((b[2], b[3]) for b in bases))}, flush=True)
# nested partitions of k labelled pairs at two levels: all maps to (l1, l2), reduced to the nested partition
def shapes(k):
    out = {}
    for lab in itertools.product(range(9), repeat=k):
        l1 = [x // 3 for x in lab]
        r1 = {}; a = tuple(r1.setdefault(x, len(r1)) for x in l1)
        r2 = {}; b = tuple(r2.setdefault(x, len(r2)) for x in lab)
        out.setdefault((a, b), lab)
    return list(out.values())
S3 = shapes(3); S2 = shapes(2)
print('3-trees: for three pairs', len(S3), ', for two pairs', len(S2), '; for a multiset', len(S3) ** 2 * len(S2), flush=True)
count = 0; fails = 0; hist = {}; big = (-1,); bigIII = (-1,); done_bases = 0; at_top = []
for (p5, pair7, sp0, np0) in bases:
    if time.time() - t0 > LIMIT: break
    c7 = c7of(pair7)
    for la in S3:
        for lb in S3:
            for lc in S2:
                lab = list(la) + list(lb) + list(lc)
                B = []
                for i in range(8):
                    B += [crt3(ROWRES[rows[i]] + 3 * lab[i], 27, p5[i], c7[i])] * 2
                R = rc.analyse(B, 945)
                count += 1
                bad = []
                if R['split'] != (6, 6, 4): bad.append('split')
                if R['beyond'] > 2348: bad.append('beyond > 2348')
                if R['III'] > 336: bad.append('III > 336')
                if R['eq3'] > 1872: bad.append('eq3 > 1872')
                if R['Sp'] != sp0 or R['Np'] != np0: bad.append('S\' or N\' differs from the count modulo 105')
                if R['lowT']: bad.append('Lemma T')
                if bad:
                    fails += 1; print('FAILURE', bad, B, R, flush=True)
                hist[(R['Sp'], R['III'])] = hist.get((R['Sp'], R['III']), 0) + 1
                if R['beyond'] > big[0]: big = (R['beyond'], list(B))
                if R['beyond'] == 2348: at_top.append(list(B))
    done_bases += 1
print('bases done:', done_bases, 'of', len(bases), '; multisets counted:', count, '; failures:', fails, '; seconds', round(time.time() - t0))
print('largest count outside F_0:', big)
print('multisets with 2348 outside F_0 (15218 bad signings):', len(at_top), '; the first three:', at_top[:3])
print('number of multisets by (|S\'|, III outside F_0):', dict(sorted(hist.items())))
