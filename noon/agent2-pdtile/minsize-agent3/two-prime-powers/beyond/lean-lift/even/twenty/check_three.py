"""agent3, 30 November 2026.  Item 4 of expect-place20.md: the counter of place20.py on the three placements of
29 November (eighteen/lift20.out, counted there from the definition).  Reads the lists from that file."""
import re, sys
src = open('place20.py').read().split("kind = sys.argv[1]")[0]
exec(src)
want = []
for line in open('../eighteen/lift20.out'):
    m = re.match(r'placement (\d): (\d+) on Z_2835: \[([0-9, ]+)\]', line)
    if m: want.append((int(m.group(1)), int(m.group(2)), [int(x) for x in m.group(3).split(',')]))
assert len(want) == 3
ok = 0
for i, exact, B in want:
    assert sorted(B[0::2]) == sorted(B[1::2])
    pairs = sorted(set(B)); assert len(pairs) == 10
    lab = []
    for b in BASE:
        (x,) = [p for p in pairs if p % 405 == b]; lab.append(x % 7)
    tot, B2, by = count(lab)
    assert sorted(B2) == pairs
    sizes = tuple(sorted((2 * lab.count(c) for c in set(lab)), reverse=True))
    print('placement %d of 29 November: classes modulo 7 %s, sizes %s: the counter gives %d, the count from the definition was %d: %s' % (i, lab, sizes, tot, exact, 'equal' if tot == exact else 'DIFFERENT'))
    ok += (tot == exact)
print('equal for %d of %d placements' % (ok, len(want)))
