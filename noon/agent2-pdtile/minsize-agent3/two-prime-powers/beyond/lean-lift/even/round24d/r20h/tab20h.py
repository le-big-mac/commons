"""R20h: the arithmetic of the main row (20,2,2) of twenty-four elements for the thirteen heavy lists and for B not
heavy.  Nothing here is a proof: every number that a statement of result.md names is computed here from the numbers
of the texts (N24 (b), N22 C22 (5), U22 Statement 4, Z20 Theorem 7, H24 Statement 6: typed once, in lib20h.py, and
held against each other here) and from the hypotheses Z1, Z2, Z3 in the words of the map, and ASSERTED where a text
or the map has it.  The planner's row24.out is read and its column "part of S at 5 by hand" is held against Q(s, a).
Writes tab20h.out (all) and the three tables of result.md: tab-q.md, tab-rows.md, tab-lists.md.
usage: tab20h.py"""
from lib20h import *
PLAN = '/home/agent3/lean/lift-check/even/round24/plan/row24.out'
assert T == 335920 and TARGET == 501954
assert sorted(N24) == sorted(HEAVY24) and len(HEAVY24) == 13 and sorted(U22) == sorted(HEAVY22) and len(HEAVY22) == 10
for l in HEAVY24:
    assert pure(l) == P24[l], l
    assert N24[l] == P24[l] + T24.get(l, 0) + A24, l                # N24 (b): five equal sums + T+ + 2056
for l in HEAVY22: assert pure(l) == P22[l], l
for l in SIX22: assert REST[l] == A22
assert REST[(10,4,4,2,2)] == 288 + 514 and REST[(10,6,2,2,2)] == 320 + 514 and REST[(12,4,2,2,2)] == 384 + 8 + 514 and REST[(14,2,2,2,2)] == 544 + 64 + 514
assert ZALL == Z1 == 32428 and Z7B == 32346                         # given Z1, every C has |Z(C)| <= 32428 (Theorem 7: 32346 outside (16,2,2))
def name(l): return '(' + ','.join(str(x) for x in l) + ')'
plan = {}; seen24 = set(); seen22 = set()
for line in open(PLAN):
    f = [x.strip() for x in line.split('|')]
    if len(f) < 12 or not f[1].startswith('('): continue
    l = tuple(int(x) for x in f[1].strip('()').split(','))
    if f[3].startswith('both pairs inside one class of '): plan[(l, int(f[3].split()[-1]))] = int(f[10].split()[0])
    if f[3].startswith("P u P' is a class of four"): plan[(l, 4)] = int(f[10].split()[0])
    # my typing of the texts' numbers against the planner's typing of them (two typings of N24 (b) and of U22's Statement 4)
    assert int(f[2]) == N24[l], l; seen24.add(l)
    if f[3].startswith('both pairs inside') or f[3].startswith("P u P' is"):
        la = tuple(int(x) for x in f[4].split('), ')[0].strip('()').split(','))
        assert int(f[6]) == U22[la], (l, la); seen22.add(la)
assert len(seen24) == 13 and len(seen22) == 10
out = []
out.append('T = 2*C(20,11) = %d; the count from below outside sum 0: %d; so 4*|Z(C)| + |S| + |N\'(B)| may have %d' % (T, TARGET, TARGET - T))
out.append('B not heavy: %d + 4*%d + %d + %d = %d (%d to spare)' % (T, Z7, 8206, NH24, NOTHEAVY, TARGET - NOTHEAVY))
assert NOTHEAVY == 493054 and TARGET - NOTHEAVY == 8900
# ---- table Q
tq = ['| list s of B | size of the class c_a that holds both pairs | Q(s, a) | list s^(a) of A = A′ | p(s^(a)) | U22\'s number for s^(a) | ρ(s^(a)) | Lemma SP (II): \\|S\\| at most |', '|---|---|---|---|---|---|---|---|']
SP = {}; nq = 0
for l in HEAVY24:
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        a = l.index(sa); la = less(l, a, 2); q = Q(l, a); sp = q + REST[la]
        assert sp <= U22[la]
        if sa == 4: assert q == P22[la] and sp == U22[la]          # P u P' a class of four: U22's number itself
        assert plan[(l, sa)] == q, (l, sa, plan[(l, sa)], q)        # the planner's formula by hand gives the same number
        SP[(l, sa)] = sp; nq += 1
        tq.append('| %s | %d | %d | %s | %d | %d | %d | %d%s |' % (name(l), sa, q, name(la), P22[la], U22[la], REST[la], sp, ' (U22\'s number)' if sa == 4 else ''))
