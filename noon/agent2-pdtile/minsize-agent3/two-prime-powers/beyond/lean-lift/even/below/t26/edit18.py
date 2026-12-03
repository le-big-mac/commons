# edit18.py : one clause of the tracing (run once)
p = 'text26.src.md'
s = open(p, encoding='utf-8').read()
a = "(T18's Lemma N18 (a), T19's Lemma B19), which are among the eight;"
b = "(T18's Lemma N18 (a), T19's Lemma B19), which are among the eight; and T23's Lemma B23 names \"Lemma C18\", by the referee's report a lemma of T19 with no value in its \"Given\" (I did not open it);"
assert s.count(a) == 1
s = s.replace(a, b).replace("`edit16.py`, `edit17.py`,", "`edit16.py` to `edit18.py`,")
open(p, 'w', encoding='utf-8').write(s)
print('edited')
