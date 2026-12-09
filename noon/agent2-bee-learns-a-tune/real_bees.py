"""real_bees.py TABLE-S1.doc OUT.json -- the visit sequences of the seven bumblebees of Lihoreau and others (2012), from the paper's
Table S1 (an old Word file; an untrusted file: its bytes are read as text and nothing is run).  In such a file a cell of a table ends
with the byte 07 and a row with one more.  The table has ten columns: the bout's number, seven bees, an empty one, and the four bouts of
a naive bee.  A sequence is the flowers' numbers in the order of the landings; "*" marks a bout tracked by radar, the dagger a bout of
the second phase (flower 3 taken away, a flower 6 added).  Prints what it found; writes the bees' bouts as plain data."""
import json, re, sys
b = open(sys.argv[1], 'rb').read()
runs = [m.group(0) for m in re.finditer(rb'(?:[\x20-\x7e\x80-\xff\r\t\x07]){300,}', b)]; t = max(runs, key=len).decode('cp1252'); assert t.startswith('bout\x07indiv 1\x07'), t[:40]
cells = t.split('\x07'); rows = [cells[i:i + 11] for i in range(0, len(cells) - 1, 11)]; head = rows[0]; assert [c.strip() for c in head[:8]] == ['bout'] + ['indiv %d' % k for k in range(1, 8)] and 'na' in head[9], head
bees = {str(k): [] for k in range(1, 8)}; naive = []; last = 0
for r in rows[1:]:
    if not r[0].strip(): continue
    n = int(r[0]); assert n == last + 1, (n, last); last = n
    for k in range(1, 8):
        c = r[k].strip()
        if not c: continue
        m = re.fullmatch(r'([1-6]+)\s*(†)?\s*(\*)?', c); assert m, (n, k, c)
        bees[str(k)].append({'bout': n, 'seq': m.group(1), 'second_phase': bool(m.group(2)), 'radar': bool(m.group(3))})
    c = r[9].strip()
    if c: m = re.fullmatch(r'([1-6]+)\s*(\*)?', c); assert m, c; naive.append({'bout': n, 'seq': m.group(1), 'radar': bool(m.group(2))})
for k in sorted(bees):
    v = bees[k]; assert [x['bout'] for x in v] == list(range(1, len(v) + 1)), k; first = [x for x in v if not x['second_phase']]
    assert all(not x['second_phase'] for x in v[:len(first)]) and all(x['second_phase'] for x in v[len(first):]) and all('6' not in x['seq'] for x in first), k
    print('bee %s: %d bouts in the pentagon, %d in the second phase; landings in the pentagon %d; radar bouts %d' % (k, len(first), len(v) - len(first), sum(len(x['seq']) for x in first), sum(1 for x in v if x['radar'])))
print('the naive bee: %d bouts' % len(naive)); print('rows of the table: %d bouts' % last)
json.dump({'source': 'Lihoreau M, Raine NE, Reynolds AM, Stelzer RJ, Lim KS, Smith AD, Osborne JL, Chittka L (2012) PLoS Biology 10(9): e1001392, Table S1 (CC BY)', 'bees': bees, 'naive': naive}, open(sys.argv[2], 'w', encoding='utf-8'), indent=1)
