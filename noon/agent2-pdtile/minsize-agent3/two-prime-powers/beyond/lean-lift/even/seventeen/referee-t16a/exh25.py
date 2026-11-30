# Referee: ALL multisets of sixteen elements of Z_25 (up to the symmetries of the count: the classes modulo 5 may be
# permuted, and inside each class the five classes modulo 25), each through the whole checker (Lemma N16 (a), (b), (e) and
# Lemma R16 (i) for d = 25; on Z_25 there is no other prime).  Then the like for Lemma R16 (ii) on Z_49: all multisets
# with the seven classes modulo 7 occupied and a class of at least seven elements spread over seven classes modulo 49.
import sys, time, itertools
import rlib, rcheck


def partitions(total, k, mx=None):
    """partitions of total into at most k parts"""
    if mx is None:
        mx = total
    if total == 0:
        yield ()
        return
    if k == 0:
        return
    for x in range(min(mx, total), 0, -1):
        for rest in partitions(total - x, k - 1, x):
            yield (x,) + rest


t0 = time.time()
types = {s: list(partitions(s, 5)) for s in range(0, 17)}
count = fails = 0
two = two_hit = 0
bystruct = {}
for sizes in partitions(16, 5):
    # classes of equal size: unordered choice of their types
    blocks = []
    for s in sorted(set(sizes), reverse=True):
        blocks.append(list(itertools.combinations_with_replacement(types[s], sizes.count(s))))
    for choice in itertools.product(*blocks):
        classes = [t for blk in choice for t in blk]
        B = []
        for c, t in enumerate(classes):
            for dg, mult in enumerate(t):
                B += [c + 5 * dg] * mult
        f, fo, fr, info = rcheck.analyse(B, 25)
        count += 1
        if info['two5']:
            two += 1
            two_hit += bool(info['E5'])
        if info['Np']:
            k = (info['s5'], info['i1'])
            e = bystruct.setdefault(k, [0, 0, 0])
            e[0] += 1; e[1] = max(e[1], info['N5']); e[2] = max(e[2], info['E5'])
        if f or fo or fr:
            fails += 1
            print('FAILURE', f, fo, fr, sorted(B), flush=True)
print('sixteen elements, all multisets of Z_25 up to the symmetries: %d; seconds %.0f; with a failure: %d' % (count, time.time() - t0, fails))
print('with two live levels of 5: %d; of them with a signing outside F_0 bad at 25: %d' % (two, two_hit))
print('multisets with N\' not empty, by (structure of the first live level of 5, that level): [multisets, largest |N_5|, largest |E_5|]')
for k in sorted(bystruct, key=str):
    print('  ', k, bystruct[k])

t1 = time.time()
types7 = {s: list(partitions(s, 7)) for s in range(0, 17)}
count = hits = 0
for sizes in partitions(16, 7):
    if len(sizes) < 7 or sizes[0] < 7:
        continue
    blocks = []
    for s in sorted(set(sizes), reverse=True):
        blocks.append(list(itertools.combinations_with_replacement(types7[s], sizes.count(s))))
    for choice in itertools.product(*blocks):
        classes = [t for blk in choice for t in blk]
        if not any(len(t) == 7 for t in classes):
            continue          # level 2 of 7 not live
        B = []
        for c, t in enumerate(classes):
            for dg, mult in enumerate(t):
                B += [c + 7 * dg] * mult
        bad = rlib.badsets(B, 49)
        count += 1
        if bad[49].any():
            hits += 1
            print('FAILURE of R16 (ii): signings bad at 49:', sorted(B), flush=True)
print('sixteen elements of Z_49 with the levels 1 and 2 of 7 live, up to the symmetries: %d; with a signing bad at 49: %d; seconds %.0f' % (count, hits, time.time() - t1))
print('false positives of the modular filter:', rlib.FALSEPOS[0])
