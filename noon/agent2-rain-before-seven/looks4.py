"""looks4.py -- LOOKS AFTER THE SCORE, on what the blind recount found in the British reports (blind-report.md, B1, B2, B4, B6); from records2.npz (cache2.py).
Where the recount gives a figure of its own, mine is set beside it and the two are compared by this program."""
import sys
import numpy as np
sys.path.insert(0, '/home/agent2/rain')
import rain as R
Z = np.load('/home/agent2/rain-data/cache/records.npz'); Z2 = np.load('/home/agent2/rain-data/cache/records2.npz'); h, m, y = Z['h_uk'], Z['m_uk'], Z['y_uk']
def pool(A, kind, h0, wait, B=None):
    """B: another array for the later hour (the dry side read another way)"""
    n = d = 0
    for i, w in enumerate(A):
        if B is None: a, b = R.after(w, h, kind, h0, wait)
        else:
            lag = wait + 1 if kind == 'sums' else wait; t = np.arange(len(w) - lag); ok = (h[t] == h0) & (w[t] == 1) & (B[i][t + lag] >= 0); a, b = int(ok.sum()), int((B[i][t + lag][ok] == 0).sum())
        n += a; d += b
    return n, d
sh = lambda nd: nd[1] / nd[0]
same = diff = 0
def beside(what, mine, theirs):
    global same, diff; ok = tuple(mine) == tuple(theirs); same += ok; diff += not ok
    print('   %-92s mine %d of %d = %.3f; the recount %d of %d  %s' % (what, mine[1], mine[0], sh(mine), theirs[1], theirs[0], 'the same' if ok else 'DIFFERENT'))
now, hour = Z2['now'], Z2['hour']
print('1. WHAT A "DRY" LOOK CAN HIDE: looks that are dry at the moment but say that it rained within the hour before')
k = int((now[0] >= 0).sum()); p = int(((now[0] == 0) & (hour[0] == 1)).sum()); print('   Heathrow: %d of %d known looks (%.3f); the recount: 32512 of 479025 (the first number %s; the recount knows one hour more, the last of 2024, which my arrays leave out)' % (p, k, p / k, 'the same' if p == 32512 else 'DIFFERENT'))
beside('Heathrow, raining at seven; at eleven not raining AND no rain reported in the hour before', pool(now[:1], 'looks', 7, 4, hour[:1]), (2500, 1117))
print()
print('2. BRITAIN BY THE HOUR, like Germany\'s sums: wet = raining at the report or reported in the hour before it; the rhyme = wet in the hour to seven, dry in the hour from eleven')
syn = Z2['syn']; hs = np.where(syn == 1, hour, -1).astype(np.int8); ha = np.where(syn == 0, hour, -1).astype(np.int8)
print('   all reports taken, synoptic and airfield (the first form of this reading, before the recount\'s second look):')
for nm, A in (('six stations', hour), ('Heathrow', hour[:1])):
    T = [pool(A, 'sums', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]; kk = int((A >= 0).sum()); ww = int((A == 1).sum())
    print('      %-13s wet in %.3f of the hours; the rhyme %d of %d = %.3f; mean of the 24 start hours %.3f (seven less the mean %+.3f)' % (nm, ww / kk, T[6][1], T[6][0], s[6], np.mean(s), s[6] - np.mean(s)))
ks = int(((syn == 1) & (now >= 0)).sum()); ka = int(((syn == 0) & (now >= 0)).sum()); ps = int(((syn == 1) & (now == 0) & (hour == 1)).sum()); pa = int(((syn == 0) & (now == 0) & (hour == 1)).sum())
print('   reports that are dry at the moment and say "in the past hour": synoptic %d of %d (%.3f); airfield %d of %d (%.3f); the recount: 11.2 and 0.3 in 100' % (ps, ks, ps / ks, pa, ka, pa / ka))
beside('pairs of synoptic reports only, six stations', pool(hs, 'sums', 7, 4), (22797, 10528)); beside('pairs of airfield reports only', pool(ha, 'sums', 7, 4), (2384, 1567))
print('   SYNOPTIC REPORTS ONLY (the reading as it now stands on the page):')
for nm, A in (('six stations', hs), ('Heathrow', hs[:1])):
    T = [pool(A, 'sums', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]; kk = int((A >= 0).sum()); ww = int((A == 1).sum())
    print('      %-13s wet in %.3f of the hours; the rhyme %d of %d = %.3f; mean of the 24 start hours %.3f (seven less the mean %+.3f); lowest %.3f at %d, highest %.3f at %d' % (nm, ww / kk, T[6][1], T[6][0], s[6], np.mean(s), s[6] - np.mean(s), min(s), 1 + int(np.argmin(s)), max(s), 1 + int(np.argmax(s))))
for i, nm in enumerate(Z['uknames']): x = pool(hs[i:i + 1], 'sums', 7, 4); print('      %-22s %d of %d = %.3f' % (nm, x[1], x[0], sh(x)))
print()
print('3. THE REPORTS OF 1993 TO 1999 (kind SY-MT) taken too: the look as sealed otherwise')
beside('six stations, raining at seven and not at eleven', pool(Z2['now_symt'], 'looks', 7, 4), (17956, 10706)); beside('Heathrow', pool(Z2['now_symt'][:1], 'looks', 7, 4), (2862, 1741))
print()
print('4. WITHOUT THE UPPER BOUND on a year\'s wet share (it cut seven wet years of Lerwick)')
beside('Lerwick', pool(Z2['now_noupper'][5:6], 'looks', 7, 4), (4158, 2347)); beside('six stations', pool(Z2['now_noupper'], 'looks', 7, 4), (16914, 10021))
print()
print('5. BY PERIOD (the look as sealed): observers to 1992, then mostly instruments')
for nm, lo, hi in (('1949 to 1992', 1949, 1992), ('2000 to 2024', 2000, 2024)):
    A = now.copy(); A[:, (y < lo) | (y > hi)] = -1; T = [pool(A, 'looks', h0, 4) for h0 in range(1, 25)]; s = [sh(x) for x in T]
    print('   %s: the rhyme %d of %d = %.3f; seven less the mean of the 24 hours %+.3f   (the recount: %s)' % (nm, T[6][1], T[6][0], s[6], s[6] - np.mean(s), '0.590, +0.018' if lo == 1949 else '0.606, +0.008'))
print()
print('COMPARED WITH THE RECOUNT: %d pairs of counts the same, %d different' % (same, diff))