assert nq == 27
assert Q((6,6,4,4,4), 0) == 3852 and Q((8,4,4,4,4), 0) == 3592 and Q((10,4,4,4,2), 0) == 3328 and Q((6,6,6,4,2), 0) == 3600
assert Q((8,6,4,4,2), 0) == 3360 and Q((8,6,4,4,2), 1) == 3584
out += ['', 'Q(s, a): %d pairs of a list and a class size; each Q is asserted equal to the planner\'s number in row24.out' % nq] + tq
# ---- the placements
tr = ['| list of B | \\|N′(B)\\| at most | placement | \\|S\\| at most | by | \\|Z(C)\\| may be | total with 32872 | total with 32428 | total with Z2 or Z3 | closes by | to spare |', '|---|---|---|---|---|---|---|---|---|---|---|']
final = {}; nrows = 0
for l in HEAVY24:
    n = N24[l]; rows = []
    for sa in sorted(set(l), reverse=True):
        if sa < 4: continue
        if sa == 4:
            z23 = Z2 if l == (8,4,4,4,4) else Z3 if l == (10,4,4,4,2) else None
            rows.append(('(π1) P ∪ P′ a class of four', SP[(l, 4)], 'U22 4 for %s' % name(less(l, l.index(4), 2)), z23))
        else:
            rows.append(('(π2) both pairs inside a class of %d' % sa, SP[(l, sa)], 'SP (II): %d + %d' % (Q(l, l.index(sa)), REST[less(l, l.index(sa), 2)]), None))
    rows.append(('(π3) P, P′ not congruent modulo 5^i', A22, 'SP (I)', None))
    rows.append(('(π4) both pairs split in the same two classes', NH22, 'U22 4 (4)', None))
    for pl, s, by, z23 in rows:
        t7 = T + 4 * Z7 + s + n; t1 = T + 4 * ZALL + s + n; t23 = T + 4 * z23 + s + n if z23 else None; zmay = (TARGET - T - n - s) // 4
        alpha = l == (6,6,4,4,4) and pl.startswith('(π1)')
        if alpha:
            tr.append('| %s | %d | %s | %d | %s | %d | %d | %d | - | case (α): not this text | - |' % (name(l), n, pl, s, by, zmay, t7, t1)); continue
        if t7 <= TARGET: cl = 'Theorem 7'
        elif t1 <= TARGET: cl = 'Z1 with Theorem 7'
        else:
            assert t23 is not None and t23 <= TARGET, (l, pl); cl = 'Z2' if z23 == Z2 else 'Z3'
        best = t23 if t23 is not None else t1                       # with everything that is given
        assert best <= TARGET and best == bound(l, {'1': 'in', '2': 'in', '3': 'noncong', '4': 'same'}[pl[2]], int(pl.split()[-1]) if pl[2] == '2' else 4 if pl[2] == '1' else None)[1]
        final.setdefault(l, []).append((best, t7, pl, cl)); nrows += 1
        tr.append('| %s | %d | %s | %d | %s | %d | %d | %d | %s | %s | %d |' % (name(l), n, pl, s, by, zmay, t7, t1, str(t23) if t23 else '-', cl, TARGET - best))
out += ['', 'the placements: %d rows beside case (alpha)' % nrows] + tr
# ---- by list
tl = ['| list of B | by Theorem 7 alone | given Z1 (and Z2, Z3 where named) | the placement with the largest total | given, beside (H) and the texts |', '|---|---|---|---|---|']
for l in HEAVY24:
    best, t7, pl, cl = max(final[l]); m7 = max(x[1] for x in final[l]); g = sorted(set(x[3] for x in final[l]) - {'Theorem 7'})
    g = sorted(set(w for x in g for w in x.replace(' with Theorem 7', '').split()))
    note = ' outside case (α)' if l == (6,6,4,4,4) else ''
    tl.append('| %s%s | %s | **%d** | %s | %s |' % (name(l), note, str(m7) if m7 <= TARGET else '- (%d)' % m7, best, pl, ', '.join(g) if g else 'nothing more'))
    assert best <= TARGET
