s = open('rowtest.py', encoding='utf-8').read()
old1 = "        a = rng.choice([l for l in labs if size[l] == 4]); pl = [a, a]; ppl = [a, a]\n"
new1 = "        cand = [l for l in labs if size[l] == 4]\n        if not cand:\n            return None\n        a = rng.choice(cand); pl = [a, a]; ppl = [a, a]\n"
old2 = "        a = rng.choice([l for l in labs if size[l] >= 6]); pl = [a, a]; ppl = [a, a]\n"
new2 = "        cand = [l for l in labs if size[l] >= 6]\n        if not cand:\n            return None\n        a = rng.choice(cand); pl = [a, a]; ppl = [a, a]\n"
assert s.count(old1) == 1 and s.count(old2) == 1
s = s.replace(old1, new1).replace(old2, new2)
# the referee's own claim (E): under (6,6,4,4,2) with P + P' a class of four, Z(C) <= 8432 and Y by row
old3 = "                mx('Z(C) under H22 (b)', Z)\n"
new3 = ("                mx('Z(C) under H22 (b)', Z)\n"
        "                check('MINE (E1) Z(C) <= 8432, X_W <= 8432, BAD <= 130886 under (6,6,4,4,2), class of four', Z <= 8432 and XW <= 8432 and bad <= 130886, info + (XW, Z, bad))\n"
        "                capm = {(6, 6, 6): 0, (8, 6, 4): 24, (10, 4, 4): 22, (14, 2, 2): 32}\n"
        "                if csplit in capm:\n"
        "                    check('MINE (E1) Y by row %s' % (csplit,), Y <= capm[csplit], info + (Y,))\n")
assert s.count(old3) == 1
s = s.replace(old3, new3)
open('rowtest.py', 'w', encoding='utf-8').write(s)
