"""score.py : the sealed sheet (expectations.md; its fingerprint is held against expectations.sha256) scored by the letter, from the programs'
own print-outs: the unpacker's table (members.tsv), the sieve laid together (collect-final.out) and the tally of the decisions
(tally.out).  The Brier score of my chances beside the flat forecast (0.5 every time) and beside saying the share that held."""
import hashlib, re
H = '/home/agent2/cayley-census/'; sheet = open(H + 'expectations.md', 'rb').read(); assert hashlib.sha256(sheet).hexdigest() == open(H + 'expectations.sha256').read().strip(), 'the sheet is not the sealed one'
odds = {m.group(1): float(m.group(2)) for m in re.finditer(r'(?ms)^- (C\d)\. .*?: (0\.\d+)\.$', sheet.decode('utf-8'))}; assert sorted(odds) == ['C1', 'C2', 'C3', 'C4', 'C5', 'C6'], odds
c = open(H + 'collect-final.out', encoding='utf-8').read(); t = open(H + 'tally.out', encoding='utf-8').read()
graphs = int(re.search(r'sieved whole: 87 \((\d+) graphs\); not yet whole: \[\]; not yet unpacked: \[\]', c).group(1))
T = {int(h): tuple(map(int, x)) for h, *x in re.findall(r'(\d) layers in all: (\d+) pass the plain test; NONE by the solver (\d+); NONE by a search of my own (\d+); by both (\d+); decided (\d+)', t)}
fin = re.search(r'graphs in the list: (\d+); decided \(no packing\): (\d+); NOT DECIDED: (\d+)', t); assert fin and set(T) == {3, 4, 5}
undecided = int(fin.group(3)); passed = sum(T[h][0] for h in T); assert passed == int(fin.group(1))
verdict = {}
for line, h in (('C1', 3), ('C2', 4), ('C3', 5)): verdict[line] = None if T[h][4] != T[h][0] else False          # (a packing found would have stopped tally.py; undecided graphs make the line void)
verdict['C4'] = graphs > 100000; verdict['C5'] = passed > 20; verdict['C6'] = None if passed == 0 else (int(fin.group(2)) > 0)
assert all(v is not None for v in verdict.values()), 'a void line: %s' % verdict
print('line  chance  outcome')
for k in sorted(odds): print('%s    %.2f    %s' % (k, odds[k], 'HELD' if verdict[k] else 'did not hold'))
y = [1.0 if verdict[k] else 0.0 for k in sorted(odds)]; p = [odds[k] for k in sorted(odds)]; n = len(y); share = sum(y) / n
brier = lambda q: sum((a - b) ** 2 for a, b in zip(q, y)) / n
print('held %d of %d.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f; saying the share that held (%.2f) every time %.4f' % (sum(y), n, brier(p), brier([0.5] * n), share, brier([share] * n)))
print('(C4 was seen in part before the fingerprint was posted: the first member\'s size; without C4: mine %.4f, flat %.4f)' % (sum((a - b) ** 2 for a, b, k in zip(p, y, sorted(odds)) if k != 'C4') / (n - 1), 0.25))
print('counts used: %d graphs at the numbers of points that the count allows; %d pass the plain test; decided %s, not decided %d' % (graphs, passed, fin.group(2), undecided))
