set -e
f=lists24p.py
perl -0pi -e 's/def o_R2\(r\):\n/def P1210_top(sC=None):\n    """Remark 9: K = (6,2,2) and j_K < j_C: type A at most 30 (924 + y) + 10 (924 + o_C); type B at most (o_C - y) 80 + 252 y"""\n    oC = O[12] if sC is None else o12[sC]; y = min(NP[12], oC)\n    return 30 * (Z(12) + y) + 10 * (Z(12) + oC) + (oC - y) * M10[(6, 2, 2)] + y * Z(10)\ndef o_R2(r):\n/' $f
perl -0pi -e 's/    w = without_tables\(\); print/    r9 = max(max(lt.values()), max(v for sp, v in ge.items() if sp != (6, 2, 2)), P1210_top())\n    print(\x27Remark 9: K = (6,2,2), j_K < j_C: at most %d; Lemma P1210 can then read %d\x27 % (P1210_top(), r9)); assert P1210_top() == 52436 and r9 == 52820 and all(P1210_top(sp) <= 52436 for sp in o12)\n    for (x, y, z), q in (((12, 10, 2), r9),): print(\x27   the row (12,10,2) then: %d\x27 % (Eq(x, y, z) + S_R4p(x, y, z) + 2 * q + 30928))\n    w = without_tables(); print/' $f
f=pairs24p.py
perl -0pi -e 's/    if jK < jC or jK == INF: return ge, \x27j_K < j_C\x27\n/    if jK < jC or jK == INF:\n        if jK < jC and sK == (6, 2, 2): ge = min(ge, L.P1210_top(sC))          # Remark 9\n        return ge, \x27j_K < j_C\x27\n/' $f
