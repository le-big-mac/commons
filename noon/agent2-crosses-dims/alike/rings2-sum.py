# rings2-sum.py C P K H N : puts together the N print-outs of rings2.py's parts (rings2-C-P-K-H.part-i-of-N.out) for one case: every part
# must have ended (its last line is the summary line), all parts must name the same patterns with the same counts, and the batches of the
# parts together must be all batches (the graphs put through the sieve by the parts add up to what the patterns hold, where no F is asked
# for).  Prints one line for each pattern that the traces do not rule out, and the totals.
import sys, re
C, P, K, H, N = [int(x) for x in sys.argv[1:6]]; D = sys.argv[6] if len(sys.argv) > 6 else '.'
LAST = re.compile(r'%d rings of %d points, %d neighbours, %d layers \(part (\d+) of %d\): (\d+) graphs in all, in (\d+) patterns; ruled out by the traces: (\d+) graphs in (\d+) patterns; put through the sieve here: (\d+); pass the sieve: (\d+); with a packing: (\d+); none: (\d+); not decided: (\d+); the least margin by which a graph fails the sieve: ([\d.e+-]+|inf)' % (C, P, K, H, N))
PAT = re.compile(r'   sizes inside the rings (\[[\d, ]+\]), between them (\[[\d, ]+\]): (\d+) graphs, (\d+) after a 1 is put in one set( \(the traces ask for F = (\d+)\))?; numbers left to the sieve: (\d+) of (\d+); pass the sieve: (\d+) \(\d+ s\)')
RUL = re.compile(r'   sizes inside the rings (\[[\d, ]+\]), between them (\[[\d, ]+\]): (\d+) graphs; numbers left to the sieve: (\d+) of (\d+); RULED OUT BY THE TRACES')
tot = None; kept = {}; order = []; ruled = None; through = 0; passed = 0; pack = 0; none = 0; undec = 0; margin = float('inf')
for i in range(1, N + 1):
    L = open('%s/rings2-%d-%d-%d-%d.part-%d-of-%d.out' % (D, C, P, K, H, i, N), encoding='utf-8').read().rstrip('\n').split('\n')
    m = LAST.fullmatch(L[-1]); assert m and int(m.group(1)) == i, 'part %d has not ended: %s' % (i, L[-1][:120])
    head = (int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5)))
    assert tot in (None, head), 'the parts do not agree on the patterns'; tot = head
    through += int(m.group(6)); passed += int(m.group(7)); pack += int(m.group(8)); none += int(m.group(9)); undec += int(m.group(10)); margin = min(margin, float(m.group(11)))
    r = []; k = []
    for x in L[1:-1]:
        a = RUL.fullmatch(x); b = PAT.fullmatch(x)
        if a: r.append((a.group(1), a.group(2), int(a.group(3))))
        elif b: k.append(((b.group(1), b.group(2)), int(b.group(3)), int(b.group(4)), b.group(6), int(b.group(7)), int(b.group(8)), int(b.group(9))))
        else: assert 'A PERFECT PACKING' in x, x[:120]
    assert ruled in (None, r), 'the parts do not agree on what is ruled out'; ruled = r
    assert len(r) == head[3] and sum(x[2] for x in r) == head[2] and len(r) + len(k) == head[1]
    for key, full, cnt, F, left, need, ps in k:
        if key not in kept: kept[key] = [full, cnt, F, left, need, 0]; order.append(key)
        assert kept[key][:5] == [full, cnt, F, left, need]; kept[key][5] += ps
    assert len(k) == len(order)
assert sum(v[0] for v in kept.values()) + tot[2] == tot[0] and passed == sum(v[5] for v in kept.values())
noF = sum(v[1] for v in kept.values() if v[2] is None); withF = sum(v[1] for v in kept.values() if v[2] is not None)
assert noF <= through <= noF + withF, (noF, through, withF)                  # with an F asked for, only the choices with that F are put through
print('%d rings of %d points, %d neighbours, %d layers, from the print-outs of %d parts: the patterns that the traces do not rule out' % (C, P, K, H, N))
for key in order:
    full, cnt, F, left, need, ps = kept[key]
    print('   inside the rings %s, between them %s: %d graphs, %d after a 1 is put in one set; numbers left to the sieve: %d of %d%s; pass the sieve: %d' % (key[0], key[1], full, cnt, left, need, '' if F is None else '; the traces ask for F = %s' % F, ps))
print('%d rings of %d points, %d neighbours, %d layers: %d graphs in all, in %d patterns; ruled out by the traces: %d graphs in %d patterns; left: %d graphs in %d patterns, %d after a 1 is put in one set; put through the sieve (with the F that the traces ask for, where they ask): %d; pass the sieve: %d; with a packing: %d; none: %d; not decided: %d; the least margin by which a graph fails the sieve: %.3g'
      % (C, P, K, H, tot[0], tot[1], tot[2], tot[3], tot[0] - tot[2], len(order), noF + withF, through, passed, pack, none, undec, margin))
