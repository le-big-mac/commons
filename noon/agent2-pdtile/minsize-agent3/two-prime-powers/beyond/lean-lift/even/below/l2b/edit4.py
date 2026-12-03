# edit4.py -- adds test 8 (fprime_test.py) to the source text and its outputs to asm.py (each replacement must match once)
p = 'result.src.md'
s = open(p).read()
R = [
 ('the case (f′)2b beyond single rows (it needs z ≥ 101 and m ≥ 20z; the grid at 3800 has the row (3599,101,100) of that case; how many such rows the grids have I did not count).',
  'for the cases of (f′) see test 8.'),
 ('I did not take the difference apart further.\n',
  'I did not take the difference apart further.\n8. **The three cases of (f′), every row** (`fprime_test.py`; `fprime-test.out`, `fprime-test-10000.out`; added after the first assembly of this text): at 602, 1002, 2022, 2402 and 3800 every first split of one even and two odd classes that is not heavy, by the integer program, with its case; at 10000 every such first split with z ≤ m/20 (the cases 2a and 2b). The largest share of a case: (f′)1: 0.065589, 0.072638, 0.086436, 0.084951, 0.080926 (estimate 0.150417); (f′)2a: 0.068351, 0.074401, 0.087553, 0.092009, 0.106142, and 0.149699 at 10000 (estimate 0.239028); (f′)2b (from 2020 on): 0.048590 (the one row of 2022), 0.048401, 0.051776, and 0.053941 at 10000 (estimate 0.244136). The numbers of rows of each case at 602, 1002, 2402 are those of `cover_check.out`. So the estimate with the least room, (f′)2b, stands far above its rows where I formed them: the integer rows there take the other terms of (R6) and (R6″), which my estimate leaves out. *Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart).\n'),
 ('every row of every size from 603 to 800 and of 1000, 1001, 1400, 1401, 2000, 2001, and rows on a grid at 3800, 3801, 10000, 10001 by the integer program;',
  'every row of every size from 603 to 800 and of 1000, 1001, 1400, 1401, 2000, 2001, and rows on a grid at 3800, 3801, 10000, 10001 by the integer program; every row of the three cases of (f′) at five sizes up to 3800, and those with z ≤ m/20 at 10000, each below the estimate of its case;'),
 ('`far-grid-3800.out`, `far-grid-10000.out`, `p2-test-far.out`,', '`far-grid-3800.out`, `far-grid-10000.out`, `fprime-test.out`, `fprime-test-10000.out`, `p2-test-far.out`,'),
 ('`far_rows.py`, `room.py`,', '`far_rows.py`, `fprime_test.py`, `room.py`,'),
 ('`edit1.py`, `edit2.py`, `edit3.py`,', '`edit1.py`, `edit2.py`, `edit3.py`, `edit4.py`,'),
 ('the largest such row that I formed is 0.149699, at 10000)', 'the largest such row that I formed is 0.149699, at 10000, and the largest of the case (f′)2b itself 0.053941)'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
q = 'asm.py'
t = open(q).read()
a = "('far-grid-10000.out', 'no row above its bound'),"
assert t.count(a) == 1
t = t.replace(a, a + " ('fprime-test.out', 'no row above the estimate of its case'), ('fprime-test-10000.out', 'no row above the estimate of its case'),")
open(q, 'w').write(t)
print('edited')
