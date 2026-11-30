"""Role O21, after the report.  (1) My rows with T19's Lemma C18 (2412) in place of T18's Lemma N18 (544) for N' of
eighteen elements: as returned, and with Propositions E1 and E4.  (2) The multiset that T21's third referee met
outside the setting M, counted exactly (lib19)."""
from math import comb
import tab21, tab21d, lib19, setm19
rows = tab21d.ROWS
base = {s: sum(tab21.row(s)) for s in rows}; based = {s: sum(tab21d.row_d(s)) for s in rows}
tab21.NUP[18] = 2412; tab21.NU[18] = comb(18, 9) + 2412
alt = {s: sum(tab21.row(s)) for s in rows}; altd = {s: sum(tab21d.row_d(s)) for s in rows}
changed = [(s, base[s], alt[s]) for s in rows if alt[s] != base[s]]
top = max((v, s) for s, v in alt.items()); topd = max((v, s) for s, v in altd.items())
print('with 2412 for 544: the rows that change (3-split, as returned, with 2412):', changed)
print('with 2412 for 544: the largest row as returned: %d at %s; with Propositions E1 and E4: %d at %s (with 544: %d at %s)' % (top[0], top[1], topd[0], topd[1], max(based.values()), max(based, key=based.get)))
assert top == (245886, (15, 3, 3)) and len(changed) == 5 and topd[0] < 245760
open('x2412.sentence', 'w').write('With T19\'s Lemma C18 (2412) in place of T18\'s Lemma N18 the largest row with E1 and E4 is %d, at %s (`x2412.out`), which is below 245760: so with Proposition E4 the 245760 for all multisets outside the setting M no longer needs T18\'s Lemma N18 (Theorem O as returned does: 245886).' % (topd[0], str(topd[1]).replace(' ', '')))
T = [1742424, 4680359, 3528208, 3125806, 4423102, 1528210, 3889624, 3508804, 2121649, 3262369, 731089, 3433099, 3166084, 662554, 1161514, 1929604, 650119, 2477509, 2229934, 263674, 726379]
L = 4849845; tot, byd = lib19.count(T, L, detail=True)
print('the multiset of T21\'s third referee on Z_%d: %d bad signings; by least divisor: %s' % (L, tot, byd))
print('  classes:', '; '.join('%d: %s' % (p, str(lib19.sizes(T, p)).replace(' ', '')) for p in (3, 5, 7, 11, 13, 17, 19)), '; in the setting M:', all(setm19.single_structure(T, L, p) is not None for p in (3, 5, 7)))
X = [166335, 553770, 1708245, 2066064, 2294580, 2321550, 2325750, 2339337, 2545725, 2589795, 2605845, 2722720, 2802660, 2858856, 3061065, 3174930, 3403400, 3585945, 3682680, 4117113, 4500435]
print('  equal as a list to the multiset of Proposition X:', sorted(T) == sorted(X))
# the sums that the added statements state in words
assert 48620 + 10398 + 1212 == 60230 and 184756 + 11610 + 128 == 196494 and 12870 + 1212 == 14082 and 10398 + 1212 == 11610 and 184756 + 14082 + 26 == 198864
assert 14082 + 134544 + 18616 == 167242 and tab21d.P5_ROWS == 161574 and tab21d.P7_ROWS == 197324 and 62838 + 127472 + 18616 == 208926 and 125840 + 3 * 544 == 127472
assert 207294 + 16 * 544 == 215998 and 207294 + 16 * 2412 == 245886 and (245760 - 207294) // 16 == 2404 and 198864 - 198848 == 16 and 62702 - 62692 == 10 and 215998 - 136 == 215862 and 210330 - 136 == 210194
print('the sums of the added statements hold')
