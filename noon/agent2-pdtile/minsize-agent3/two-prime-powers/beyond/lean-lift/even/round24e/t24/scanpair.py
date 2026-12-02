"""T24: the row (18,4,2): complete scans in which one WHOLE pair (all equal copies of one element: two, or the four of the
class of four) of the best multiset of pairs, lifted to Z_MOD, is moved in one digit of one prime (the first digit of 3
held).  usage: scanpair.py MOD [new]     new: only the digits that Z_8505 does not have (the second digit of 5 on Z_42525,
of 7 on Z_59535; every digit of 11 on Z_93555).  ASSERTED for every multiset counted: r1842.check without the counts on
the classes (the columns 13068, 107808, 101616, 30928 and the row, |E| = 350064, Lemma T, (R0))."""
import sys, time
import fast24, r1842
n = int(sys.argv[1]); new = len(sys.argv) > 2 and sys.argv[2] == 'new'
B0 = r1842.lift(r1842.BEST, n); base = r1842.check(B0, n, full=False)['bad']; t0 = time.time(); nb = 0; best = (0, None); hist = {}
for v in sorted(set(B0)):
    idx = [i for i, x in enumerate(B0) if x == v]
    for y in r1842.digits_moves(v, n):
        if new and (y - v) % 8505: continue
        B = list(B0)
        for i in idx: B[i] = y
        if fast24.split3(B, n)[1] != (18, 4, 2): continue
        p = r1842.check(B, n, full=False); nb += 1; hist[p['bad'] - base] = hist.get(p['bad'] - base, 0) + 1
        if p['bad'] > best[0]: best = (p['bad'], sorted(B))
top = sorted(hist.items(), reverse=True)[:6]
print('scan of whole pairs%s on Z_%d around the best multiset of pairs (%d): %d multisets in %.0f seconds, every one checked; the largest count %d (%+d) at %s; the largest differences with their numbers of multisets: %s' % (' in the new digits' if new else '', n, base, nb, time.time() - t0, best[0], best[0] - base, best[1], top))
