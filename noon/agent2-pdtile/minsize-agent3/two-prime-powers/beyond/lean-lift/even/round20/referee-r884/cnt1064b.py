# second count of the lifted multiset of the row (10,6,4) by T20's library (copied unchanged as t20lib.py)
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r884')
import t20lib
B = [656, 656, 777, 777, 1061, 1061, 7321, 7321, 7503, 7503, 7779, 7779, 8100, 8100, 9076, 9076, 9327, 9327, 9616, 9616]
t0 = time.time()
tot, det = t20lib.count(B, 14175, detail=True)
print('second count (T20\'s library): Z_14175', B, tot, 'bad signings, that is', tot - 184756, 'outside sum 0; by least divisor', det, '; classes modulo 3, 5, 25, 7:', t20lib.classes(B, 3), t20lib.classes(B, 5), t20lib.classes(B, 25), t20lib.classes(B, 7), round(time.time() - t0), 'seconds')
