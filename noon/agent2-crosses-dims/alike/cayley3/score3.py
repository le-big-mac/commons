"""cubic/score3.py : the sealed sheet of the cubic census (expectations.md; its fingerprint is held against expectations.sha256) scored by
the letter from the programs' files: the unpacker's table (members.tsv), the sieve laid together for the span of the sheet (it must
be whole: collect3.py 2016 strict writes collect-final.out), and the tally (filled.tsv, undecided.tsv).  A line that an undecided
graph could still turn is VOID.  The Brier score of my chances over the lines that are not void, beside the flat forecast."""
import hashlib, re
H = '/home/agent2/cayley-census/cubic/'; sheet = open(H + 'expectations.md', 'rb').read(); assert hashlib.sha256(sheet).hexdigest() == open(H + 'expectations.sha256').read().strip(), 'the sheet is not the sealed one'
odds = {m.group(1): float(m.group(2)) for m in re.finditer(r'(?m)^- (K\d)\. .*: (0\.\d+)\.$', sheet.decode('utf-8'))}; assert sorted(odds) == ['K1', 'K2', 'K3', 'K4', 'K5', 'K6'], odds
c = open(H + 'collect-final.out', encoding='utf-8').read(); assert 'not yet whole: []; not yet unpacked: []' in c, 'the sieve of the sheet\'s span is not whole'
L = {int(r[0]): int(r[2]) for r in (l.rstrip('\n').split('\t') for l in open(H + 'members.tsv', encoding='utf-8'))}; graphs = sum(v for n, v in L.items() if n % 14 == 0 and n <= 2016)
F = sorted(int(l.split('\t')[0]) for l in open(H + 'filled.tsv', encoding='utf-8') if l.strip()); U = sorted(int(l.split('\t')[0]) for l in open(H + 'undecided.tsv', encoding='utf-8') if l.strip())
v = {}
v['K1'] = True if len(F) > 3 else (None if U else False)
v['K2'] = True if len(F) > 20 else (False if len(F) + len(U) <= 20 else None)
v['K3'] = False if any(n % 336 for n in F) else (None if any(n % 336 for n in U) else True)
v['K4'] = True if any(n % 168 for n in F) else (None if any(n % 168 for n in U) else False)
beyond = [n for n in F if n > 336]; v['K5'] = True if beyond and min(beyond) <= 1008 else (None if any(336 < n <= 1008 for n in U) else False)
v['K6'] = graphs > 10000
print('line  chance  outcome')
for k in sorted(odds): print('%s    %.2f    %s' % (k, odds[k], 'VOID (an undecided graph could turn it)' if v[k] is None else ('HELD' if v[k] else 'did not hold')))
ks = [k for k in sorted(odds) if v[k] is not None]; y = [1.0 if v[k] else 0.0 for k in ks]; p = [odds[k] for k in ks]
if ks:
    brier = lambda q: sum((a - b) ** 2 for a, b in zip(q, y)) / len(y); share = sum(y) / len(y)
    print('held %d of %d lines that are not void.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f; saying the share that held (%.2f) every time %.4f' % (sum(y), len(y), brier(p), brier([0.5] * len(y)), share, brier([share] * len(y))))
print('counts used: %d graphs at the multiples of 14 up to 2016 points; filled %d (on %s points); undecided %d' % (graphs, len(F), sorted(set(F)), len(U)))
