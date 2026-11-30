p = 'part3.md'; s = open(p).read()
old = "@@OUT:test_n20-2.short:400@@\n"
new = """@@OUT:test_n20-2.short:400@@

A third run, with one assertion added to the program after the two runs above (A9: of the signings of A2, those bad at some d with largest prime 11 and at no power of 7 number at most 20; those with largest prime 13 and at no d with a smaller largest prime at most 6; not both kinds in one multiset; and if there is one of them, no signing outside F_0 is bad at a power of 7), on the families `eleven`, `thirteen`, `seven`, `heavy`, `pairs`:

@@OUT:test_n20-3.short:400@@
"""
assert old in s; s = s.replace(old, new)
old = "NOT tested: N_19(B) = ∅ and the kinds 11 and 13 of (a) as separate counts (no modulus with 19; (a) is asserted only as a whole, A2); the statement \"the kinds 11 and 13 exclude the powers of 7\" is asserted only through A2."
new = "NOT tested: N_19(B) = ∅ (no modulus with 19). The kinds 11 and 13 of (a) and what they exclude are asserted in the third run only (A9); whether 20 and 6 are met stands in its lines \"kind 11 of (a)\" and \"kind 13 of (a)\"."
assert old in s; s = s.replace(old, new); open(p, 'w').write(s)
p = 'part7.md'; s = open(p).read()
old = "- Not tested: N_19 = ∅ (no modulus with 19); the kinds 11 and 13 of Lemma N20 (a) as separate counts; the 306 of Lemma C20 (7)."
new = "- Not tested: N_19 = ∅ (no modulus with 19); the 306 of Lemma C20 (7) by itself; the kinds 11 and 13 of Lemma N20 (a) only in one short run."
assert old in s; open(p, 'w').write(s.replace(old, new)); print('parts 3 and 7 edited')
p = 'assemble.py'; s = open(p).read()
old = "text = ''\n"
new = "import os\nSUB['NOW'] = os.environ['NOWUTC']\ntext = ''\n"
assert old in s; open(p, 'w').write(s.replace(old, new)); print('assemble.py takes the time from the shell')
