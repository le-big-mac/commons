"""R16a, third sitting: Corollary R20-T held against the FINAL table text.  ASSERTED: each stretch of T20 that the corollary's "Given"
quotes stands in round20/t20/result.final.md word for word, exactly once (the bold marks ** of that text aside), and stands in my
result.md (so that what is checked is what is quoted); the quotations on Remarks R1 and R2 that the corollary now carries stand in
that final text; the arithmetic of the parenthesis (34168, 34234)."""
import hashlib
T = open('/home/agent3/lean/lift-check/even/round20/t20/result.final.md').read()
assert hashlib.sha256(T.encode()).hexdigest() == '4f80d7191d8aa93b6986b28d2ebda057940a27ef72986abc8a9f7439992c0956'
Tn = T.replace('**', '')
R = open('result.md').read()
Q = {
 'Lemma N20 (b), opening': "(b) if |N_5(B) \\ F_0(B)| > 1024, so that B is one full group at a level i of 5 with one of the seven heavy lists of sizes, then",
 'Lemma N20 (b), the seven numbers': "|N′(B)| is at most 2050 + 128 = 2178, 1920 + 128 = 2048, 1800 + 128 = 1928, 1792 + 128 = 1920, 1680 + 128 = 1808 for (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), at most 1680 + 128 + 96 = 1904 for (10,4,2,2,2) and at most 1584 + 128 + 128 + 2 = 1842 for (12,2,2,2,2).",
 'Lemma N20 (c)': "(c) otherwise |N′(B)| ≤ 1024 + 932 + 92 + 26 + 2 = 2076 (Lemma C20; crude)",
 'Lemma C20 (5), the clause': "More than 1024 only if the lowest level i that has a signing outside F_0(B) bad at 5^i is one full group that is all of B, with sizes",
}
for name, q in Q.items():
    assert Tn.count(q) == 1, (name, Tn.count(q)); assert R.count(q) == 1, ('not quoted so in result.md', name, R.count(q))
    print('stands word for word, once, in T20 final and in the "Given" of Corollary R20-T: %s' % name)
i = Tn.index(Q['Lemma C20 (5), the clause']) + len(Q['Lemma C20 (5), the clause'])
assert Tn[i:i + 110].startswith(' (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2) or (12,2,2,2,2)'), Tn[i:i + 110]
print('the clause of Lemma C20 (5) goes on with the seven lists (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), (10,4,2,2,2) or (12,2,2,2,2)')
for q in ('Remark R1: holds as written.', "Not met: 1906. My largest |N′| outside the heavy groups is 924; the author's is 1152.", 'Remark R2: holds as written.', 'has |N′(B)| ≤ 1906', 'then |N′(B)| ≤ 1840, and 1840 occurs'):
    assert Tn.count(q) >= 1, q; print('stands in T20 final (%d times): %s' % (Tn.count(q), q))
assert 32328 + 1840 == 34168 and 32328 + 1906 == 34234
print('34168 = 32328 + 1840 ; 34234 = 32328 + 1906')
print('all assertions passed')
