# adds to fam3.py the bases for Fact T'' under (12,4,2,2,2): the class of twelve and each class of two as (2^7) at 7
src = open("fam3.py").read()
add = '''
def tpp_base(rnd, opt):
    lst = (12, 4, 2, 2, 2)
    cls = F.layout(lst)
    r5 = [0] * 22; r7 = [0] * 22
    for ci, c in enumerate(cls):
        for j in c: r5[j] = ci
    for t, j in enumerate(cls[0]): r7[j] = 1 + t // 2
    if opt == "half":
        r7[cls[1][2]] = r7[cls[1][3]] = 3
    res = {5: r5, 7: r7}
    if opt == "25":
        res = {25: [r + 5 * rnd.randrange(2) for r in r5], 7: r7}
    if opt in ("11", "13"):
        q = int(opt)
        perm = list(range(22)); rnd.shuffle(perm)
        big = 22 - (q - 1)
        rq = [0] * 22
        for t, j in enumerate(perm[big:]): rq[j] = t + 1
        res[q] = rq
    return "(12, 4, 2, 2, 2), Fact T'' placed (the twelve and the pairs as (2^7) at 7), option %s" % opt, res, None

'''
src = src.replace("def new_bases(rnd):", add + "def new_bases(rnd):")
src = src.replace("                out.append((name + \", 17 option \" + opt, res3, eta))\n    return out",
                  "                out.append((name + \", 17 option \" + opt, res3, eta))\n    for opt in (\"plain\", \"half\", \"25\", \"11\", \"13\"):\n        out.append(tpp_base(rnd, opt))\n    return out")
assert "tpp_base(rnd, opt))" in src
open("fam3.py", "w").write(src)