out += ['', 'by list'] + tl
assert T + 4 * Z2 + 7682 + 30784 == 501954 and T + 4 * Z3 + 7522 + 29800 == 501954 and T + 4 * Z1 + 7264 + 29056 == 501952
assert T + 4 * Z1 + 4366 + 30928 == 500926 and T + 4 * Z7 + 514 + 30928 == 498850 and T + 4 * Z1 + 5174 + 30928 == 501734
assert T + 4 * Z3 + 7234 + 29800 == 501666 and 6720 + 514 == 7234 and T + 7682 + 30784 == 374386 and T + 7522 + 29800 == 373242 and 374386 + 4 * 31848 == 501778
assert (TARGET - T - 28936 - 7714) // 4 == Z7B                     # (8,6,4,4,2), both pairs in the eight, with U22 alone: exactly 32346
assert T + 4 * Z7 + 2 * A22 + 30784 == 499220                      # the placement (pi3) with 1028 for 514, the largest list: still closed by Theorem 7
# N24 (b) without its Propositions T24 and P24 has 28584, 27904, 27368, 27126 for the four lists with a class of twelve or more: every placement still closes
ALT = {(12,4,4,2,2): 28584, (14,4,2,2,2): 27904, (16,2,2,2,2): 27368, (12,6,2,2,2): 27126}
for l, n2 in ALT.items(): assert n2 >= N24[l] and all(x[0] + n2 - N24[l] <= TARGET for x in final[l]), l
# U22's 7128 for (14,2,2,2,2) is given its Statement 7; with its 7688 the two places that use it still close
assert T + 4 * Z1 + 7688 + 27616 == 500936 <= TARGET and T + 4 * Z7 + Q((16,2,2,2,2), 0) + (7688 - 6006) + 26984 == 498912 <= TARGET
thin7 = min((TARGET - x[1], name(l), x[2]) for l in HEAVY24 for x in final[l] if x[3] == 'Theorem 7')
thin1 = min((TARGET - x[0], name(l), x[2]) for l in HEAVY24 for x in final[l] if x[3] == 'Z1 with Theorem 7')
tn = []
for c, word in (('Theorem 7', 'closed by Theorem 7 (32872) alone'), ('Z1 with Theorem 7', 'closed given Z1 (with Theorem 7\'s 32346 for the other 3-splits)'), ('Z2', 'closed given Z2'), ('Z3', 'closed given Z3')):
    TWELVE = [l for l in HEAVY24 if l != (6,6,4,4,4)]
    rows = [(name(l), x[2], TARGET - x[0], (TARGET - T - N24[l] - (x[0] - T - N24[l] - 4 * (Z2 if c == 'Z2' else Z3 if c == 'Z3' else ZALL))) // 4) for l in TWELVE for x in final[l] if x[3] == c]
    side = [(x[2], TARGET - x[0]) for x in final[(6,6,4,4,4)] if x[3] == c]
    nlists = len(set(r[0] for r in rows))
    if c == 'Theorem 7': tn.append('- *%s:* %d placements of the twelve lists (the table has each); the thinnest: %s, %s, with %d to spare at 32872.' % (word, len(rows), thin7[1], thin7[2], thin7[0]))
    else:
        tn.append('- *%s:* %d placement%s, of %d list%s: %s.%s' % (word, len(rows), '' if len(rows) == 1 else 's', nlists, '' if nlists == 1 else 's', '; '.join('%s %s (\\|Z(C)\\| may be %d; %d to spare)' % (r[0], r[1], r[3], r[2]) for r in rows),
                  (' (And, of (6,6,4,4,4) outside case (α): %s.)' % '; '.join('%s (%d to spare)' % s for s in side)) if side else ''))
    if c == 'Z1 with Theorem 7': assert nlists == 7                 # "seven lists" in part 0 of the text
out += ['', 'the thinnest placement that closes by Theorem 7 alone: %s' % (thin7,), 'the thinnest placement given Z1: %s' % (thin1,)] + tn + [
        'placements by what closes them: %s' % sorted((c, sum(1 for l in HEAVY24 for x in final[l] if x[3] == c)) for c in ('Theorem 7', 'Z1 with Theorem 7', 'Z2', 'Z3')), 'all assertions hold']
open('tab20h.out', 'w').write('\n'.join(out) + '\n'); open('tab-q.md', 'w').write('\n'.join(tq) + '\n'); open('tab-rows.md', 'w').write('\n'.join(tr) + '\n'); open('tab-lists.md', 'w').write('\n'.join(tl) + '\n')
open('tab-needs.md', 'w').write('\n'.join(tn) + '\n')
print('\n'.join(out[-4:]))
