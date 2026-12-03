# two head sentences that say which proof of which text each proof follows (asked by the brief)
d = open('result.draft.md', encoding='utf-8').read()
def rep(text, old, new):
    assert text.count(old) == 1, old[:70]
    return text.replace(old, new)
d = rep(d, "**Proof of Statement 1.** (D1) is (P4)", "**Proof of Statement 1.** (For (D1), (D2): the step (c) of T24's proof of Lemma L996, for any pair of classes and any parities; for (D3): T24's proof of (R4) and (R4′). What changes: nothing in the steps; the sizes need not be even.) (D1) is (P4)")
d = rep(d, "**Proof of Statement 3.** (i) Let ε ∈ N(B)", "**Proof of Statement 3.** (R3's proof of its Theorem 1, with only the divisors prime to 3. What changes: its first step, \"a bad signing is bad at 1 or at a fully live d > 1\", must give a d prime to 3, which is (i); \"bad at 1\" does not occur for odd m; the rest is its proof.) (i) Let ε ∈ N(B)")
open('result.draft.md', 'w', encoding='utf-8').write(d)
f = open('fill_r.py', encoding='utf-8').read()
f = rep(f, "`edit_last.py`, `edit_last2.py`,", "`edit_last.py`, `edit_last2.py`, `edit_last3.py`,")
open('fill_r.py', 'w', encoding='utf-8').write(f)
print('edited')
