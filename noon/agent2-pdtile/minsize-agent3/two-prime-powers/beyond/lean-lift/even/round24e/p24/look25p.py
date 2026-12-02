"""P24: how the record of the main row (twenty-four elements on Z_467775 = 3^5 * 5^2 * 7 * 11) lies at its second level of 5.
Prints, for each class modulo 5, its elements with their residues modulo 3, 9, 25, 7, 11 and whether the element is one of
a pair (two equal elements).  A look, no count."""
from collections import Counter
REC = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
mu = Counter(REC); red = Counter(x % 93555 for x in REC)
print('multiplicities modulo 467775:', sorted(Counter(mu.values()).items()), '; modulo 93555:', sorted(Counter(red.values()).items()))
for c in range(5):
    els = sorted(x for x in REC if x % 5 == c)
    print('class %d modulo 5 (%d elements):' % (c, len(els)))
    for x in els: print('   %6d  mod 3: %d  mod 9: %d  mod 27: %2d  mod 25: %2d (second digit %d)  mod 7: %d  mod 11: %2d  mod 93555: %5d  %s' % (x, x % 3, x % 9, x % 27, x % 25, (x % 25) // 5, x % 7, x % 11, x % 93555, 'pair' if mu[x] == 2 else 'single'))
