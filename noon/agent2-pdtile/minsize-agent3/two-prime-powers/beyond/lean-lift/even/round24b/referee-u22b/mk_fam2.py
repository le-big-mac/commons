# makes fam2.py from fam.py: the faster counter uc2, and bases with the FIRST kind's structures (17 and 7 placed for
# five equal sums) laid over the second kind's structures of 5, 13, 11.
src = open("fam.py").read()
src = src.replace("import uc\n", "import uc2 as uc\n", 1)
add = '''
def base_first(lst, kind, rnd, keep13=True):
    """the first kind: ((6,1^16); 0) at 17 with (16,1^6) at 7, the six placed for five equal sums, laid over the
    structure of 5 (and 13, 11) of the second kind"""
    name, res, eta = base(lst, kind, rnd, "K", "none")
    cls = layout(lst)
    six = []
    for c in cls:
        six += rnd.sample(c, (len(c) - 2) // 2)
    r7 = [0] * 22; r17 = [0] * 22; t = 1
    for u, j in enumerate(six): r7[j] = u + 1
    for j in range(22):
        if j not in six:
            r17[j] = t; t += 1
    res[7] = r7; res[17] = r17
    if not keep13:
        res.pop(13, None); res.pop(11, None)
    return "%s, D as (%s), FIRST kind placed (17 and 7 for five equal sums)%s" % (lst, kind, "" if keep13 else ", no 13, 11"), res, eta

'''
src = src.replace("def all_bases(rnd):", add + "def all_bases(rnd):")
src = src.replace("                out.append(base((12, 4, 2, 2, 2), kind, rnd, opt7, opt17))\n    return out",
 "                out.append(base((12, 4, 2, 2, 2), kind, rnd, opt7, opt17))\n    for lst, kinds in (((10, 4, 4, 2, 2), ('six', 'six3')), ((10, 6, 2, 2, 2), ('six', 'six3')), ((12, 4, 2, 2, 2), ('G', 'H', 'F', 'E'))):\n        for kind in kinds:\n            for keep in (True, False):\n                for rep in range(2):\n                    out.append(base_first(lst, kind, rnd, keep))\n    return out")
assert "base_first(lst, kind, rnd, keep)" in src
open("fam2.py", "w").write(src)
