"""one-off edit of lib886.py (run through the wrapper; computes nothing): the sharper clauses of Lemma S886 as assertions"""
s = open('lib886.py').read()
old_start = s.index("        if not r['caseIII']: assert r['n1'] <= 96")
old_end = s.index("    return r\ndef line(r):")
new = """        both = r['sp2'] and r['sp3']; one = (r['sp2'] or r['sp3']) and not both
        if not r['caseIII']: assert r['n1'] <= 96, ('(d) n1 <= 96', B, n, r)
        else:
            assert r['r1X'] <= r['a'] + 4 and r['r1X2'] <= r['b'] + 4, ('(e) the part counts', B, n, r)
            assert r['TX'] <= min(16 * r['n1'], 34 * r['a'] + 128) and r['TX2'] <= min(16 * r['n1'], 34 * r['b'] + 128), ('(e)', B, n, r)
            assert r['TX'] + r['TX2'] <= 2082 and r['Sp'] <= 2660, ('(e) K', B, n, r)
        if both:
            if r['caseIII']: assert r['L1'] == (8, 2, 2, 2, 2) and r['LB'] == (14, 2, 2, 2, 2), ('(g) both special, inside', B, n, r)
            else: assert r['LB'] == (6, 4, 4, 4, 4) and r['i1'] is None and r['n1'] <= 80 and r['n1'] <= 8 and r['Sp'] <= 2594, ('(g) both special', B, n, r)
        if not r['caseIII']:
            if one: assert r['Sp'] <= 27 * r['n1'] + 34 and r['Sp'] <= 2626, ('(f) one special', B, n, r)
            if not one and not both: assert r['Sp'] <= 22 * r['n1'] + 578 and r['Sp'] <= 2690, ('(f) plain', B, n, r)
        if r['LB'] == (6, 4, 4, 4, 4) and (r['sp2'] or r['sp3']): assert both, ('(g) under (6,4,4,4,4) special means both', B, n, r)
        assert r['Sp'] <= 2690, ('Lemma S886', B, n, r)
        assert r['Sp'] + r['Np'] <= 10896 and r['out'] <= 130704, ('Theorem R886', B, n, r)
"""
s = s[:old_start] + new + s[old_end:]
s = s.replace("    r['caseIII'] = L1 in THREE; r['L1'] = L1\n", "    r['caseIII'] = L1 in THREE; r['L1'] = L1; r['i1'] = i1\n")
s = s.replace("the bounds for T_X", "the bounds for T_X")
open('lib886.py', 'w').write(s)
print('lib886.py edited')
