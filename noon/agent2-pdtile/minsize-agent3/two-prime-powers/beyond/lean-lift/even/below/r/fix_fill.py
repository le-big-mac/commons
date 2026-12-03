# small corrections to fill_r.py before its first run (attributions that I had not looked up; one dead line)
s = open('fill_r.py', encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]
    s = s.replace(old, new)
rep("must(o23, q_o21[3], 'O23 fifth rule') if False else None\n", "")
rep("""In the largest designed case, (11,9,3), |S′| = 232 where the bound is 1940, and in (9,7,5) 56148 bad signings with a sum other than ±3 where the rule for os allows 369882 (`count-big.out`, `count-plantedD-21-23.out`).""",
    """Among the multisets of 20 to 23 elements the largest ratios are |S′| = 232 of 1940 (`count-big.out`) and, for the rule for os in a row of three odd classes, 56148 of 369882 (`count-plantedD-21-23.out`); I did not look up which first splits these are.""")
rep("""Rows of three classes of one parity with such a signing need 21 elements or more on these moduli (the sums differ by multiples of 10):""",
    """In these families a row of three classes of one parity with such a signing needs 21 elements or more (the class sums differ by multiples of 10 or 14; my arithmetic, not a search):""")
rep("""O23 has the same five rules with the same proofs (read), and T21""", """O23 has the same five rules (read; its fifth is "other than (17,3,3)", with an argument of its own for that row), and T21""")
rep("""from fifteen on these are the numbers""", """for fifteen to twenty-one these are the numbers""")
open('fill_r.py', 'w', encoding='utf-8').write(s)
print('ok')
