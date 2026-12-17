"""cubic/beyond/score-12.py [TABLE] : scores beyond/expectations-12.md (lines T1 to T5) from the table of fast-order.py for three hub
cosets (default beyond/fast-order-3.tsv: kind, k, |P|, n, number of data, built "yes"/"no").  Written before the run."""
import sys
T = sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/cayley-census/cubic/beyond/fast-order-3.tsv'
rows = [l.rstrip('\n').split('\t') for l in open(T, encoding='utf-8') if l.strip() and not l.startswith('kind')]; R = [(r[0], int(r[1]), int(r[2]), int(r[3]), int(r[4]), r[5]) for r in rows]; assert R and all(r[1] == 12 and r[5] in ('yes', 'no') for r in R)
ns = sorted({r[3] for r in R}); CH = {'T1': 0.2, 'T2': 0.5, 'T3': 0.7, 'T4': 0.65, 'T5': 0.8}
out = {'T1': any(r[3] < 57624 and r[3] % 336 and r[5] == 'yes' for r in R), 'T2': all(n % 57624 == 0 for n in ns), 'T3': all(n % 168 == 0 for n in ns), 'T4': not any(n < 57624 for n in ns), 'T5': any(n % 336 for n in ns)}
print('line  chance  outcome'); sq = []
for key in sorted(CH): print('%s    %.2f    %s' % (key, CH[key], 'HELD' if out[key] else 'did not hold')); sq.append((CH[key] - (1.0 if out[key] else 0.0)) ** 2)
print('held %d of %d lines.  Brier score (lower is better): mine %.4f; saying 0.5 every time 0.2500' % (sum(1 for key in CH if out[key]), len(CH), sum(sq) / len(sq)))
print('counts used: %d kinds of result (%d data); the smallest orders: %s; orders below 57,624: %s; built and checked: %s' % (len(R), sum(r[4] for r in R), ns[:6], [n for n in ns if n < 57624], sorted({r[3] for r in R if r[5] == 'yes'})))
