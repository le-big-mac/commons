def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:70], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part3.tpl', "| `t_iii.py`, `t_pairs.py` | 2 met; 8, 2, 12 met |", "| `t_iii.py`, `t_pairs.py` | |O(Y)| = 2 met; 8 and 2 met (named trees); 12 not recorded |")
rep('part3.tpl', "34 and 2 met, 136 bounded (128) |", "34 and 2 met; |N′(A′)|: 128 on the named multisets, not recorded in the runs |")
print('fixed')
