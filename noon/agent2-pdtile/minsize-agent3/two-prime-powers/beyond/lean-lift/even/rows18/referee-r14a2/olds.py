# olds.py -- second look: every Old stretch of the referee's replacements must stand exactly once in the frozen text.
t = open('/home/agent3/lean/lift-check/even/rows18/r14a/result.as-at-second-look.md').read()
olds = [
    "by Lemmas I and W alone",
    "drawn by the third referee (its change 3, last item) and the second (its change 7)",
    "- **Corollary B** (the third and the second referee's):",
    "(so 27 divides its modulus, and with Remark R″ (c) 945 = 27·5·7 does; whether 81 must divide it I did not decide)",
    "Every multiset of the row without that 3-tree has at most max(8966, 8942).",
    "*Given: Lemma T, Lemma G (i), (8.4).*",
    "I did not check that table or those lemmas.*",
]
for o in olds:
    print(t.count(o), '|', o)
