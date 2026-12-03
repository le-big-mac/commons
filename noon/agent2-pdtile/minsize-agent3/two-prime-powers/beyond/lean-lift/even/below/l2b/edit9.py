# edit9.py -- one sentence of the slips made exact (each replacement must match once)
p = 'result.src.md'
s = open(p).read()
R = [
 ('with the same numbers as before; the test run on 603 to 800 was made before that change and was not repeated.',
  'with the same numbers as before (`p3consts.py` was changed once more, for the finer (f′)2b, by `edit5.py`, and every run of it was made again); the test run on 603 to 800 was made before the change of `p1run.py` and was not repeated.'),
 ('`edit1.py` to `edit8.py`,', '`edit1.py` to `edit9.py`,'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('edited')
