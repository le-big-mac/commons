"""H24: the table of all structures of a level of 5 for twenty-four elements that carry a signing outside F_0 bad at 5^i
(Tool 1), sorted into the cases of Theorem H24; every number that the text quotes is asserted here.
A structure here is (the full groups, each a list of five class sizes; lam = the sizes of the classes outside the full
groups; g = the number of groups that are not full).  Tool 1's number does not depend on g; the cases do."""
from math import comb
from itertools import combinations_with_replacement
from collections import Counter, defaultdict
M = 24
QUIET = __name__ != "__main__"
def say(*x):
    if not QUIET: print(*x)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def parts(n, k, mx=None):
    """partitions of n into exactly k parts >= 1, non-increasing"""
    if mx is None: mx = n
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n - (k - 1), mx), 0, -1):
        if a * k < n: break
        for rest in parts(n - a, k - 1, a): yield (a,) + rest
def even_parts(n, mx=None):
    """partitions of the even number n into even parts >= 2"""
    if mx is None: mx = n
    if n == 0: yield (); return
    for a in range(min(n, mx), 1, -2):
        if a % 2: continue
        for rest in even_parts(n - a, a): yield (a,) + rest
FULL = [g for n in range(5, M + 1) for g in parts(n, 5) if len(set(x % 2 for x in g)) == 1]
def full_multisets():
    out = []
    def rec(start, left, cur):
        if cur: out.append(tuple(sorted(cur, reverse=True)))
        for t in range(start, len(FULL)):
            s = sum(FULL[t])
            if s <= left: rec(t, left - s, cur + [FULL[t]])
    rec(0, M, [])
    return out
def sums_of(g):
    """dict common sum -> number of patterns of the full group g with five equal sums"""
    lo = min(g); d = {}
    for s in range(-lo, lo + 1):
        if (s - lo) % 2: continue
        d[s] = 1
        for r in g: d[s] *= comb(r, (r + s) // 2)
    return d
def tool1(full, lam):
    """the number of signings outside F_0 that are bad at 5^i when level i has exactly these groups (exact: (F1) with x = 1 in both directions)"""
    tot = {0: 1}
    for g in full:
        new = defaultdict(int)
        for a, ca in tot.items():
            for s, cs in sums_of(g).items(): new[a + s] += ca * cs
        tot = new
    w = 1
    for u in lam: w *= Z(u)
    return (sum(tot.values()) - tot.get(0, 0)) * w
NP = {10: 2, 12: 8, 14: 34}                       # N' of ten, twelve, fourteen elements (Lemmas N, N12, N14)
NPL = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 32, 16: 128}   # the n'(r) of N24's Lemma E24 (c)
A24 = 2056; OTHERS = 14572                         # N24's Lemma A24; N24's Lemma C24, the sum of the numbers from 7 on
def name(full, lam, g):
    def one(t):
        c = Counter(t); return '(' + ','.join(('%d^%d' % (a, c[a]) if c[a] > 1 else '%d' % a) for a in sorted(c, reverse=True)) + ')'
    return '+'.join(one(t) for t in full) + (' ; classes outside ' + one(lam) + ' in %d group%s' % (g, '' if g == 1 else 's') if lam else ' ; nothing outside')
