# make-sentences.py : the sentences that the checker is asked to sign or not, AFTER its own blind step; every figure in them is
# worked out here from the tables of levels (none typed).  Writes sentences-for-the-checker.md.
import math, re, sys
sys.path.insert(0, '/home/agent2/chomp4/sheet2'); import score2
U = '/home/agent2/chomp4/'; L = score2.read(U + 'levels-6000.tsv'); S = score2.read(U + 'stats-6000.tsv'); L3 = score2.read(U + 'levels3-50000.tsv'); mean = score2.mean
m = lambda a: L[a]['med_d'] / a; row = lambda a: 2 if L[a]['row2_t'] >= 0 else (3 if L[a]['row3_t'] >= 0 else 4); lev = range(200, 6001)
dis = sum(1 for a in lev if (m(a) <= 0.21) != (row(a) == 2)); hiL = max(m(a) for a in lev if row(a) == 2); loH = min(m(a) for a in lev if row(a) != 2)
multi = sum(1 for a in range(4, 6001) if sum(1 for k in ('row2_t', 'row3_t', 'row4_t') if L[a][k] >= 0) != 1)
sh = [100 * sum(1 for a in range(4, 6001) if row(a) == r) / 5997 for r in (2, 3, 4)]
t2 = sorted(L[a]['row2_t'] for a in range(4, 6001) if L[a]['row2_t'] >= 0); assert t2 == list(range(t2[0], t2[-1] + 1)) and t2[0] == 1
capbad = sum(1 for a in range(4, 6001) if row(a) == 2 and L[a]['max_d'] != L[a]['row2_t']); n2 = sum(1 for a in range(4, 6001) if row(a) == 2)
oth = [L[a]['max_d'] / a for a in lev if row(a) != 2]
worst = {'n': 0.0, 'd': 0.0, 'c': 0.0, 'b': 0.0}; share = []
for lo in (1001, 2001, 3001, 4001, 5001):
    high = [a for a in range(lo, lo + 1000) if row(a) != 2]; low = [a for a in range(lo, lo + 1000) if row(a) == 2]
    nh = mean([S[a]['below'] / a / a for a in high]); nl = mean([L[a]['lost'] / a / a for a in low]); worst['n'] = max(worst['n'], abs(nh / nl - 1))
    worst['d'] = max(worst['d'], abs(mean([S[a]['med_d_below'] / a for a in high]) - mean([m(a) for a in low]))); worst['c'] = max(worst['c'], abs(mean([S[a]['med_c_below'] / a for a in high]) - mean([L[a]['med_c'] / a for a in low]))); worst['b'] = max(worst['b'], abs(mean([S[a]['med_b_below'] / a for a in high]) - mean([L[a]['med_b'] / a for a in low])))
    share.append(mean([S[a]['above'] / L[a]['lost'] for a in high]))
