"""Third map for twenty-four elements: the table and the rows other than the main one, with the numbers that exist now
(N24: 30928 and the thirteen heavy numbers; H24: 17440 for B not heavy; 501954 to reach).  Arithmetic on numbers of
the texts and on the counts of rows24.out; nothing is a proof.
usage: table3.py"""
import sys
from math import comb
sys.path.insert(0, '/home/agent3/lean/lift-check/even/twenty-four')
import table24 as t, rowlib as r, tree3
TARGET = r.TARGET; X = 30928; NH = 17440
R = t.Rules(24, X, t.os24)
# (a) the 61 rows
closed, need_t24, own = [], [], []
T24L = {(21, 3): ('L213', 431996), (19, 5): ('L195', 377412)}
for sp in t.splits(24):
    E, S, III = R.row(sp); lem = t.III_lemma(sp, t.PAIR) if (len(sp) == 3 and all(x % 2 == 0 for x in sp)) else None
    III2 = min(III, lem[0]) if lem else III; tot = E + S + III2 + X
    if tot <= TARGET: closed.append((sp, TARGET - tot))
    elif sp in T24L: need_t24.append((sp, tot - TARGET, '%s: III <= %d, row %d (%d to spare)' % (T24L[sp][0], T24L[sp][1], T24L[sp][1] + X, TARGET - T24L[sp][1] - X)))
    elif sp == (9, 9, 6): need_t24.append((sp, tot - TARGET, 'L996: II <= %d needed (rule (R6): %d; III = %d)' % (TARGET - X - III, S, III)))
    elif sp[2] == 2 and sp != (20, 2, 2): need_t24.append((sp, tot - TARGET, 'pair lemma: at most %d pairs at the Rules\' S\' = %d' % ((TARGET - E - X - S) // 2, S)))
    else: own.append((sp, tot - TARGET))
print('(a) 61 first splits at X = 30928 against %d: %d closed by the Rules and existing lemmas; %d need a new lemma of the table text; %d need a text of their own' % (TARGET, len(closed), len(need_t24), len(own)))
print('   closed, with least room: ' + '; '.join('%s %d' % (str(sp).replace(' ', ''), d) for sp, d in sorted(closed, key=lambda c: c[1])[:6]))
for sp, d, why in need_t24: print('   table text: %s open by %d; %s' % (str(sp).replace(' ', ''), d, why))
print('   own text: ' + '; '.join('%s +%d' % (str(sp).replace(' ', ''), d) for sp, d in own))
# (b) the rows of three even classes other than the main one
found = {}
for line in open('rows24.out'):
    if line.startswith('| ('):
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        sp = tuple(int(x) for x in c[0].strip('()').split(','))
        found[sp] = dict(total=int(c[2]), E=int(c[3]), Sp=int(c[4]), IIIF=int(c[6]), Np=int(c[8]), c5=c[9].replace(' ', ''), c7=c[10].replace(' ', ''))
print()
print('(b) | row | E | S\' (Rules) | III (Rules or lemma) | left for S\'+III: worst heavy list (30928) | above | B not heavy (17440): left | above or closed | tree\'s III | best multiset: total; S\' + III + N\'; lists at 5, 7 | below 3206110 |')
rows = [sp for sp in t.splits(24) if len(sp) == 3 and all(x % 2 == 0 for x in sp) and sp != (20, 2, 2)]
for sp in rows:
    E, S, III = R.row(sp); lem = t.III_lemma(sp, t.PAIR); III2 = min(III, lem[0]) if lem else III
    lh = TARGET - E - X; ln = TARGET - E - NH; f = found[sp]
    tv = tree3.V(tuple(sorted(sp, reverse=True)))[0]
    print('   | %s | %d | %d | %d%s | %d | %+d | %d | %s | %d | %d; %d + %d + %d; %s, %s | %d |' % (str(sp).replace(' ', ''), E, S, III2, (' (%s)' % lem[1]) if lem else '', lh, S + III2 - lh, ln,
          ('closed, %d to spare' % (ln - S - III2)) if S + III2 <= ln else ('open by %d' % (S + III2 - ln)), tv, f['total'], f['Sp'], f['IIIF'], f['Np'], f['c5'], f['c7'], 3206110 - f['total']))
# (c) what each row text must reach
print()
print('(c) by row: if S\' stays at the Rules\' number, III outside N\' may have at most (worst list); if III is at the tree\'s number, S\' may have (worst list); S\' + N\' may have together')
for sp in rows:
    E, S, III = R.row(sp); tv = tree3.V(tuple(sorted(sp, reverse=True)))[0]; lh = TARGET - E - X; f = found[sp]
    print('   %s: III may have %d (tree %d: %+d); S\' may have %d (Rules %d); S\' + N\' may have %d with III at the tree (the best multiset has %d)' % (str(sp).replace(' ', ''), lh - S, tv, lh - S - tv, lh - tv, S, TARGET - E - tv, f['Sp'] + f['Np']))
# (d) by list: the room that each heavy list gives to S' + III of a row
print()
print('(d) left for S\' + III by the list of B (501954 - E - N24\'s number):')
lists = sorted(r.N24, key=lambda l: -r.N24[l])
for sp in rows:
    E, S, III = R.row(sp); lem = t.III_lemma(sp, t.PAIR); III2 = min(III, lem[0]) if lem else III
    print('   %s (S\' + III by the Rules and lemmas: %d): ' % (str(sp).replace(' ', ''), S + III2) + ', '.join('%d' % (TARGET - E - r.N24[l]) for l in lists) + '; lists closed by single bounds: %d of 13' % sum(1 for l in lists if S + III2 <= TARGET - E - r.N24[l]))
# (e) the row (16,4,4): the part of S' at the multiples of 5 by the placement of the two classes of four (by hand formula), by list
print()
def w4(tau): return {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}.get(tau, 0)
def w2(tau): return {0: 2, 2: 1, -2: 1}.get(tau, 0)
def s5_1644(L):
    """the largest number over the placements of Y, Z with equal class-sum vectors: both inside one class (s >= 8), or both two-and-two in the same two classes"""
    best = (0, '')
    for a, sa in enumerate(L):
        if sa >= 8:
            tot = 0
            for u in range(-max(L), max(L) + 1):
                if u == 0: continue
                p = 1
                for k, sk in enumerate(L):
                    if k == a: continue
                    p *= comb(sk, (sk + u) // 2) if (sk + u) % 2 == 0 and abs(u) <= sk else 0
                if not p: continue
                for tau in (-4, -2, 2, 4):
                    x = sa - 8 + u + tau
                    if x % 2 == 0 and 0 <= x // 2 <= sa - 8: tot += w4(tau) ** 2 * comb(sa - 8, x // 2) * p
            best = max(best, (tot, 'both classes of four inside the class of %d' % sa))
        for b_ in range(a + 1, len(L)):
            sb = L[b_]
            if sa >= 4 and sb >= 4:
                tot = 0
                for u in range(-max(L), max(L) + 1):
                    if u == 0: continue
                    p = 1
                    for k, sk in enumerate(L):
                        if k in (a, b_): continue
                        p *= comb(sk, (sk + u) // 2) if (sk + u) % 2 == 0 and abs(u) <= sk else 0
                    if not p: continue
                    for ya in (-2, 0, 2):
                        for yb in (-2, 0, 2):
                            if ya == 0 and yb == 0: continue
                            xa = sa - 4 + u + ya; xb = sb - 4 + u + yb
                            if xa % 2 or xb % 2 or not (0 <= xa // 2 <= sa - 4) or not (0 <= xb // 2 <= sb - 4): continue
                            tot += w2(ya) ** 2 * w2(yb) ** 2 * comb(sa - 4, xa // 2) * comb(sb - 4, xb // 2) * p
                best = max(best, (tot, 'each class of four two and two in the classes of %d and %d' % (sa, sb)))
    return best
E = t.Eq(16, 4, 4)
print('(e) the row (16,4,4), E = %d: the part of S\' outside N\' at the multiples of 5^i, by hand, the largest over the placements; the sum with III <= 36*2226 = %d, at most 768 = 6*128 for the rest of S\', and N24\'s number:' % (E, 36 * 2226))
for l in lists:
    s5, where = s5_1644(l)
    tot = E + 36 * 2226 + s5 + 768 + r.N24[l]
    print('   %s: %d (%s); sum %d (%+d); with 36*2208: %d (%+d)' % (str(l).replace(' ', ''), s5, where, tot, tot - TARGET, tot - 36 * 18, tot - 36 * 18 - TARGET))
print('   not heavy: %d + 13068 + %d + %d = %d (%+d)' % (E, 36 * 2226, NH, E + 13068 + 36 * 2226 + NH, E + 13068 + 36 * 2226 + NH - TARGET))
# (f) the pair lemmas by list
print()
print('(f) the rows with a class of two: pairs allowed, III = 2 * pairs, at the Rules\' S\': worst list, and B not heavy; rule (R2)')
for sp in ((16, 6, 2), (14, 8, 2), (12, 10, 2)):
    E, S, III = R.row(sp); a, c, _ = sp
    rule = (t.Z(a) + t.O[a]) * (t.Z(c) + t.O[c]) - t.Z(a) * t.Z(c); f = found[sp]
    print('   %s: at most %d pairs (%.3f of the rule\'s %d); for B not heavy %d; the best multiset has III/2 = %d' % (str(sp).replace(' ', ''), (TARGET - E - X - S) // 2, (TARGET - E - X - S) / 2 / rule, rule, (TARGET - E - NH - S) // 2, f['IIIF'] // 2))
E, S, III = R.row((18, 4, 2))
print('   (18,4,2): %d + %d + %d + %d = %d (%+d); with 12*8468 for III outside N\': %d (%+d)' % (E, S, III, X, E + S + III + X, E + S + III + X - TARGET, E + S + 12 * 8468 + X, E + S + 12 * 8468 + X - TARGET))