rows = []; kinds = Counter(); nosign = 0
for full in full_multisets():
    R = M - sum(sum(g) for g in full)
    if R % 2:                                         # an odd number outside the full groups: a class of odd size in a group that is not full
        nosign += 1; continue
    for lam in even_parts(R):
        P = tool1(full, lam)
        for g in range((len(lam) + 3) // 4, len(lam) + 1):
            if len(lam) == 0 and g != 0: continue
            rows.append((full, lam, g, P))
say('structures (full groups; classes outside, all even; number of groups that are not full) of a level of 5 for twenty-four elements: %d ; multisets of full groups with an odd number of elements outside (no signing bad at 5^i): %d' % (len(rows), nosign))
case = {}; best = defaultdict(list); INFO = {}; E24PARTS = {}
EXC = {(((13, 3, 1, 1, 1), (1, 1, 1, 1, 1)), ()): 12, (((13, 1, 1, 1, 1), (3, 1, 1, 1, 1)), ()): 12,
       (((13, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2,)): 8, (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (14,)): 8}
O24 = ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1))
C5 = {(((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2, 2, 2), 3): 254 + 20 + 6,      # 280 since the reports (both referees); as returned 1202
      (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (10, 2, 2), 3): 2 * comb(10, 4)}
excfound = set()
for full, lam, g, P in rows:
    R = sum(lam); nf = len(full); single = any(1 in t for t in full); ng = nf + g
    if P == 0:
        c = 'none'; bound = None
    elif nf == 1:
        H = full[0]; assert H[0] % 2 == 0
        if R == 0: c = 'heavy'; bound = None
        elif R <= 6:
            c = 'E24'                                 # N24's Lemma E24: p + t + t'' + 2056 with Z(R) for the classes outside
            p = tool1(full, (R,))
            t = 1
            for s in H: t *= Z(s) + NPL[s]
            t0 = 1
            for s in H: t0 *= Z(s)
            t = (t - t0) * Z(R)
            s1, s5 = H[0], H[4]; rest = list(H[1:4])
            if s1 + s5 <= 12: t2 = 0
            elif s1 + s5 == 14:
                t2 = 2 * Z(R)
                for s in rest: t2 *= comb(s, s // 2 + 1)
            else:
                t2 = (8 if s1 + s5 == 16 else 32) * Z(R)
                for s in rest: t2 *= Z(s)
            bound = p + t + t2 + A24; E24PARTS[(H, R)] = (p, t, t2, bound)
        else:
            c = 'E+'                                  # Lemma E+ of this text: one even full group, at least eight others
            assert H[0] + H[4] <= 10 and max(lam) <= 14
            big = [u for u in lam if u >= 10]; assert len(big) <= 1
            T = 0
            if big:
                T = NP[big[0]]
                for s in H: T *= Z(s)
                for u in lam: T *= (Z(u) if u != big[0] else 1)
            X = 68 if (H == (2, 2, 2, 2, 2) and lam == (14,)) else 0
            assert (max(lam) == 14) == (X == 68)
            bound = P + T + X + A24
    else:
        if single and ng <= 4:
            # Lemma M of this text.  Exceptions: a full group with largest + least size >= 14, or a class of fourteen outside
            exc = any(t[0] + t[4] >= 14 for t in full) or any(u >= 14 for u in lam)
            assert all(t[0] + t[4] <= 16 for t in full) and all(u <= 14 for u in lam)
            if full == O24: c = 'O24'; bound = P + 16 + A24; assert lam == () and P == 12870
            else:
                c = 'M'
                if exc:
                    assert (full, lam) in EXC, (full, lam); excfound.add((full, lam)); X = EXC[(full, lam)]
                else: X = 0
                assert all(t[0] + t[4] <= 14 for t in full)
                bound = P + X + A24
        elif not single:
            c = 'V'                                   # Lemma V of this text: no class of one element: two even full groups, every class of two, four or six elements
            assert nf == 2 and all(t[4] >= 2 and t[0] % 2 == 0 for t in full) and all(u <= 4 for u in lam) and max(t[0] for t in full) <= 6
            assert all(t[0] + t[4] <= 8 for t in full)
            bound = P + A24
        else:
            assert ng >= 5
            if (full, lam, g) in C5:                  # Lemma C5 of this text: the two structures with 2016, five groups
                c = 'C5'; MIX = C5[(full, lam, g)]; assert ng == 5; bound = P + MIX + A24
            else:
                c = 'C'; bound = P + OTHERS           # crude: Tool 1's number + 14572
    kinds[c] += 1; case[(full, lam, g)] = c
    INFO[(full, lam, g)] = dict(case=c, P=P, bound=bound, X=(X if c in ('E+', 'M') else (16 if c == 'O24' else None)), T=(T if c == 'E+' else 0), MIX=(MIX if c == 'C5' else 0))
    if c == 'E+': INFO[(full, lam, g)]['T32'] = (T // 34 * 32 if (big and big[0] == 14) else T)       # with N24's Proposition T24 (a): 32 for 34 at a class of fourteen
    if c in ('C', 'C5'):                             # Statement 4c: T'' is empty, and without a live level below i: Pure_i and A(B)
        assert all(t[0] + t[4] <= 10 for t in full) and all(u <= 10 for u in lam), (full, lam)
        INFO[(full, lam, g)]['nolow'] = P + A24
    if bound is not None: best[c].append((bound, P, name(full, lam, g)))
assert excfound == set(EXC), excfound
assert sum(kinds.values()) == len(rows)
say('by case (each structure in exactly one):', dict(kinds))
for c in ('E24', 'O24', 'E+', 'M', 'V', 'C5', 'C'):
    l = sorted(best[c], reverse=True)
    say('case %s: %d structures; bound (Tool 1 number) from the top: ' % (c, len(l)) + '; '.join('%s: %d (%d)' % (nm, b, p) for b, p, nm in l[:8]))
top = {c: max(best[c])[0] for c in best}
say('largest bound by case:', top)
e24 = sorted(set(b for b, p, nm in best['E24']), reverse=True)
assert e24[0] == 17440 and e24[1] == 16456, e24[:3]
assert [nm for b, p, nm in best['E24'] if b == 17440] == ['(6,4^4) ; classes outside (2) in 1 group']
assert len(set((nm.split(' ;')[0], sum(lam)) for (full, lam, g), cc in case.items() if cc == 'E24' for nm in [name(full, lam, g)])) == 22   # N24's "22 structures under rule E"
assert top['O24'] == 14942
assert top['E+'] == 8960 + 2056 == 11016
assert top['M'] == 10296 + 12 + 2056 == 12364
maxPC = max(p for b, p, nm in best['C']); assert maxPC == 1680 and top['C'] == 1680 + 14572 == 16252
assert sorted(b for b, p, nm in best['C5']) == [2016 + 280 + 2056, 2016 + 420 + 2056] == [4352, 4492] and all(p == 2016 for b, p, nm in best['C5']) and 2016 + 1202 + 2056 == 5274 and top['C5'] == 4492
maxPC2 = max(p for b, p, nm in best['V']); assert maxPC2 == 1632 and top['V'] == 1632 + 2056 == 3688
say('the largest Tool 1 number: case C %d ; case V (two even full groups) %d' % (maxPC, maxPC2))
say('with T15\'s 1204 for 1202 (OTHERS = 14574): case C at most', maxPC + 14574, '; case (a) at most 14574 ; case C5 does not move (since the reports)')
assert max(top.values()) == 17440 and sorted(top.values())[-2] == 16252
above = sorted(set((b, nm.split(' ;')[0]) for b, p, nm in best['E24'] if b > 16252), reverse=True)
assert above == [(17440, '(6,4^4)'), (16456, '(6^2,4^2,2)'), (16392, '(8,4^3,2)')], above
assert all(sum(lam) == 2 for (full, lam, g), cc in case.items() if cc == 'E24' and INFO[(full, lam, g)]['bound'] > 16252)
say('not heavy, the lowest level of 5 with a signing outside F_0: at most 17440; more than 16252 only for ((6,4,4,4,4); 2), ((6,6,4,4,2); 2), ((8,4,4,4,2); 2): %s' % above)
# ---- the numbers that the text quotes, asserted ----
assert len(rows) == 661 and nosign == 145 and 'none' not in kinds
assert kinds['M'] == 331 and kinds['C'] + kinds['C5'] + kinds['V'] == 98 and kinds['O24'] == 1 and kinds['E+'] == 157 and kinds['E24'] == 61 and kinds['heavy'] == 13 and len(kinds) == 8
KV = kinds['V']; KC = kinds['C']; assert KV == 7 and KC == 89 and kinds['C5'] == 2
vv = sorted(set(p for b, p, nm in best['V']), reverse=True); assert vv[:3] == [1632, 1630, 1568]
assert e24[:8] == [17440, 16456, 16392, 16072, 15556, 15512, 15496, 15296]
ep = sorted(set(b for b, p, nm in best['E+']), reverse=True)
assert ep[:6] == [11016, 10696, 10456, 10256, 10216, 10076], ep[:8]
assert INFO[(((4, 4, 2, 2, 2),), (10,), 1)]['T'] == 576 and INFO[(((2, 2, 2, 2, 2),), (14,), 1)]['T'] == 1088 and INFO[(((2, 2, 2, 2, 2),), (14,), 1)]['P'] == 6864
pc = sorted(set(p for b, p, nm in best['C']), reverse=True); assert pc[:2] == [1680, 1600], pc[:3]
assert sorted(nm for b, p, nm in best['C5'] if p == 2016) == ['(1^5)+(1^5) ; classes outside (10,2^2) in 3 groups', '(9,1^4)+(1^5) ; classes outside (2^3) in 3 groups']
assert [nm for b, p, nm in best['V'] if p == 1632] == ['(4^2,2^3)+(2^5) ; nothing outside']
assert sorted(nm for b, p, nm in best['M'] if b == 12364) == ['(13,1^4)+(3,1^4) ; nothing outside', '(13,3,1^3)+(1^5) ; nothing outside']
assert INFO[(((6, 4, 4, 4, 4),), (2,), 1)]['P'] == 15384 == (2 * comb(6, 4) * 4 ** 4 + 2 * comb(6, 5)) * 2
# by the modulus (Statement 5 (e)): the largest p + t + t'' of case E24, and the other cases with 8 or 2048 for 2056
ptt = max(b - A24 for b, p, nm in best['E24']); assert ptt == 15384
assert [nm for b, p, nm in best['E24'] if b - A24 == 15384] == ['(6,4^4) ; classes outside (2) in 1 group']
assert ptt + 2048 == 17432 > top['C'] and ptt + 8 == 15392
assert max(top['E+'], top['M'], top['O24'], top['V'], top['C5']) - A24 + 8 == 12870 + 16 + 8 < 15392 and 1680 + 1202 + 330 + 26 + 8 == 3246 < 15392
assert 26696 - 17440 == 9256
# an independent count of the 661 structures and of the 145 multisets, by generating functions
def polymul(a, b):
    c = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j <= M: c[i + j] += x * y
    return c
f = [1] + [0] * M
for t in FULL:
    geo = [1 if k % sum(t) == 0 else 0 for k in range(M + 1)]; f = polymul(f, geo)
f[0] -= 1                                           # at least one full group
# w[R][c] = the number of ways to write the even number R as a sum of c even parts
w = [[0] * (M + 1) for _ in range(M + 1)]; w[0][0] = 1
for part in range(2, M + 1, 2):
    for R in range(part, M + 1):
        for c in range(1, M + 1): w[R][c] += w[R - part][c - 1]
tot = 0; odd = 0
for sz in range(5, M + 1):
    R = M - sz
    if R % 2: odd += f[sz]; continue
    tot += f[sz] * (1 if R == 0 else sum(w[R][c] * (c - (c + 3) // 4 + 1) for c in range(1, M + 1)))
assert tot == len(rows) == 661 and odd == nosign == 145, (tot, odd)
say('the number of structures counted a second way (generating functions): %d ; of the multisets of full groups with an odd number outside: %d' % (tot, odd))
assert sorted(nm for b, p, nm in best['C'] if p == 1680) == sorted(['(7,3,1^3)+(1^5) ; classes outside (2^3) in 3 groups', '(7,1^4)+(3,1^4) ; classes outside (2^3) in 3 groups', '(7,1^4)+(1^5) ; classes outside (4,2^2) in 3 groups', '(3,1^4)+(1^5) ; classes outside (8,2^2) in 3 groups', '(1^5)+(1^5) ; classes outside (8,4,2) in 3 groups'])
assert INFO[(((4, 4, 4, 2, 2),), (8,), 1)]['P'] == 8960 == 2 * 4 ** 3 * 70
assert INFO[(((4, 4, 2, 2, 2),), (10,), 1)]['P'] == 8064 and 8064 + 576 + 2056 == 10696 and 6864 + 1088 + 68 + 2056 == 10076 and 17440 - 16252 == 1188
assert 2 * comb(9, 5) * 2 ** 3 == 2016 == 2 * comb(10, 5) * 2 * 2 and 2 * comb(13, 7) * 3 == 10296
# ---- the rule-E lines of N24's own table output, held against the numbers computed here ----
import re
def n24sizes(txt):
    out = []
    for part in txt.split(','):
        if '^' in part:
            x, k = part.split('^'); out += [int(x)] * int(k)
        else: out.append(int(part))
    return tuple(out)
seen24 = 0
for line in open('/home/agent3/lean/lift-check/even/round-n24/n24/tab24.out'):
    m = re.match(r"^\s+\(\((.*)\); (\d+)\): (\d+) \+ (\d+) \+ (\d+) \+ 2056 = (\d+)\s*$", line)
    if m:
        key = (n24sizes(m.group(1)), int(m.group(2)))
        assert E24PARTS[key] == tuple(int(m.group(j)) for j in (3, 4, 5, 6)), (key, E24PARTS[key], line)
        seen24 += 1
assert seen24 == 14 and len(E24PARTS) == 22
say("N24's table output (tab24.out): its %d printed lines of rule E (p + t + t'' + 2056 = sum) agree with the numbers computed here; structures under rule E: %d" % (seen24, len(E24PARTS)))
# ---- after the reports ----
assert 2016 + 1204 + 2056 == 5276 and 2016 + 14572 == 16588 and 2 * comb(6, 4) * 4 ** 4 == 7680      # sums that the text names
assert sum(1 for (full, lam, g), cc in case.items() if cc == 'C' and len(full) + g >= 6) == 36 and sum(1 for (full, lam, g), cc in case.items() if cc == 'C' and len(full) + g == 5) == 53
assert 125 * 7 * 11 == 9625 and 24 - 5 - 3 * 2 == 13 and 24 - 5 - 5 - 2 * 2 == 10
assert max(v['nolow'] for v in INFO.values() if v['case'] == 'C') == 1680 + 2056 == 3736 and max(v['nolow'] for v in INFO.values() if v['case'] == 'C5') == 2016 + 2056 == 4072
S14 = (((2, 2, 2, 2, 2),), (14,), 1)
assert INFO[S14]['T'] == 1088 and INFO[S14]['T32'] == 1024 and 6864 + 1024 + 68 + 2056 == 10012 and all(v['T32'] == v['T'] for k, v in INFO.items() if v['case'] == 'E+' and k != S14)
heavypure = sorted(tool1(full, lam) for (full, lam, g), cc in case.items() if cc == 'heavy')
assert len(heavypure) == 13 and heavypure[0] == 22880 and heavypure[-1] == 28872 and 22880 - 1 == 22879 and 17440 + 1 == 17441 and 30928 - 17440 == 13488
# a modulus prime to 77: A(B) is empty (N24's Proposition B24); N_7 and N_11 are empty
p77 = dict(E24=ptt, M=max(p + (b - p - A24) for b, p, nm in best['M']), O24=12870 + 16, Eplus=top['E+'] - A24, V=maxPC2, C5=2016 + 420, C=maxPC + 330 + 26 + 8, a=330 + 26 + 8)
assert p77['E24'] == 15384 and p77['M'] == 10296 + 12 and p77['Eplus'] == 8960 and p77['C5'] == 2436 and p77['C'] == 2044 and p77['a'] == 364 and max(v for k, v in p77.items() if k != 'E24') == 12886 < 15384
assert 12870 + 924 + 252 + 20 + 6 == 14072 and 14572 - 14072 == 500
# the reading aid of part 0 (the planner's numbers, which are unproved; only the arithmetic is held here)
assert (24868 - 17440) % 4 == 0 and 33240 + (24868 - 17440) // 4 == 35097 and 13068 + 17440 == 30508 and 13068 + 24868 == 37936 and 39722 - 30508 == 9214
say('after the reports: case C5 at most 4492 (X_j at most 280 and 420); cases C and C5 without a live level below i: at most 3736 and 4072; (2^5) with a class of fourteen and Proposition T24: 10012; the least number of pure signings of a heavy list: %d; a modulus prime to 77: at most 15384, every other case at most %d' % (heavypure[0], max(v for k, v in p77.items() if k != 'E24')))
say('all assertions hold')
