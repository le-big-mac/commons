# after2.py : the checker's findings about the tables, run again by a program of my own (12 December 2026; not sealed).  Each part
# names the place in the checker's report (reader/recount/report.md) that it runs again.  From levels-6000.tsv, stats-6000.tsv,
# levels3-50000.tsv and minb-6000.tsv (the smallest second row of each level, made by sieve2b.c).
import math, sys
sys.path.insert(0, '/home/agent2/chomp4/sheet2'); import score2
U = '/home/agent2/chomp4/'; L = score2.read(U + 'levels-6000.tsv'); S = score2.read(U + 'stats-6000.tsv'); L3 = score2.read(U + 'levels3-50000.tsv'); MB = score2.read(U + 'minb-6000.tsv'); mean = score2.mean
m = lambda a: L[a]['med_d'] / a; row = lambda a: 2 if L[a]['row2_t'] >= 0 else (3 if L[a]['row3_t'] >= 0 else 4)
sd = lambda v: math.sqrt(sum((x - mean(v)) ** 2 for x in v) / (len(v) - 1))
print('A (report, sentence 1). The paper\'s rule below 200 columns, where the paper does not use it:')
bad = [a for a in range(4, 200) if (m(a) <= 0.21) != (row(a) == 2)]
print('  levels 4 to 199 at which "middle d over a at most 0.21" and "bite in row 2" do not go together: %d; the last of them: %d; so from %d columns on they always go together' % (len(bad), bad[-1], bad[-1] + 1))
hi = max((m(a), a) for a in range(200, 6001) if row(a) == 2); lo = min((m(a), a) for a in range(200, 6001) if row(a) != 2)
print('  from 200 on: the highest middle of a row-2 level %.4f at %d columns; the lowest of another level %.4f at %d columns' % (hi[0], hi[1], lo[0], lo[1]))
print('B (sentence 7). Row-3 levels against row-4 levels, the mean middle d over a, thousand by thousand:')
for lo_, hi_ in ((200, 1000), (1001, 2000), (2001, 3000), (3001, 4000), (4001, 5000), (5001, 6000)):
    m3 = [m(a) for a in range(lo_, hi_ + 1) if row(a) == 3]; m4 = [m(a) for a in range(lo_, hi_ + 1) if row(a) == 4]
    print('  a %4d-%4d: row 3 %.5f (%d levels), row 4 %.5f (%d levels); row 4 less row 3 %+.5f' % (lo_, hi_, mean(m3), len(m3), mean(m4), len(m4), mean(m4) - mean(m3)))
m3 = [m(a) for a in range(200, 6001) if row(a) == 3]; m4 = [m(a) for a in range(200, 6001) if row(a) == 4]; se = math.sqrt(sd(m3) ** 2 / len(m3) + sd(m4) ** 2 / len(m4))
print('  200 to 6000: row 4 less row 3 %+.5f; the standard error of that difference, were the levels independent draws: %.5f' % (mean(m4) - mean(m3), se))
print('C (sentence 5 and "the one thing"). Level by level under the cut: each row-2 level of 1001 to 6000 against the other level next to it:')
dd = []; dc = []; db = []; dn = []
for a in range(1001, 6001):
    if row(a) != 2: continue
    nb = [x for x in (a - 1, a + 1) if x in S and x <= 6000 and row(x) != 2]
    if not nb: continue
    x = nb[0]; dd.append(L[a]['med_d'] / a - S[x]['med_d_below'] / x); dc.append(L[a]['med_c'] / a - S[x]['med_c_below'] / x); db.append(L[a]['med_b'] / a - S[x]['med_b_below'] / x); dn.append((L[a]['lost'] / a / a) / (S[x]['below'] / x / x) - 1)
