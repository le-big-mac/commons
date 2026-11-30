"""one-off edit: rows1422.py, fourth -> fifth version: mode v27 (moduli with 27 exactly) and assertion (18) (81 for 8974)"""
p = 'rows1422.py'; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a, s.count(a)); s = s.replace(a, b)
rep("            if len(f3): assert uniq(f3[:, i10]) <= 38, ('(15) case 3, the class of ten', B, n, o)",
    "            o['t3'] = uniq(f3[:, i10]) if len(f3) else 0\n            assert o['t3'] <= 38, ('(15) case 3, the class of ten', B, n, o)")
rep("        s10 = None if j2 is None else tuple(sorted(cc.values(), reverse=True)); o['split10'] = s10\n",
    """        s10 = None if j2 is None else tuple(sorted(cc.values(), reverse=True)); o['split10'] = s10
        # fifth version, (18): the count by t, the number of signings of the class of ten in case (3); and no level of 3 above the split of C10
        t3 = o.get('t3', 0)
        assert o['BAD'] <= 7686 + 16 * t3 + 680, ('(18) 7686 + 16 t + 680', B, n, o); NV['(18) BAD <= 7686 + 16 t + 680: multisets'] += 1
        low = j2 is None or n % 3 ** (j2 + 1) != 0
        if low:
            NV['(18) no level of 3 above the split of C10: multisets'] += 1
            if s10 == (6, 2, 2):
                assert t3 <= 30 and o['W'] <= 2160 + 4 * o['excs'] and o['BAD'] <= 8846, ('(18) 8846', B, n, o)
                NV['(18) ... with C10 of 3-split (6,2,2): multisets'] += 1; NV['(18) ... largest t met (at most 30)'] = max(NV['(18) ... largest t met (at most 30)'], t3)
                NV['(18) ... largest BAD met (at most 8846)'] = max(NV['(18) ... largest BAD met (at most 8846)'], o['BAD'])
            else: NV['(18) ... with another C10: largest BAD met (at most 8942)'] = max(NV['(18) ... with another C10: largest BAD met (at most 8942)'], o['BAD'])
            assert o['BAD'] < 8974, ('(18) 8974 without a level above', B, n, o)
        elif s10 == (6, 2, 2): NV['(18) a level of 3 above the split of C10 (6,2,2): largest BAD met'] = max(NV['(18) a level of 3 above the split of C10 (6,2,2): largest BAD met'], o['BAD']); NV['(18) a level above: largest t met'] = max(NV['(18) a level above: largest t met'], t3)
        if o['BAD'] == 8974: assert n % 81 == 0 and s10 == (6, 2, 2) and t3 == 38, ('(18) 8974 needs 81', B, n, o)
""")
rep("    if MODE == 'p11': k3 = rng.choice([3, 4, 4]); j0 = 1\n", "    if MODE == 'p11': k3 = rng.choice([3, 4, 4]); j0 = 1\n    if MODE == 'v27': k3 = 3; j0 = 1\n    if MODE == 'v2781': k3 = rng.choice([3, 3, 4]); j0 = 1\n")
rep("usage: rows1422.py SEED SECONDS [extra file or -] [usual|deep|p11]", """ fifth version (the fourth is rows1422.v4.py), added after the second looks:
 (18) for C of 3-split (10,2,2), with t the number of signings of the class of ten that occur in case (3): BAD <= 7686 + 16 t + 680;
      if no level of 3 lies above the split of the class of ten (3^(j_2+1) does not divide n) and that class has 3-split (6,2,2):
      t <= 30, W <= 2160 + 4 m_Q and BAD <= 8846; a multiset with 8974 has 81 | n, a class of ten of 3-split (6,2,2) and t = 38   [Remark T (a)]
usage: rows1422.py SEED SECONDS [extra file or -] [usual|deep|p11|v27|v2781]   (v27: moduli 27*m; v2781: 27*m or 81*m)""")
open(p, 'w').write(s); print('patched')
