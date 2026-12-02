"""after the second looks: tab24.body.py and built24b.py: Proposition P24 (iii) taken in (t'' does not add for a class of fourteen or sixteen either)"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('tab24.body.py', [
 ("    if max(s) == 12: assert t2 <= 40; return p + t + AMAX\n    return p + t + t2 + AMAX", "    if max(s) >= 12: return p + t + AMAX          # (ii) for twelve, (iii) for fourteen and sixteen (since the second looks)\n    return p + t + t2 + AMAX"),
 ("if max(s) != 12 else", "if max(s) < 12 else"),
 ("sorted([30928, 30784, 29800, 29056, 28936, 28552, 28216, 27808, 27240, 27256, 27144, 27096, 26696])\n", "sorted([30928, 30784, 29800, 29056, 28936, 28552, 28216, 27616, 26984, 27256, 27144, 27096, 26696])\n"),
])
rep('built24b.py', [
 ("       (12, 4, 4, 2, 2), (12, 6, 2, 2, 2)]            # the last two since the reports (Proposition P24)", "       (12, 4, 4, 2, 2), (12, 6, 2, 2, 2), (14, 4, 2, 2, 2), (16, 2, 2, 2, 2)]            # the last four since the reports and the second looks (Proposition P24 (ii), (iii))"),
])
print('ok')