print('  %d pairs; the row-2 level\'s middle less the other level\'s middle under the cut: d/a mean %+.5f, sd %.5f; c/a mean %+.5f, sd %.5f; b/a mean %+.5f, sd %.5f; the numbers over a squared: mean %+.5f of one, sd %.5f' % (len(dd), mean(dd), sd(dd), mean(dc), sd(dc), mean(db), sd(db), mean(dn), sd(dn)))
oo = []
for a in range(1001, 6000):
    if row(a) != 2 and row(a + 1) != 2: oo.append(S[a]['med_d_below'] / a - S[a + 1]['med_d_below'] / (a + 1))
print('  for comparison, two other levels side by side (%d pairs): d/a under the cut differs with sd %.5f' % (len(oo), sd(oo)))
print('  the cut q less the row-2 level\'s own t, mean by thousand: ' + ', '.join('%d-%d %+.2f' % (lo_, lo_ + 999, mean([(4379 * a) // 10000 - L[a]['row2_t'] for a in range(lo_, lo_ + 1000) if row(a) == 2])) for lo_ in (1001, 2001, 3001, 4001, 5001)))
print('D (the blind step, 7). The lost positions of a four-row level with an empty fourth row are the three-row level:')
print('  levels 1 to 6000 at which the four-row table\'s number with d = 0 is not the three-row table\'s number of lost positions: %d' % sum(1 for a in range(1, 6001) if L[a]['with_d0'] != L3[a]['lost']))
k2 = [a for a in range(200, 6001) if row(a) == 2]; ko = [a for a in range(200, 6001) if row(a) != 2]
print('  the three-row bar of the same width has its bite in row 2 at %.1f of 100 four-row row-2 levels and at %.1f of 100 of the others (200 to 6000)' % (100 * sum(1 for a in k2 if L3[a]['row2_t'] >= 0) / len(k2), 100 * sum(1 for a in ko if L3[a]['row2_t'] >= 0) / len(ko)))
print('E (what else, the bite of row 2). From one row-2 bar to the next wider one, the t of the bite:')
t2 = [(a, L[a]['row2_t']) for a in range(4, 6001) if row(a) == 2]; falls = sum(1 for (a1, t1), (a2, tt2) in zip(t2, t2[1:]) if tt2 < t1)
print('  falls %d times among %d steps (4 to 6000 columns); the largest fall %d' % (falls, len(t2) - 1, max(t1 - tt2 for (a1, t1), (a2, tt2) in zip(t2, t2[1:]))))
print('F (what else, "0.438 belongs to all levels"). The smallest second row b among a level\'s lost positions, over a (200 to 6000):')
for r in (2, 3, 4):
    lv = [a for a in range(200, 6001) if row(a) == r]; v = [MB[a]['min_b'] / a for a in lv]
    print('  row-%d levels (%d): from %.4f to %.4f, mean %.4f' % (r, len(lv), min(v), max(v), mean(v)) + ('; it is the bite\'s t at %d of them and smaller at %d' % (sum(1 for a in lv if MB[a]['min_b'] == L[a]['row2_t']), sum(1 for a in lv if MB[a]['min_b'] < L[a]['row2_t'])) if r == 2 else ''))
print('G (sentence 9). All three rows of bites wander: t over a by the slope within stretches of 500 columns, 500 to 6000: lowest and highest')
for r in (2, 3, 4):
    key = 'row%d_t' % r; v = [1 / score2.slope([(a, L[a][key]) for a in range(lo_, (lo_ + 499 if lo_ + 500 < 6000 else 6000) + 1) if L[a][key] >= 0]) for lo_ in range(500, 6000, 500)]
    print('  row %d: %.4f to %.4f' % (r, min(v), max(v)))
t3 = [(a, L3[a]['row2_t']) for a in range(1000, 50001) if L3[a]['row2_t'] >= 0]; u3 = [(a, L3[a]['row3_t']) for a in range(1000, 50001) if L3[a]['row3_t'] >= 0]
al = 2 - math.sqrt(2); be = 1 / math.sqrt(2)
print('  three rows, 1000 to 50000 columns: the row-2 bite\'s t less (2 - sqrt 2) a lies between %.2f and %.2f; the row-3 bite\'s t less a / sqrt 2 between %.2f and %.2f' % (min(t - al * a for a, t in t3), max(t - al * a for a, t in t3), min(t - be * a for a, t in u3), max(t - be * a for a, t in u3)))
print('H (what else, "counts still creep"). Lost positions over a squared, by thousand, row-2 levels and the others:')
print('  ' + '; '.join('%d-%d %.4f and %.4f' % (lo_, hi_, mean([L[a]['lost'] / a / a for a in range(lo_, hi_ + 1) if row(a) == 2]), mean([L[a]['lost'] / a / a for a in range(lo_, hi_ + 1) if row(a) != 2])) for lo_, hi_ in ((200, 1000), (1001, 2000), (2001, 3000), (3001, 4000), (4001, 5000), (5001, 6000))))
# ---- added after the checker's second look (reader/second-look-report.md); each part names the place in that report
print('I (second look, N12). Settings (b,c,d) of the lower rows, from the plain list of every lost position to 26 columns:')
PL = [tuple(map(int, l.split())) for l in open(U + 'brute-26.txt')]; lostset = set(PL); tails = {}
for a, b, c, d in PL: tails.setdefault((b, c, d), []).append(a)
print('  settings that occur at two or more widths: %d of %d (the bite in row 1 forbids it)' % (sum(1 for v in tails.values() if len(v) > 1), len(tails)))
BMAX = 10; tot = blocked = one = open_ = 0
for b in range(0, BMAX + 1):
    for c in range(0, b + 1):
        for d in range(0, c + 1):
            tot += 1; blk = any((k, k, min(c, k), min(d, k)) in lostset for k in range(1, b))
            if blk: blocked += 1; assert (b, c, d) not in tails
            elif (b, c, d) in tails: one += 1
            else: open_ += 1
print('  settings with a second row of at most %d: %d; with a bite in row 1 that already leaves a lost position (so no width at all): %d; lost at exactly one width: %d; neither, within 26 columns: %d' % (BMAX, tot, blocked, one, open_))
print('  the example (a,3,1,0): the bite in row 1 at column 3 leaves (2,2,1,0), which is %s; widths to 26 at which (a,3,1,0) is lost: %d' % ('lost' if (2, 2, 1, 0) in lostset else 'NOT lost', len(tails.get((3, 1, 0), []))))
print('J (second look, N15). The paper\'s figures that the first sheet did not try, from my table:')
PAPER = {'HIGH': (0.25065, 0.51879, 0.78040), 'LOW': (0.18349, 0.46533, 0.75280)}          # the paper's table 3, column "n <= 3000": d/a, c/a, b/a
for lo_, hi_ in ((2500, 3000), (2750, 3000)):
    for fam, test in (('HIGH', lambda a: row(a) != 2), ('LOW', lambda a: row(a) == 2)):
        lv = [a for a in range(lo_, hi_ + 1) if test(a)]; mine = [mean([L[a][k] / a for a in lv]) for k in ('med_d', 'med_c', 'med_b')]
        print('  widths %d to %d, %s: middles of d/a, c/a, b/a %.5f, %.5f, %.5f; the paper\'s limits %.5f, %.5f, %.5f; furthest apart %.5f' % (lo_, hi_, fam, mine[0], mine[1], mine[2], PAPER[fam][0], PAPER[fam][1], PAPER[fam][2], max(abs(x - y) for x, y in zip(mine, PAPER[fam]))))
h = sum(1 for a in range(200, 3001) if m(a) > 0.21); print('  HIGH widths among 200 to 3000 by the paper\'s rule: %d of %d, %.2f of 100 (the paper: 56.1)' % (h, 2801, 100 * h / 2801))
print('K (second look, N14). Single widths, 1001 to 6000, without a row-2 bite: the share of lost positions above the cut:')
sh = [S[a]['above'] / L[a]['lost'] for a in range(1001, 6001) if row(a) != 2]; print('  from %.1f to %.1f of 100 (the thousands\' means: 24.4 to 24.7)' % (100 * min(sh), 100 * max(sh)))
sh = [S[a]['above'] / L[a]['lost'] for a in range(200, 1001) if row(a) != 2]; print('  (last look, L6) the same at the widths 200 to 1000: from %.1f to %.1f of 100' % (100 * min(sh), 100 * max(sh)))
print('L (second look, section 5). THREE ROWS, the 2009 chapter\'s cut by the third row, on the levels 49901 to 50000:')
D3 = {}
for line in open(U + 'dump3-49901-50000.txt'):
    a, b, c = map(int, line.split()); D3.setdefault(a, []).append((b, c))
T3 = set(L3[a]['row3_t'] for a in L3 if L3[a]['row3_t'] >= 0); bad = n = 0; gaps = {}; above = [0, 0]; seq = {}
for a in sorted(D3):
    have = set(c for b, c in D3[a]); top = int(0.49 * a)
    for c in range(50, top + 1):
        n += 1; bad += (c in have) != (c not in T3)
    for b, c in D3[a]:
        if c <= top: gaps.setdefault(c, set()).add(a - b); seq.setdefault(c, {})[a] = a - b
        if c > (2 - math.sqrt(2)) * a + 3: above[0] += 1; above[1] += L3[a]['row2_t'] >= 0
print('  for every third row c from 50 to 0.49 a (%d cases at %d widths): c occurs among the width\'s lost positions exactly when c is not the t of any bar\'s row-3 bite; exceptions: %d' % (n, len(D3), bad))
print('  third rows from 50 to 30000 that are not the t of a row-3 bite: %.5f of them (sqrt(2) - 1 = %.5f)' % (sum(1 for c in range(50, 30001) if c not in T3) / 29951, math.sqrt(2) - 1))
print('  for such a c under 0.49 a, the first row less the second (a - b) is one number at all the widths: third rows with more than one value: %d of %d' % (sum(1 for v in gaps.values() if len(v) > 1), len(gaps)))
print('  lost positions with c more than three squares above (2 - sqrt 2) a: %d, of which at widths with the bite in row 2: %d' % (above[0], above[1]))
mb = {}
for a in D3:
    mb[a] = min(b for b, c in D3[a]) / a
print('  (plain reader, second look) the shortest second row among a width\'s lost positions: from %.5f to %.5f of the width at these %d widths (2 - sqrt 2 = %.5f)' % (min(mb.values()), max(mb.values()), len(mb), 2 - math.sqrt(2)))
# last look, L7: the third rows whose a - b is not one number: how many values, how far apart, and after how many widths they come round
def round_of(v):
    ws = sorted(v)
    for p_ in range(1, 13):
        if all(v[w] == v[w + p_] for w in ws if w + p_ in v): return p_
    return 0
more = [c for c in gaps if len(gaps[c]) > 1]; nv = {}; rd = {}
for c in more: nv[len(gaps[c])] = nv.get(len(gaps[c]), 0) + 1; r_ = round_of(seq[c]); rd[r_] = rd.get(r_, 0) + 1
print('  (last look, L7) of those %d: by the number of values of a - b: %s; furthest apart %d squares; the values come round again after: %s (0 = within twelve widths not at all)' % (len(more), ', '.join('%d values %d' % (k, nv[k]) for k in sorted(nv)), max(max(gaps[c]) - min(gaps[c]) for c in more), ', '.join('%d widths %d' % (k, rd[k]) for k in sorted(rd))))
print('  (last look, L7) third rows held at fewer than all 100 widths among those %d: %d' % (len(more), sum(1 for c in more if len(seq[c]) < 100)))
