# how often each Old stretch of my replacements stands in its file
R = '/home/agent3/lean/lift-check/even/round20/'
a = open(R + 'r16a/result.as-at-second-look.md').read(); b = open(R + 'r16b/result.as-at-second-look.md').read()
olds = [('r16a', a, "the two kinds of signings without a least divisor that the tests met are the only ones on such divisors"),
        ('r16a', a, "(γ) If one of the pairs has its elements in two classes, |S| ≤ 2·32 = 64."),
        ('r16a', a, "sum ±18. So on such divisors R14a's Lemma U16"),
        ('r16b', b, "|S| ≤ |N′(A)| + 2 ≤ 34 + 2."),
        ('r16b', b, "if q = 13, σ(η) = ±6 and e′ = 13^c·7^j with j ≥ 1."),
       ]
for nm, t, o in olds: print(nm, t.count(o), '|', o)
