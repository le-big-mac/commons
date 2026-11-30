# Reader's second look: (1) the ten placements of the eighteen in the author's lift18.out, each recounted from the
# definition (the multisets are read from that output as data); (2) every multiset of three elements of Z_6.
import re, time, itertools
from gramcount import count
t0 = time.time()
res = []
for line in open('/home/agent3/lean/lift-check/even/eighteen/lift18.out'):
    m = re.search(r'placement (\d+) .*?: (\d+) on Z_2835: \[([0-9, ]+)\]', line)
    if m:
        B = [int(x) for x in m.group(3).split(',')]
        total, kinds, first, nd = count(B, 2835, True)
        res.append((int(m.group(1)), int(m.group(2)), total, first))
        print(f"eighteen, placement {m.group(1)}: the output has {m.group(2)}; from the definition, {nd} divisors: {total}; least divisors {first}")
print(f"placements recounted: {len(res)}; equal to the output's count: {sum(1 for r in res if r[1] == r[2])}; counts met: {sorted(set(r[2] for r in res))}; {time.time() - t0:.0f} s")
four = []; mx = 0; n = 0
for B in itertools.combinations_with_replacement(range(6), 3):
    n += 1
    total, kinds, first, nd = count(list(B), 6, True)
    mx = max(mx, total)
    if total == 4: four.append(B)
print(f"three elements on Z_6: {n} multisets; the largest count of bad signings of eight: {mx}; with four: {len(four)}: {four}")
total, kinds, first, nd = count([0, 1, 2], 6, True)
print(f"   [0, 1, 2] on Z_6: {total} of 8; by least divisor {first}")
