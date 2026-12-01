"""agent3, 1 December 2026.  The two multisets of final43.json counted again with outputs kept (the reader of section
43 found that my first runs of these two instruments had left no file): each over ALL its signings by exactn.count (the
counter of section 37's reader of the numbers), and the twenty-six, which is pairs, also by exactpairs.count_exact.
Each number is held against final43.json, with the numbers by the least bad divisor.   usage: recount43full.py 24|26"""
import sys, time, json
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
F = json.load(open('final43.json')); m = sys.argv[1]; e = F[m]; B = sorted(e['elements'] if 'elements' in e and len(e['elements']) == int(m) else [x for x, mu in e['items'] for _ in range(mu)]); n = e['n']; assert len(B) == int(m)
want = {int(k): v for k, v in e['first'].items()}
t0 = time.time(); tot, first, bad = exactn.count(B, n); first = {int(k): int(v) for k, v in first.items() if v}
print('%s elements on Z_%d, exactn.count over all 2^%s signings: %d bad signings (final43.json: %d: %s); by the least bad divisor: %s (%s as in final43.json); %d s' % (m, n, m, tot, e['count'], 'EQUAL' if tot == e['count'] else 'DIFFERENT', ', '.join('%d: %d' % kv for kv in sorted(first.items())), 'the same' if first == {k: v for k, v in want.items() if v} else 'NOT the same', time.time() - t0), flush=True)
if m == '26':
    from exactpairs import count_exact
    P = [x for x, mu in e['items']]; assert all(mu == 2 for x, mu in e['items'])
    t0 = time.time(); r = count_exact(P, n); c = r[0] if isinstance(r, tuple) else r
    print('26 elements on Z_%d, exactpairs.count_exact: %d bad signings (final43.json: %d: %s); %d s' % (n, c, e['count'], 'EQUAL' if c == e['count'] else 'DIFFERENT', time.time() - t0), flush=True)