hm = [mean([m(a) for a in range(lo, lo + 1000) if row(a) != 2]) for lo in (1001, 2001, 3001, 4001, 5001)]
m34 = (mean([m(a) for a in lev if row(a) == 3]), mean([m(a) for a in lev if row(a) == 4]))
loc3 = [1 / score2.slope([(a, L[a]['row3_t']) for a in range(lo, lo + 500) if L[a]['row3_t'] >= 0]) for lo in range(500, 6000, 500)]
top3 = range(35001, 50001); two = [a for a in top3 if L3[a]['row2_t'] >= 0]; three = [a for a in top3 if L3[a]['row2_t'] < 0]; lev3 = range(2000, 50001)
ov = (max(L3[a]['med_c'] / a for a in lev3 if L3[a]['row2_t'] >= 0), min(L3[a]['med_c'] / a for a in lev3 if L3[a]['row2_t'] < 0))
own3 = sum(1 for a in lev3 if L3[a]['row2_t'] < 0 and L3[a]['max_c'] == L3[a]['row3_t']); n3 = sum(1 for a in lev3 if L3[a]['row2_t'] < 0)
out = '''# Sentences for the checker (open this file only after `before.txt` is written)

For each: would you sign it as it stands, from your own tables and your own reasoning? If not, say what you would sign instead.
"Level a" means the lost positions whose first row has a squares. Figures beyond the reach of your own tables you cannot
check; say so, and say whether your tables, as far as they go, speak for or against.

1. At every level a from 200 to 6,000 of four-row Chomp, the middle value (lower median) of d/a over the lost positions
   (a,b,c,d) is at most 0.21 exactly when the bar of four rows and a columns has its winning first bite in row 2. There is
   no exception among the %d levels (%d disagree). The highest middle of a level with the bite in row 2 is %.4f, the lowest
   of any other level is %.4f.
2. If (a,t,t,t) is a lost position, then no other lost position (a,b,c,d) has d >= t. Reason: from any (a,b,c,d) with
   d >= t other than (a,t,t,t) itself, a bite in row 2 at column t+1 leaves (a,t,t,t). So at such a level the largest d is t
   (in the count: at %d of %d such levels up to 6,000).
3. For every t >= 1 there is exactly one a such that (a,t,t,t) is lost. (At most one: from (a',t,t,t) with a' > a a bite in
   row 1 at column a+1 leaves (a,t,t,t). At least one: if none were lost, every (a,t,t,t) would have a move to a lost
   position with a smaller second row, and there are too few of those.) In the count to 6,000 columns every t from 1 to %d
   occurs exactly once.
4. Every bar of four rows and 4 to 6,000 columns has exactly one winning first bite (%d bars with another number). It lies
   in row 2 on %.1f of 100 bars, in row 3 on %.1f, in row 4 on %.1f.
5. "The cut": take q = 0.4379 a rounded down. In each thousand of levels from 1,001 to 6,000, the levels WITHOUT a bite in
   row 2 have, among their lost positions with d <= q, the same middles of d/a, c/a and b/a as the levels WITH a bite in row
   2 have among all their lost positions (the means over the levels differ by at most %.5f, %.5f and %.5f), and as many of
   them: the number over a squared differs by at most %.1f parts in 10,000. Above the cut the levels without a bite in row 2
   have %.1f to %.1f of 100 of their lost positions, the others almost none.
6. So the two families of the paper are one family: a level whose bar has its first bite in row 2 is like any other level
   with everything above the bite's t cut away. At the other levels the largest d lies between %.3f a and %.3f a.
7. The levels whose bar has its bite in row 3 and those with the bite in row 4 do not differ in the middle of d/a (means
   %.5f and %.5f over levels 200 to 6,000).
8. The paper conjectures that the middle of d/a at HIGH levels tends to 1/4. In the five thousands from 1,001 to 6,000 the
   mean is %s. The count to 6,000 neither supports nor contradicts 1/4.
9. The bites of row 3 do not keep to one straight line: t/a, taken from the slope within each stretch of 500 columns from
   500 to 6,000, runs from %.4f to %.4f.
10. Three-row Chomp has two kinds of level too. At levels 2,000 to 50,000 the middle of c/a is at most %.4f at every level
    whose bar has its bite in row 2 and at least %.4f at every other level. Over the levels 35,001 to 50,000 the means are
    %.5f (sqrt(2)/4 = %.5f) and %.5f (one half), and the lost positions of a level number %.5f a (1 - 1/sqrt(2) = %.5f)
    and %.5f a (sqrt(2) - 1 = %.5f). At every level with the bite in row 3 the largest c is that bite's own t (%d of %d).
11. In three rows the reason can be seen: with x = b/a and y = c/a, the lost positions of a level lie on straight pieces, from
    (2 - sqrt(2), 2 - sqrt(2)) down to (1/sqrt(2), 1/2) and on down to (1, 0), and, only at levels with the bite in row 3,
    on a third piece from (2 - sqrt(2), 2 - sqrt(2)) up to (1, 1/sqrt(2)). At a row-3 level every b from (2 - sqrt(2)) a up
    has one lost position; at a row-2 level the third piece is missing, and 1/sqrt(2) of the b have one. The middles one
    half and sqrt(2)/4 follow from that.
12. The headline: "The two families that the paper found in four-row Chomp are the rows of the first bite: the LOW widths
    are the widths whose bar has its winning first bite in row 2. Such a bite caps the fourth row of every lost position
    of that width, and under the cap all widths look alike."
''' % (len(lev), dis, hiL, loH, n2 - capbad, n2, t2[-1], multi, sh[0], sh[1], sh[2], worst['d'], worst['c'], worst['b'], 10000 * worst['n'], 100 * min(share), 100 * max(share), min(oth), max(oth), m34[0], m34[1], ', '.join('%.4f' % x for x in hm), min(loc3), max(loc3), ov[0], ov[1],
       mean([L3[a]['med_c'] / a for a in two]), math.sqrt(2) / 4, mean([L3[a]['med_c'] / a for a in three]), mean([L3[a]['lost'] / a for a in two]), 1 - 1 / math.sqrt(2), mean([L3[a]['lost'] / a for a in three]), math.sqrt(2) - 1, own3, n3)
open(U + 'reader/sentences-for-the-checker.md', 'w', encoding='utf-8').write(out); print(out)
