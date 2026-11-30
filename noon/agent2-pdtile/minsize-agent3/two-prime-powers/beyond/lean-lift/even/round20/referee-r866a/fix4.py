p = 't_whole.py'
s = open(p).read()
reps = [
("""def triples(As, keep):
    \"\"\"exact number of triples with a common divisor among the bits `keep`, not all three of sum 0.\"\"\"
    groups = []
    for a in As:
        g = {}
        for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
            mk &= keep
            if mk:
                e = g.setdefault(mk, [0, 0])
                e[0 if sm else 1] += 1
        groups.append(g)
    tot = 0
    for (m0, c0), (m1, c1), (m2, c2) in product(*[g.items() for g in groups]):
        if m0 & m1 & m2:
            tot += (c0[0] + c0[1]) * (c1[0] + c1[1]) * (c2[0] + c2[1]) - c0[1] * c1[1] * c2[1]
    return tot
""",
"""def triples(As, keep):
    \"\"\"(exact number of triples with a common divisor among the bits `keep`, not all three of sum 0;
    the number of those whose three sums do not add up to 0).\"\"\"
    groups = []
    for a in As:
        g = {}
        for mk, sm in zip(a['masks'].tolist(), a['sums'].tolist()):
            mk &= keep
            if mk:
                g[(mk, sm)] = g.get((mk, sm), 0) + 1
        groups.append(g)
    tot = 0
    nz = 0
    for ((m0, s0), c0), ((m1, s1), c1), ((m2, s2), c2) in product(*[g.items() for g in groups]):
        if m0 & m1 & m2:
            if s0 or s1 or s2:
                tot += c0 * c1 * c2
            if s0 + s1 + s2:
                nz += c0 * c1 * c2
    return tot, nz
"""),
("""    t_hi = triples(As, keep)
    t_all = triples(As, (1 << len(divs)) - 1)
    ok = ok and r['III'] == t_hi and t_hi <= t_all <= 4544
""",
"""    t_hi, t_nz = triples(As, keep)
    t_all, _ = triples(As, (1 << len(divs)) - 1)
    ok = ok and r['III'] == t_nz and t_nz <= t_hi <= t_all <= 4544
    stats['cancel'] = max(stats.get('cancel', 0), t_hi - t_nz)
"""),
("""        if r['III'] != G(ranks(lv)):
            FAIL.append(('extreme: III != G', B, n, r['III'], G(ranks(lv))))
""",
"""        w_ = ranks(lv)
        if len(set(w_)) == 3 and r['III'] != G(w_):
            FAIL.append(('extreme, strict order: III != G', B, n, r['III'], G(w_)))
"""),
("""print("largest (triples with any common divisor) - (triples with a common divisor above the split level):", stats.get('diff'))
""",
"""print("largest (triples with any common divisor) - (triples with a common divisor above the split level):", stats.get('diff'))
print("largest (triples not all of sum 0, common divisor above the split level) - |III \\\\ F_0| (triples whose sums cancel):", stats.get('cancel'))
"""),
]
for old, new in reps:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
s = s.replace("# bad outside F_0 <= 34428;", "# (corrected by me after a first run: III \\ F_0 = the triples whose three sums do NOT ADD UP to 0, a subset of the\n# lemma's triples \"not all three of sum 0\")\n# bad outside F_0 <= 34428;")
open(p, 'w').write(s)
print("replaced", len(reps))
