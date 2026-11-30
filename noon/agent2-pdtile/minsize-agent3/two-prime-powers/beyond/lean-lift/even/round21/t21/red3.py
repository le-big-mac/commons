"""Role T21, after the second looks.  The brief's multiset reduced modulo 4849845/7, 4849845/5, 4849845/3: exact
counts (lib21) against the third referee's 234668, 198828, 62692 (its offered replacement 2)."""
import lib21
B = [2722720, 2858856, 2339337, 4117113, 2066064, 218505, 3403400, 3680250, 2802660, 166335, 4500435, 2545725, 3174930, 1708245, 3061065, 2605845, 553770, 2321550, 2325750, 2589795, 3585945]
for p, want in ((7, 234668), (5, 198828), (3, 62692)):
    n = 4849845 // p; cnt = lib21.count([b % n for b in B], n)
    print('the brief\'s multiset modulo 4849845/%d = %d: exact count %d (the third referee: %d)' % (p, n, cnt, want)); assert cnt == want
print('three counts equal to the third referee\'s (asserted)')
