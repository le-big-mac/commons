"""one-off: after1644.py gets (g), the table of one level of 7 for twenty-four elements by Tool 1 (the number behind
"1024 outside the seven lists"), and prints how many layings have the largest W"""
s = open('after1644.py').read()
old = "        wmax[t7] = best[0]\n"
assert s.count(old) == 1
s = s.replace(old, "        wmax[t7] = best[0]\n        nmax = sum(1 for y7, z7 in layings(t7) if W_laying(t7, y7, z7) == best[0])\n        up = len(set(itertools.permutations(t7)))\n")
old = "(%d layings, %d with W > 0; all of these and %d others checked by enumeration)' % (str(t7).replace(' ', ''), best[0], best[1][0], best[1][1], n, pos, len(sample) - pos))"
assert s.count(old) == 1
s = s.replace(old, "(%d layings, %d with W > 0; all of these and %d others checked by enumeration; %d layings have the largest W)' % (str(t7).replace(' ', ''), best[0], best[1][0], best[1][1], n, pos, len(sample) - pos, nmax))")
old = "    print('after1644.py: every assertion passed')\n"
assert s.count(old) == 1
new = '''    # (g) one level of 7 for twenty-four elements, by Tool 1: full groups (seven sizes of one parity each) with common sums, R other elements
    def parts7(m, parity):
        """partitions of m into exactly seven positive parts of the given parity, as non-increasing tuples"""
        out = []
        def rec(left, k, cap, cur):
            if k == 0:
                if left == 0: out.append(tuple(cur))
                return
            for v in range(min(cap, left - (k - 1)), 0, -1):
                if v % 2 == parity: rec(left - v, k - 1, v, cur + [v])
        rec(m, 7, m, [])
        return out
    groups = [(g, par) for m in range(7, 25) for par in (0, 1) for g in parts7(m, par)]
    def cnt_struct(gs):
        """signings outside F_0 with seven equal sums in each full group, sum 0 on the R other elements (at most Z(R) ways)"""
        R = 24 - sum(sum(g) for g in gs)
        if R < 0: return None
        tot = 0
        ranges = [range(-min(g), min(g) + 1) for g in gs]
        for ss in itertools.product(*ranges):
            if sum(ss) == 0: continue
            p = 1
            for g, sg in zip(gs, ss):
                for r in g: p *= bn(r, sg)
            tot += p
        return tot * ar.Zr(R)
    table = []
    for i, (g1, _) in enumerate(groups):
        c = cnt_struct([g1])
        if c: table.append((c, (g1,), 24 - sum(g1)))
        for g2, _ in groups[i:]:
            if sum(g1) + sum(g2) > 24: continue
            c = cnt_struct([g1, g2])
            if c: table.append((c, (g1, g2), 24 - sum(g1) - sum(g2)))
            for g3, _ in groups:
                if sum(g1) + sum(g2) + sum(g3) <= 24 and g3 <= g2:
                    c = cnt_struct([g1, g2, g3])
                    if c: table.append((c, (g1, g2, g3), 24 - sum(g1) - sum(g2) - sum(g3)))
    table.sort(reverse=True)
    print('(g) one level of 7 of twenty-four elements, Tool 1 (seven equal sums in every full group, sum 0 on the others, not sum 0 in all): the largest numbers: ' + '; '.join('%d at %s%s' % (c, '+'.join(str(g).replace(' ', '') for g in gs), (' and %d others' % R) if R else '') for c, gs, R in table[:9]))
    assert [c for c, gs, R in table[:8]] == [2048, 1920, 1800, 1792, 1680, 1680, 1584, 1024]
    assert set(gs[0] for c, gs, R in table[:7]) == set(LISTS7) and all(len(gs) == 1 and R == 0 for c, gs, R in table[:7])
    print('after1644.py: every assertion passed')
'''
s = s.replace(old, new)
open('after1644.py', 'w').write(s)
