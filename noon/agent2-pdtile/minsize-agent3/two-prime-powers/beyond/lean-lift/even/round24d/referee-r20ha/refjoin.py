"""Referee r20ha, second look: the numbers of Statements 11 and 12 of R20h and of the marked addition under the tables of
Statement 5, from the statements (not from the author's tabjoin.py), compared with the tables of the frozen text
r20h/result.as-at-second-look.md.  Every comparison is an assertion that prints a line; a failed one prints DIFFERS.
usage: refjoin.py"""
import re
from refnum import Cw, p as p22, Q, less, U22, HEAVY24, SIX22

TXT = '/home/agent3/lean/lift-check/even/round24d/r20h/result.as-at-second-look.md'
T = 335920
# N24's Lemma N24 (b): its thirteen numbers as they stand there (typed by me from round-n24/n24/result.final.md, in its order)
N24SEQ = [30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 27256, 27144, 27096, 26984, 26696]
# by list, typed by me from the long table of Statement 5 (the text's column "|N'(B)| at most"); checked below
N24 = {(6, 6, 4, 4, 4): 30928, (8, 4, 4, 4, 4): 30784, (10, 4, 4, 4, 2): 29800, (6, 6, 6, 4, 2): 29056, (8, 6, 4, 4, 2): 28936,
       (12, 4, 4, 2, 2): 28552, (10, 6, 4, 2, 2): 28216, (14, 4, 2, 2, 2): 27616, (8, 6, 6, 2, 2): 27256, (8, 8, 4, 2, 2): 27144,
       (12, 6, 2, 2, 2): 27096, (16, 2, 2, 2, 2): 26984, (10, 8, 2, 2, 2): 26696}
T2 = {(12, 4, 2, 2, 2): 8, (14, 2, 2, 2, 2): 64}          # U22's Fact T''
ZALL = 32346                                               # Z20b's Statement 3 (32328) and Z20's Theorem 7, second sentence
nfail = 0
def chk(cond, what):
    global nfail
    if not cond: nfail += 1
    print('%s: %s' % ('equal' if cond else 'DIFFERS', what))

def p24(s):
    tot = 0
    for w in range(-16, 17):
        if w == 0: continue
        t = 1
        for x in s: t *= Cw(x, w)
        tot += t
    return tot

def placements(s):
    out = []
    if 4 in s: out.append(('pi1', 4))
    for sa in sorted(set(s), reverse=True):
        if sa >= 6: out.append(('pi2', sa))
    out.append(('pi3', None)); out.append(('pi4', None))
    return out

def sbound(s, pl, sa, xprime):
    if pl == 'pi3': return 514
    if pl == 'pi4': return 5174
    la = less(s, s.index(sa))
    if pl == 'pi1':
        return p22(la) + T2.get(la, 0) + 514 if xprime else U22[la]
    return Q(s, s.index(sa)) + U22[la] - p22(la)

def zbound(s, pl, last_clause):
    if pl == 'pi1' and s == (8, 4, 4, 4, 4): return 31778                      # Z20b's Statement 9
    if pl == 'pi1' and s == (10, 4, 4, 4, 2): return 31778 if last_clause else 31792   # Z20b's Statement 10, its last clause
    return ZALL

NAME = {'pi1': '(π1)', 'pi2': '(π2)', 'pi3': '(π3)', 'pi4': '(π4)'}
def best(s, xprime, last_clause, z=None):
    r = []
    for pl, sa in placements(s):
        zz = zbound(s, pl, last_clause) if z is None else (z if zbound(s, pl, last_clause) == ZALL else zbound(s, pl, last_clause))
        r.append((T + 4 * zz + sbound(s, pl, sa, xprime) + N24[s], pl, sa))
    return max(r), r

