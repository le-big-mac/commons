a = open('assemble.py').read()
old = "text = p0 + p1 + t1 + '\\n' + p2 + t2 + '\\n' + p3 + '\\n' + p4\n"
assert a.count(old) == 1
new = old + """text = rep(text, "As in (3) above: the single elements have", "As in step (3) of the proof of Lemma 4: the single elements have")
text = text.replace('Theorem 9', 'Theorem 5')
text = rep(text, "**Ten elements, Theorem 5** (`test10b.py`; asserted", "**Ten elements, Theorem 5** (`test10b.py`, where it is still called Theorem 9; asserted")
"""
a = a.replace(old, new)
open('assemble.py', 'w').write(a); print('ok')
