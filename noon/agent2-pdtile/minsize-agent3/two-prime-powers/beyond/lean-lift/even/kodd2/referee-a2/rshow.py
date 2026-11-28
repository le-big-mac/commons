# The terms of Theorem B for a few decorations met in the runs (rlib.analyse_S11).
from rlib import *
cases = [
    (735, [15, 15, 30, 30, 45, 45, 60, 60, 105, 147, 210, 245, 294, 315, 420, 441, 490, 510, 510, 525, 588, 630, 705, 705]),
    (525, [75, 105, 150, 175, 210, 225, 294, 294, 300, 315, 336, 336, 350, 375, 420, 450, 462, 462, 483, 483]),
    (525, [0, 63, 75, 90, 150, 175, 225, 294, 300, 300, 350, 375, 441, 450, 462]),
    (735, [150, 231, 240, 270, 285, 294, 330, 350, 357, 420, 595, 693, 720]),
    (75, [3, 6, 12, 15, 18, 21, 24, 27, 30, 33, 36, 42, 45, 48, 49, 51, 57, 60, 63, 66, 72, 74]),
]
for L, D in cases:
    r = analyse_S11(D, L)
    print('Z_%d' % L, len(D), 'elements', D)
    print('   K_other =', r['K'], float(r['K']), ' SQ(P) =', r['SQ'], ' bound of Theorem B =', r['boundB'], float(r['boundB']),
          ' accounting (P0) with the true terms =', r['acc'])
    print('   R =', sorted(r['R']), ' single structure:', r['single'], ' first live level:', r['i1'], ' hypothesis of Lemma 3:', r['hyp3'])
    print('   part_p / f_p:', {p: str(r['part'][p] / f_(p)) for p in r['P']}, ' composite terms, sum:', r['comp'],
          ' patterns (prime, rank) -> divisor:', r['patterns'])