if __name__ == '__main__':
    chk(sorted(N24.values(), reverse=True) == N24SEQ, "the thirteen numbers of the text's column are N24's thirteen numbers")
    for s in N24:
        if max(s) <= 8: chk(N24[s] == p24(s) + 2056, 'N24 %s = five equal sums %d + 2056 = %d' % (s, p24(s), N24[s]))
    lines = open(TXT).read().split('\n')
    i11 = [i for i, l in enumerate(lines) if l.startswith('**Statement 11 ')][0]
    i12 = [i for i, l in enumerate(lines) if l.startswith('**Statement 12 ')][0]
    rows = {}
    for l in lines[i11:i12]:
        if l.startswith('| ('):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            s = tuple(int(x) for x in re.findall(r'\d+', c[0]))
            rows[s] = (int(c[1]), c[2], int(c[3]), c[4], int(c[5]))
    chk(len(rows) == 12 and (6, 6, 4, 4, 4) not in rows, 'the table of Statement 11 has twelve rows, none for (6,6,4,4,4)')
    big1 = 0; big2 = 0
    for s in HEAVY24:
        if s == (6, 6, 4, 4, 4): continue
        (t1, pl1, sa1), all1 = best(s, False, False)
        (t2, pl2, sa2), all2 = best(s, True, True)
        big1 = max(big1, t1); big2 = max(big2, t2)
        r = rows[s]
        chk(r[0] == t1 and r[1].startswith(NAME[pl1]), '%s first column: mine %d in %s; the text %d in "%s"' % (s, t1, NAME[pl1], r[0], r[1][:5]))
        chk(r[2] == t2 and r[3].startswith(NAME[pl2]), '%s last column: mine %d in %s; the text %d in "%s"' % (s, t2, NAME[pl2], r[2], r[3][:5]))
        chk(r[4] == 501954 - t2, '%s below 501954: mine %d; the text %d' % (s, 501954 - t2, r[4]))
        print('   placements (first column): ' + ', '.join('%s%s %d' % (NAME[pl], '' if sa is None else ' class of %d' % sa, t) for t, pl, sa in all1))
    chk(big1 == 501624 and big2 == 501624, 'the largest of the twelve is 501624 in both columns (mine %d, %d)' % (big1, big2))
    chk(T + 4 * 32346 + 7264 + 29056 == 501624 and 501954 - 501624 == 330, '501624 = 335920 + 4*32346 + 7264 + 29056, 330 below 501954')
    chk(374386 == T + 7682 + 30784 and 374386 + 4 * 31778 == 501498, '374386 + 4*31778 = 501498')
    chk(373242 == T + 7522 + 29800 and 373242 + 4 * 31792 == 500410, '373242 + 4*31792 = 500410')
    chk(373242 + 4 * 31778 == 500354 and 500354 - (7522 - 7234) == 500066, '500354 with 31778; 500066 with Statement 10 (c) too')
    chk(T + 4 * 32626 + 7264 + 29056 == 502744, 'with 32626, (6,6,6,4,2) in (π1) reads 502744')
    chk(T + 4 * 32872 + 8206 + 17440 == 493054 and 493054 < 501624 < 501954, '493054 = 335920 + 4*32872 + 8206 + 17440 < 501624 < 501954')
    chk(T + 4 * 31848 + 7714 + 30928 == 501954 and T + 127392 + 7714 + 30928 == 501954 and 4 * 31848 == 127392 and 501954 + 2704156 == 3206110,
        '501954 = 335920 + 4*31848 + 7714 + 30928 = 335920 + 127392 + 7714 + 30928; with C(24,12) = 2704156: 3206110')
    # what fails in Statement 11 without the second sentence of Z20's Theorem 7: 32626 for every C in the place of 32346
    print('with 32626 in the place of 32346 (the row (8,6,6) without T14\'s Remark N14\'), placements above 501954:')
    for s in HEAVY24:
        if s == (6, 6, 4, 4, 4): continue
        for xp in (False, True):
            _, allp = best(s, xp, xp, z=32626)
            bad = ['%s%s %d' % (NAME[pl], '' if sa is None else ' class of %d' % sa, t) for t, pl, sa in allp if t > 501954]
            if bad: print('   %s, |S| %s: %s' % (s, 'with Statement 10 (c)' if xp else 'as returned', ', '.join(bad)))
    # the marked addition under the tables of Statement 5 (the map's numbers: 32872, 32428, Z2 31892, Z3 32178)
    ia = [i for i, l in enumerate(lines) if l.startswith('**ADDED AFTER THE REPORTS: the rows that change')][0]
    add = {}
    for l in lines[ia:ia + 8]:
        if l.startswith('| ('):
            c = [x.strip() for x in l.strip().strip('|').split('|')]
            s = tuple(int(x) for x in re.findall(r'\d+', c[0])); add[s] = c
    chk(len(add) == 4, 'the marked addition has four rows')
    for s, c in add.items():
        la = less(s, s.index(4)); sx = p22(la) + T2.get(la, 0) + 514
        nums = [int(x) for x in re.findall(r'\d+', c[1])]
        chk(nums[0] == U22[la] and nums[1] == sx and nums[2:] == [p22(la), T2.get(la, 0), 514], '%s |S|: as returned %d, with X\' %d = %d + %d + 514' % (s, U22[la], sx, p22(la), T2.get(la, 0)))
        may = (501954 - T - sx - N24[s]) // 4
        chk(int(c[2]) == may, '%s |Z(C)| may be %d (the text %s)' % (s, may, c[2]))
        chk(int(c[3]) == T + 4 * 32872 + sx + N24[s] and int(c[4]) == T + 4 * 32428 + sx + N24[s], '%s totals with 32872 and 32428: %d, %d' % (s, T + 4 * 32872 + sx + N24[s], T + 4 * 32428 + sx + N24[s]))
        if s == (10, 4, 4, 4, 2):
            chk(int(c[5]) == T + 4 * 32178 + sx + N24[s] and c[6] == 'Z3' and int(c[7]) == 501954 - int(c[5]), '%s with Z3: %d, to spare %d' % (s, T + 4 * 32178 + sx + N24[s], 501954 - (T + 4 * 32178 + sx + N24[s])))
        else:
            t72 = T + 4 * 32872 + sx + N24[s]; t28 = T + 4 * 32428 + sx + N24[s]
            want = 'Theorem 7' if t72 <= 501954 else 'Z1 with Theorem 7'
            spare = 501954 - (t28)
            chk(c[6] == want and int(c[7]) == spare, '%s closes by %s, to spare %d (the text: %s, %s)' % (s, want, spare, c[6], c[7]))
    # which lists need Z1 in Statement 5's frame (a placement, other than the two of Z2 and Z3, above 501954 with 32872)
    def needz1(xprime):
        out = []
        for s in HEAVY24:
            if s == (6, 6, 4, 4, 4): continue
            for pl, sa in placements(s):
                if pl == 'pi1' and s in ((8, 4, 4, 4, 4), (10, 4, 4, 4, 2)): continue
                if T + 4 * 32872 + sbound(s, pl, sa, xprime) + N24[s] > 501954:
                    out.append(s); break
        return sorted(out)
    a = needz1(False); b = needz1(True)
    print('lists that need Z1 as returned (%d): %s' % (len(a), a)); print('lists that need Z1 with Statement 10 (c) (%d): %s' % (len(b), b))
    chk(len(a) == 7 and len(b) == 6 and set(a) - set(b) == {(14, 4, 2, 2, 2)}, 'seven lists as returned, six with Statement 10 (c); the one that leaves is (14,4,2,2,2)')
    textlist = {(10, 4, 4, 4, 2), (10, 6, 4, 2, 2), (12, 4, 4, 2, 2), (6, 6, 6, 4, 2), (8, 4, 4, 4, 4), (8, 6, 4, 4, 2)}
    chk(set(b) == textlist, 'the six lists are those that the text names')
    # every placement closes given Z1 (32428), Z2, Z3 in both versions
    for xp in (False, True):
        worst = 0
        for s in HEAVY24:
            if s == (6, 6, 4, 4, 4): continue
            for pl, sa in placements(s):
                z = 31892 if (pl == 'pi1' and s == (8, 4, 4, 4, 4)) else 32178 if (pl == 'pi1' and s == (10, 4, 4, 4, 2)) else 32428
                worst = max(worst, T + 4 * z + sbound(s, pl, sa, xp) + N24[s])
        chk(worst == 501954, 'Statement 5\'s frame, |S| %s: the largest total of the twelve lists is %d' % ('with Statement 10 (c)' if xp else 'as returned', worst))
    print('comparisons that DIFFER: %d' % nfail)
