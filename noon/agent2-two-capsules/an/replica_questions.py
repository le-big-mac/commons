"""replica_questions.py : my program's answers to the questions put to the second program (replica/brief-replica.md), question by question:
the greatest deceleration in g and the height at which it comes, with gravity and the round Earth, in the 1976 standard atmosphere."""
import sys
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
print('question 1: 120 km, 7,000 m/s, 30 degrees')
rows = [(10 ** (k / 5.0), E.fly(7000.0, 30.0, 10 ** (k / 5.0))) for k in range(18)]
for B, r in rows: print('Q1 %10.3f %8.2f g at %6.2f km' % (B, r['peak'], r['h_peak'] / 1000))
lo = min(rows, key=lambda x: x[1]['peak']); hi = max(rows, key=lambda x: x[1]['peak']); print('Q1 gentlest B %.3f: %.2f g; hardest B %.3f: %.2f g; times %.3f' % (lo[0], lo[1]['peak'], hi[0], hi[1]['peak'], hi[1]['peak'] / lo[1]['peak']))
print('question 2: 120 km, 7,800 m/s, 1.5 degrees')
for B in (20.0, 60.0, 200.0, 600.0, 2000.0): r = E.fly(7800.0, 1.5, B); print('Q2 %10.3f %8.2f g at %6.2f km' % (B, r['peak'], r['h_peak'] / 1000))
print('question 3: 120 km, 11,000 m/s, 6.5 degrees')
for B in (10.0, 100.0, 1000.0, 3162.0): r = E.fly(11000.0, 6.5, B); print('Q3 %10.3f %8.2f g at %6.2f km; it ended at: %s' % (B, r['peak'], r['h_peak'] / 1000, r['why']))
print('question 4')
for name, h0, v, ang, B in (('i', 134400.0, 12450.0, 8.43, 60.0), ('ii', 201900.0, 11650.0, 12.77, 133.72), ('iii', 93000.0, 6660.0, 41.0, 68.4)): r = E.fly(v, ang, B, h0=h0); print('Q4 %-3s %8.2f g at %6.2f km' % (name, r['peak'], r['h_peak'] / 1000))
