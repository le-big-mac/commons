"""Plan for twenty-four elements: the pieces E (= T), S', S, W, N' of the best multiset known for each of the twelve
first splits with three even classes (the coordinator's recount-ends-1.out, all on Z_8505), exactly (lib24.py).
usage: rows24.py"""
import re, time
import lib24
seen = {}
for line in open('/home/agent3/lean/lift-check/even/twenty-four/recount-ends-1.out'):
    m = re.match(r'(\S+)\s+Z_(\d+)\s+12 pairs\s+first split \(([\d, ]+)\): the search (\d+), EXACT (\d+).*pairs at \[([\d, ]+)\]', line)
    if not m: continue
    n = int(m.group(2)); sp = tuple(int(x) for x in m.group(3).split(',')); ex = int(m.group(5)); P = [int(x) for x in m.group(6).split(',')]
    if sp not in seen or ex > seen[sp][0]: seen[sp] = (ex, n, P, m.group(1))
print('| first split | best count (recount-ends-1.out) | my exact count | E | S\' (all of II other) | S = S\' outside N\' | III outside F_0 | W = III outside F_0 and N\' | N\' | classes mod 5 | classes mod 7 | below 3205822 |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for sp in sorted(seen, key=lambda s: -seen[s][0]):
    ex, n, P, name = seen[sp]
    res, parts = lib24.pieces(P, n, verbose=False)
    B = [x for x in P for _ in (0, 1)]
    assert res['T'] + res['S'] + res['W0'] + res['Np'] == res['total'] - res['F0'], (sp, res)
    print('| %s | %d | %d | %d | %d | %d | %d | %d | %d | %s | %s | %d |' % (str(sp).replace(' ', ''), ex, res['total'], res['T'], res['Sp'], res['S'], res['IIIF'], res['W0'], res['Np'], lib24.classes(B, 5), lib24.classes(B, 7), 3205822 - res['total']), flush=True)
    print('   %s: split found %s; 3-tree: %s; pairs %s' % (name, res['split'], ' / '.join(l.strip() for l in lib24.tree3(B, n)), sorted(P)))
