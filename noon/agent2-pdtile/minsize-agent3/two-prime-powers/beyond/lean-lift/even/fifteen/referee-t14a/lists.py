# The lists of structures and the numbers of Lemma N14, by program, from the rules the proof states.
import itertools
from math import comb


def parts(n, k, mx=None, mn=1):
    """partitions of n into exactly k parts >= mn, descending"""
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    for x in range(min(n, mx), mn - 1, -1):
        for rest in parts(n - x, k - 1, x, mn):
            yield (x,) + rest


def allparts(n, mn=1):
    for k in range(0, n + 1):
        yield from parts(n, k, None, mn)


print('(F3) live levels of q for fourteen elements, floor(13/(q-1)):', {q: 13 // (q - 1) for q in (5, 7, 11, 13, 17, 19)})

# ---- q = 5: a signing is bad at 5^(i_1) iff every group at level i_1 has five equal sums of signs ((F1), x = 1).
# structure: full groups (five parts >= 1 each) and the sizes of the subclasses outside (in groups that are not full: sums 0).
print()
print('q = 5: all structures (full groups; subclasses outside) of fourteen elements with at least one full group and a signing outside sum 0 that has five equal sums in every group:')
found = []
nstruct = 0
for nfull in (1, 2):
    for total in range(5 * nfull, 15):
        if nfull == 1:
            fulls = [(g,) for g in parts(total, 5)]
        else:
            fulls = []
            for s1 in range(5, total - 4):
                for g1 in parts(s1, 5):
                    for g2 in parts(total - s1, 5):
                        if g1 >= g2:
                            fulls.append((g1, g2))
        for fg in fulls:
            for out in allparts(14 - total):
                nstruct += 1
                wout = 1
                for u in out:
                    wout *= comb(u, u // 2) if u % 2 == 0 else 0
                cnt = 0
                sums = set()
                ranges = [range(-min(g), min(g) + 1) for g in fg]
                for cs in itertools.product(*ranges):
                    if sum(cs) == 0:
                        continue
                    w = wout
                    for g, c in zip(fg, cs):
                        for s in g:
                            w *= comb(s, (s + c) // 2) if (s + c) % 2 == 0 else 0
                    if w:
                        cnt += w
                        sums.add(abs(5 * sum(cs)))
                if cnt:
                    found.append((cnt, fg, out, sorted(sums), max(max(g) for g in fg), max(out) if out else 0))
print('   structures examined:', nstruct)
for cnt, fg, out, sums, mxf, mxo in sorted(found, reverse=True):
    print('   count %2d  full groups %s  outside %s  absolute sums of the signs %s  largest subclass %d' % (cnt, fg, out, sums, max(mxf, mxo)))
print('   forms found:', len(found), '; distinct (full groups, number of elements outside):', len({(f[1], sum(f[2])) for f in found}))

# ---- q = 7, 11, 13: one full group G with a single element; rules of the proof:
#   no subclass of two in G (a pair beside a single element gives a bad signing of three elements);
#   the R elements outside are split into subclasses of sizes other than 1 and 3.
W = {3: 3, 4: 1, 5: 10, 6: 4, 7: 35, 8: 13}     # ways for a subclass T of r elements, for the given v: (8.4), (8.5), (8.6), (8.7)/2, (8.8), (8.9)/2
OUT = {2: 2, 4: 6, 5: 2, 6: 20, 7: 8}           # ways for a subclass of u elements outside: (8.2), (8.4), (8.5), (8.6), (8.7)
for q in (7, 11, 13):
    print()
    print('q = %d: structures (sizes of G; R) with a single element in G that the two rules leave, and the bound 2 * prod W * (largest over the splittings of R):' % q)
    for size in range(q, 15):
        for g in parts(size, q):
            if g[-1] != 1:
                continue
            R = 14 - size
            if 2 in g:
                why = 'a subclass of two beside a single element'
                ok = False
            else:
                ok = True
            outs = [o for o in allparts(R) if not (1 in o or 3 in o)]
            if ok and not outs:
                ok = False
                why = 'R = %d cannot be split without a part 1 or 3' % R
            if not ok:
                print('   excluded: (%s; %d): %s' % (g, R, why))
                continue
            w = 2
            for r in g:
                if r >= 3:
                    w *= W[r]
            line = []
            for o in outs:
                wo = 1
                for u in o:
                    wo *= OUT[u]
                line.append((o, w * wo))
            print('   LEFT: (%s; %d): by splitting of R: %s; bound %d' % (g, R, line, max(x[1] for x in line)))
    full2 = [g for size in range(q, 15) for g in parts(size, q) if g[-1] >= 2]
    print('   full groups of %d without a single element (at most fourteen elements):' % q, full2)
    print('   two full groups: possible' if 2 * q <= 14 else '   two full groups: impossible (%d elements)' % (2 * q))
