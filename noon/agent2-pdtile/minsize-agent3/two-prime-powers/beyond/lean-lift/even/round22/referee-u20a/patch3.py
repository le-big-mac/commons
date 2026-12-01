s = open("chk20.py").read()
old = "        # referee's Lemma Y2: bad at 5^k t and 5^k' t (k < k') implies bad at t\n"
new = '''        # referee's E5: sums at 11^a 5^k and at 13^c 5^k (k >= 1, top levels live)
        for e in Dl:
            k5 = vp(e, 5)
            if k5 >= 1 and toplive(e):
                rest = e // 5**k5
                if a11 and rest == 11**a11 and s not in (4, 6, 16): bad("E5 (referee): sum at 11^a 5^k", idx, e, s)
                if c13 and rest == 13**c13 and s not in (8, 18): bad("E5 (referee): sum at 13^c 5^k", idx, e, s)
                if rest % 17 == 0 and s != 12: bad("E5 (referee): sum at 17^c 5^k", idx, e, s)
                STAT["signings bad at q^.*5^k with top levels live, q >= 11 (half count)"] += (rest > 1 and max(p for p, _ in factor(rest)) >= 11)
                STAT["signings bad at 7^l*5^k, k >= 1, with top levels live (half count)"] += (l1 is not None and rest == 7**l1)
'''
assert old in s; s = s.replace(old, new + old)
open("chk20.py", "w").write(s)
