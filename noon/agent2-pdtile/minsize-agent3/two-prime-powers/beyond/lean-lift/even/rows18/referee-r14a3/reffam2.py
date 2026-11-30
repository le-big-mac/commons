# reffam2.py (reffam.py with the place of P, P' in the key of the statistics) -- the family "nine pairs on Z_2835 with the 3-tree (14,2,2), (10,2,2), (6,2,2), (2,2,2)", gone through
# WHOLE for given size lists modulo 5 and modulo 7 (all placements of the nine pairs, up to the 48 symmetries of the
# 3-tree: the three pairs of the class of six, the two pairs beside it, Q and Q', P and P').
# usage: reffam.py S5 S7 PART PARTS SECONDS     e.g.  reffam.py 4,4,4,4,2 4,4,2,2,2,2,2 0 2 640
# units: 0,1,2 the pairs of the six; 3,4 the pairs beside the six in the class of ten; 5,6 = Q,Q'; 7,8 = P,P'.
import sys, time, itertools, json
argv = sys.argv[:]
sys.argv = ['x', '0', '0', 'base']
import reftest as rt
import refcnt as rc

s5 = tuple(int(x) for x in argv[1].split(','))
s7 = tuple(int(x) for x in argv[2].split(','))
part, parts, secs = int(argv[3]), int(argv[4]), float(argv[5])
assert all(s % 2 == 0 for s in s5 + s7) and sum(s5) == 18 and sum(s7) == 18

GROUP = []
for p in itertools.permutations(range(3)):
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                g = list(p) + ([4, 3] if a else [3, 4]) + ([6, 5] if b else [5, 6]) + ([8, 7] if c else [7, 8])
                GROUP.append(tuple(g))
assert len(set(GROUP)) == 48


def partitions(units, sizes):
    """all set partitions of units into blocks of the given sizes (as sorted tuples of sorted tuples)."""
    out = set()

    def rec(rest, sizes, acc):
        if not sizes:
            out.add(tuple(sorted(acc)))
            return
        first = rest[0]
        for s in set(sizes):
            for comb in itertools.combinations(rest[1:], s - 1):
                blk = (first,) + comb
                r2 = [u for u in rest if u not in blk]
                sz = list(sizes); sz.remove(s)
                rec(r2, sz, acc + [blk])
    rec(list(units), [s // 2 for s in sizes], [])
    return sorted(out)


def act(g, pi):
    return tuple(sorted(tuple(sorted(g[u] for u in blk)) for blk in pi))


P5 = partitions(range(9), s5)
P7 = partitions(range(9), s7)
reps = []
seen5 = set()
for pi in P5:
    if pi in seen5:
        continue
    orb = set(act(g, pi) for g in GROUP)
    seen5 |= orb
    stab = [g for g in GROUP if act(g, pi) == pi]
    seen7 = set()
    for rho in P7:
        if rho in seen7:
            continue
        seen7 |= set(act(g, rho) for g in stab)
        reps.append((pi, rho))
total = len(reps)
mine = reps[part::parts]

# 3-adic residues modulo 81, split level 1
D = {0: (0, 0, 0, 0), 1: (0, 0, 0, 1), 2: (0, 0, 0, 2), 3: (0, 0, 1, 0), 4: (0, 0, 2, 0), 5: (0, 1, 0, 0), 6: (0, 2, 0, 0), 7: (1, 0, 0, 0), 8: (2, 0, 0, 0)}
R3 = {u: d[0] + 3 * d[1] + 9 * d[2] + 27 * d[3] for u, d in D.items()}


def multiset(pi, rho):
    c5 = {}; c7 = {}
    for t, blk in enumerate(pi):
        for u in blk: c5[u] = t
    for t, blk in enumerate(rho):
        for u in blk: c7[u] = t
    # positions as in reftest: 0..9 the class of ten (units 0,1,2,3,4), 10,11 = Q, 12,13 = Q', 14,15 = P, 16,17 = P'
    order = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    r3 = []; r5 = []; r7 = []
    for u in order:
        r3 += [R3[u]] * 2; r5 += [c5[u]] * 2; r7 += [c7[u]] * 2
    return rt.crt([(81, r3), (5, r5), (7, r7)])


t0 = time.time()
viol = []
hist = {}
stats = {}
done = 0
top = []
for pi, rho in mine:
    if time.time() - t0 > secs:
        break
    n, B = multiset(pi, rho)
    r = rc.pieces(B, n)
    assert r is not None and r['splitC'] == (10, 2, 2)
    rt.check(n, B, r, viol)
    done += 1
    hist[r['BAD']] = hist.get(r['BAD'], 0) + 1
    k = rt.kind(r) + ' / P in %s, P2 in %s, one class: %s' % tuple(sorted([str(r['Pin']), str(r['P2in'])]) + [r['sameclass']])
    st = stats.setdefault(k, {'n': 0, 'BAD': 0, 'S': 0, 'W': 0, 'NP': 0, 'mQ': 0, 'S+4mQ': 0, 'S+4mQ+NP': 0})
    st['n'] += 1
    mq = r['mQ'] or 0
    for key, val in (('BAD', r['BAD']), ('S', r['S']), ('W', r['W']), ('NP', r['NP']), ('mQ', mq), ('S+4mQ', r['S'] + 4 * mq), ('S+4mQ+NP', r['S'] + 4 * mq + r['NP'])):
        st[key] = max(st[key], val)
    if r['BAD'] >= 8966:
        # where are P, P' ?
        b5 = [blk for blk in pi if 7 in blk][0]; b5b = [blk for blk in pi if 8 in blk][0]
        b7 = [blk for blk in rho if 7 in blk][0]; b7b = [blk for blk in rho if 8 in blk][0]
        top.append((r['BAD'], 'P,P2 one class of four mod 5: %s; P in a class of four mod 7: %s; P2 in a class of four mod 7: %s' % (b5 == b5b and len(b5) == 2, len(b7) == 2, len(b7b) == 2), r['T'], r['S'], r['W'], r['NP'], mq, n, B))
print('reffam %s x %s part %d of %d: %d classes of placements in all, %d in this part, %d done, %.0f seconds; violations: %d' % (s5, s7, part, parts, total, len(mine), done, time.time() - t0, len(viol)))
for v in viol[:30]:
    print('VIOLATION', v)
print('Bad outside sum 0 (value: classes of placements):', sorted(hist.items(), reverse=True)[:12])
for k in sorted(stats):
    print(k, '::', json.dumps(stats[k]))
ok_all = all(('one class of four mod 5: True' in t[1] and t[1].count('True') == 3) for t in top if t[0] == 8974)
print('placements with 8966 or more: %d; those with 8974: %d; every one with 8974 has P u P2 = a class of four modulo 5 and each of P, P2 inside a class of four modulo 7: %s' % (len(top), sum(1 for t in top if t[0] == 8974), ok_all))
for t in top[:6]:
    print('  ', t)
