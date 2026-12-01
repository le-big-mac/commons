# mk3.py -- builds rowtest3.py from rowtest.py: the numbers and clauses of the text as revised (second look).
s = open('rowtest.py', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old, s.count(old))
    s = s.replace(old, new)
rep("MS = dict(zip(SIX, [2048, 1920, 2512, 1716, 2496, 1844]))", "MS = dict(zip(SIX, [2048, 1920, 1928, 1716, 2496, 1600]))")
rep("BOUND = dict(zip(SIX, [131498, 130846, 131470, 130224, 130974, 129874]))", "BOUND = dict(zip(SIX, [131498, 130846, 130886, 130224, 130974, 129630]))")
rep("SIII = dict(zip(SIX, [280, 256, 608, 636, 848, 1156]))", "SIII = dict(zip(SIX, [152, 128, 480, 508, 528, 644]))")
rep("        res = pieces(B, n)\n    except AssertionError:\n        return None\n    count += 1\n",
    "        res = pieces(B, n, want_sets=True)\n    except AssertionError:\n        return None\n    count += 1\n"
    "    Sset = res['sets']['S']\n"
    "    inj = int(Sset.reshape(1 << 11, 4, 512).sum(axis=1).max()) <= 1 if Sset.any() else True      # eta: P' dropped\n"
    "    injp = int(Sset.reshape(1 << 11, 4, 4, 128).sum(axis=2).max()) <= 1 if Sset.any() else True  # eta': P dropped\n")
rep("    check('x_C <= 172', xC <= 172, info + (XW,))", "    check('X146 x_C <= 146', xC <= 146, info + (XW,))\n    check('R22-U (a) |S| <= 2178', S <= 2178, info + (S,))")
rep("            check('S22 (II) |S| <= 256 (128 with a class of two)', S <= (128 if 2 in cs[1:] else 256), info + (S,))",
    "            check('S22+ (II+) |S| <= 128', S <= 128, info + (S,))\n            mx('S in case II %s' % (s,), S)\n"
    "            if min(cs[1:]) >= 4:\n                check('S22+ (0+) eta and eta\\' injective on S (case II)', inj and injp, info)")
rep("            check('S22 (III) |S| <= number of the list', S <= SIII[s], info + (S,))",
    "            check('S22+ (III+) |S| <= 152, 128, 480, 508, 528, 644', S <= SIII[s], info + (S,))\n            mx('S in case III %s' % (s,), S)")
rep("            check('S22 (I) |S| <= Q + 128', S <= SI[s][cs[1]], info + (S,))",
    "            check('S22 (I) |S| <= Q + 128', S <= SI[s][cs[1]], info + (S,))\n            check('S22+ (0+) eta and eta\\' injective on S (case I)', inj and injp, info)")
rep("        if s in BIG:\n            check('N22 (b) |N\\'(B)| <= nu_s', NP <= NU[s], info + (NP,))",
    "        if s in BIG:\n            check('N22 (b) |N\\'(B)| <= nu_s', NP <= NU[s], info + (NP,))\n"
    "            check('R22-U (c) |S| <= 2026 and the sum <= 2026 + 688 + nu_s', S <= 2026 and h <= 2026 + 688 + NU[s], info + (S, h))\n"
    "        else:\n            check('U20 Statement 8: |N\\'(B)| <= 6780 (not heavy); R22-U (b) sum <= 9646', NP <= 6780 and h <= 9646, info + (NP, h))")
open('rowtest3.py', 'w', encoding='utf-8').write(s)
print('rowtest3.py written')
