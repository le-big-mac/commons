# edit8.py -- two sentences of part 7 made exact (each replacement must match once)
p = 'result.src.md'
s = open(p).read()
R = [
 ('(the largest 0.256019, (11,11)), and their limit ν + 0.190110 + pp(11,11) + β_11²·Ū is above 1/4.',
  '(the largest 0.256019, (11,11)), and the limit of that family, ν + 0.190110 + pp(11,11) + β_11²·Ū, is above 1/4 (0.235889 − 0.016281 + 0.03281 by `claims.out`).'),
 ('- **Not given:** any bound below (5/4)·c_m;', '- **Not given:** any bound for β(m) below what the least Ū of the bisection gives;'),
 ('`edit1.py` to `edit7.py`,', '`edit1.py` to `edit8.py`,'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('edited')
