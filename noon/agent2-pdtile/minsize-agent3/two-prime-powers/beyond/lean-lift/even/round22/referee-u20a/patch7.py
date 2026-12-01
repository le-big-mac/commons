s = open("chk20.py").read()
old = "        # referee's Lemma Y2: bad at 5^k t and 5^k' t (k < k') implies bad at t\n"
new = '''        # referee's E6: never bad at 7^l 5^k and at q^. 5^k' (q = 11, 13) with k != k' (top levels live)
        K7 = {vp(e, 5) for e in Dl if vp(e, 5) >= 1 and toplive(e) and l1 and e // 5**vp(e, 5) == 7**l1}
        Kq = {vp(e, 5) for e in Dl if vp(e, 5) >= 1 and toplive(e) and ((a11 and e // 5**vp(e, 5) == 11**a11) or (c13 and e // 5**vp(e, 5) == 13**c13))}
        if any(k != k2 for k in K7 for k2 in Kq): bad("E6 (referee): bad at 7^l 5^k and q 5^k' with k != k'", idx, Dl)
'''
assert old in s; s = s.replace(old, new + old)
open("chk20.py", "w").write(s)
