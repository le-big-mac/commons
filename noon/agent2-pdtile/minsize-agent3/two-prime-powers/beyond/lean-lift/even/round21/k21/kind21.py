"""Role K21.  The top of "the kind" (single elements at level 1 at every prime of 3*5*7*11*13*17*19) gone through by
types and counted exactly from the definition (lib21): S_3 = {0,1}, S_5 = {2..5}, S_7 = {6..11}, the nine others
12..20; T_11 = S_3 u S_5 u F11, F11 five further elements, j of them in S_7 (j = 0..5: all); T_13 = S_3 u S_5 u F13,
F13 three further elements, c of them in F11 (c = 0..3: all); T_19 = three elements, one triple for each multiset of
three of the five cells (S_3 u S_5; F11 without F13; F11 and F13; F13 without F11; the rest) that exists; T_17 one
of three fixed sets of five in turn.  (Where S_7 and the others can both serve, the order S_7 first or others first
alternates with j + c.)  ASSERTED for every system: the count is 248462 - c(c+1) - 2c', c' = the number of elements of
T_19 in F11, as Theorem 2 says.  The plan is that of the nineteen-element text's kind19.py (read).
usage: kind21.py SECONDS"""
import sys, time
from itertools import combinations_with_replacement
import lib21
M = 21
def single(p, S):
    S = sorted(S); assert len(S) == p - 1
    return (p, [1 + S.index(t) if t in S else 0 for t in range(M)])
def pieces(q, Ts):
    res = [None] * M; j = 0
    for T in Ts:
        for t in T: res[t] = j
        j += 1
    for t in range(M):
        if res[t] is None: res[t] = j; j += 1
    assert j == q, (q, j)
    return (q, res)
def make(cols):
    mods = [c[0] for c in cols]; n = 1
    for x in mods: n *= x
    return [lib21.crt([c[1][t] for c in cols], mods) for t in range(M)], n
t0 = time.time(); SECS = float(sys.argv[1])
S3, S5, S7, K = [0, 1], [2, 3, 4, 5], [6, 7, 8, 9, 10, 11], list(range(12, 21))
T17s = [[0, 6, 12, 17, 20], [2, 3, 7, 13, 19], [12, 13, 14, 15, 16]]
n_sys = 0; hist = {}; done = True; types = 0
for j in range(0, 6):
    F11 = S7[:j] + K[:5 - j]
    for c in range(0, 4):
        rest = [x for x in S7 + K if x not in F11]
        if (j + c) % 2: inside = F11[::-1]; outside = rest[::-1]
        else: inside = F11[:]; outside = rest[:]
        F13 = inside[:c] + outside[:3 - c]; assert len(set(F13)) == 3 and len(set(F13) & set(F11)) == c
        cells = {'S_3 u S_5': S3 + S5, 'F11 without F13': [x for x in F11 if x not in F13], 'F11 and F13': [x for x in F11 if x in F13],
                 'F13 without F11': [x for x in F13 if x not in F11], 'the rest': [x for x in S7 + K if x not in F11 and x not in F13]}
        for names in combinations_with_replacement(sorted(cells), 3):
            T19 = []; ok = True
            for nm in names:
                free = [x for x in cells[nm] if x not in T19]
                if not free: ok = False; break
                T19.append(free[-1] if (j + c) % 2 else free[0])
            if not ok: continue
            types += 1
            if time.time() - t0 > SECS: done = False; continue
            cp = len(set(T19) & set(F11))
            B, n = make([single(3, S3), single(5, S5), single(7, S7), pieces(11, [S3 + S5 + F11]), pieces(13, [S3 + S5 + F13]), pieces(17, [T17s[n_sys % 3]]), pieces(19, [T19])])
            cnt = lib21.count(B, n); want = 248462 - c * (c + 1) - 2 * cp
            assert cnt == want, (j, c, names, cnt, want)
            n_sys += 1; hist[(c, cp)] = hist.get((c, cp), 0) + 1
print('types (j, c, cells of T_19): %d; systems counted from the definition: %d (%s); in every one the count is 248462 - c(c+1) - 2c\' (ASSERTED); by (c, c\'): %s; with 248462: %d; seconds %d' % (types, n_sys, 'all types' if done else 'stopped by the clock', sorted(hist.items()), hist.get((0, 0), 0), time.time() - t0))
