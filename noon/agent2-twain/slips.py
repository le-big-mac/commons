"""slips.py -- Twain's passage on the shortening Mississippi (Atlantic Monthly, August 1875; Life on the Mississippi, chapter 17) says that
at "a trifle over one mile and a third per year" the river, 973 miles long, "will be only a mile and three-quarters long" in 742 years.
973 less 742 times 1 3/8 is less than nothing.  Which present lengths L and yearly rates r, among those a reader of his own figures
could arrive at, do give 742 years and a mile and three-quarters?  His figures: 1215 miles 176 years before; cut-offs of 25 (1699),
35 (1722), 28 (Raccourci), 77 (four at a forgotten time), 10 (American Bend), 67 (five since his day): 242 in all; and his
stated lengths 1180, 1040, 973."""
from fractions import Fraction as F
from itertools import combinations
cuts = {'1699 Black Hawk Point': 25, '1722 Port Hudson': 35, 'Raccourci': 28, 'four at a forgotten time': 77, 'American Bend': 10, 'five since his day': 67}
names = list(cuts)
lengths = {}
for k in range(len(names) + 1):
    for sub in combinations(names, k):
        L = 1215 - sum(cuts[n] for n in sub); lengths.setdefault(L, []).append('1215 less ' + (' and '.join(sub) if sub else 'nothing'))
for base in (1180, 1040):
    for k in range(len(names) + 1):
        for sub in combinations(names, k):
            L = base - sum(cuts[n] for n in sub); lengths.setdefault(L, []).append('%d less %s' % (base, ' and '.join(sub) if sub else 'nothing'))
rates = {F(242, 176): '242 miles in 176 years (1 3/8)', F(4, 3): 'a mile and a third', F(13, 10): '1.3', F(5, 4): 'a mile and a quarter', F(3, 2): 'a mile and a half'}
for miles in (242, 217, 207, 232, 175, 165, 155, 140, 88, 67, 77):
    for yrs in (176, 175, 177, 153, 154, 185, 184, 183):
        rates.setdefault(F(miles, yrs), '%d miles in %d years' % (miles, yrs))
print('%d lengths, %d rates tried' % (len(lengths), len(rates)))
print('EXACT, within this family (a stated length less some of his cut-offs, each once; the rates listed): a length L and a rate r with L - 742 r = 1 3/4:')
n = 0
for L in sorted(lengths):
    for r, rn in rates.items():
        if L - 742 * r == F(7, 4): n += 1; print('   L = %d (%s); r = %s' % (L, lengths[L][0], rn))
print('   %d found' % n)
print('NEAR: L - 742 r between 1.25 and 2.25 (a mile and three-quarters to the nearest half), and 742 the whole number of years that leaves least above nought... :')
for L in sorted(lengths):
    for r, rn in rates.items():
        left = float(L - 742 * r)
        if 1.25 <= left <= 2.25: print('   L = %d (%s%s); r = %s (%.4f); left %.2f' % (L, lengths[L][0], '; and %d other ways' % (len(lengths[L]) - 1) if len(lengths[L]) > 1 else '', rn, float(r), left))
print('WHAT HIS OWN FIGURES GIVE: 973 at 1 3/8 a year is gone in %.1f years; a mile and three-quarters is left after %.1f; at a mile and a third, %.1f and %.1f' % (
    973 / 1.375, (973 - 1.75) / 1.375, 973 * 0.75, (973 - 1.75) * 0.75))
print('AND THE LENGTH that 742 years and a mile and three-quarters ask for: at 1 3/8 a year %s miles; at a mile and a third %s' % (742 * F(11, 8) + F(7, 4), 742 * F(4, 3) + F(7, 4)))
print('The stated lengths against the stated cut-offs: after 1722 he says 1180; 1215 - 25 - 35 = %d.  After American Bend he says 1040; 1215 - 25 - 35 - 28 - 77 - 10 = %d.  Now 973; less 67 = %d.' % (1215 - 60, 1215 - 175, 1215 - 242))

# added a little later: what the fraction says.  At 1 3/8 a year, a river of a whole number of miles has, after a whole number N of
# years, a remainder whose fraction is fixed by N; at a mile and a third it is a number of thirds.
from fractions import Fraction as F2
print('THE FRACTION: after 742 years at 1 3/8 a year a river of whole miles has a remainder ending in %s of a mile; at a mile and a third, in %s' % (
    (F2(0) - 742 * F2(11, 8)) % 1, (F2(0) - 742 * F2(4, 3)) % 1))
print('   so "a mile and three-quarters" is what exact reckoning at 1 3/8 gives for 742 years, from a river of 1022 miles; from one of 973 it gives %s miles left after 706 years and %s after 707' % (
    973 - 706 * F2(11, 8), 973 - 707 * F2(11, 8)))
print('OUTSIDE that family 1022 can be made from his numbers in several ways (1180 - 158; 1050 - 28; 14 miles an hour for the Lee\'s 73 hours), and that proves nothing:')
nums = [1215, 1180, 1040, 973, 1106, 1080, 1030, 35, 25, 28, 70, 158, 88, 77, 67, 10, 176, 242, 742, 14, 73]
two = set()
for a in nums:
    for b in nums:
        if a != b: two.add(a + b); two.add(a - b)
tgt = range(974, 1100); print('   sums and differences of two of his %d numbers reach %d of the %d whole numbers from 974 to 1099' % (len(nums), sum(1 for v in tgt if v in two), len(tgt)))
