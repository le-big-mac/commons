# one more stretch of part 0 brought up to date after the second looks (the second footing of Lemma B+); asserted to stand once
s = open('part0.md').read()
old = "**Lemma B⁺** (the second's): |S′| ≤ 724, given a sentence of T14's proof of Lemma N14: 34408 on the first road."
new = "**Lemma B⁺** (the second's): |S′| ≤ 724, given a sentence of T14's proof of Lemma N14 or, after the second looks, two statements of T14 in its place (the first referee's footing): 34408 on the first road."
assert s.count(old) == 1; open('part0.md', 'w').write(s.replace(old, new)); print('part 0: the sentence on Lemma B+ brought up to date')
