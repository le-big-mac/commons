# edit2.py -- corrections of the source text after claims.py (each replacement must match once)
p = 'result.src.md'
s = open(p).read()
R = [
 ('(without it the row (m − 4, 3, 1) is above 0.57)', '(without it the row (597,3,1) of 601 is 0.573902; with it its number of (O6) is 0.197651: `claims.out`)'),
 ('*(G2) T200\'s Theorem T200 (I°), (a) and (b), with its "Given" (1), (2), (3°), (4): for every r ≤ 200 the numbers b_r, os_r, NP_r, NU_r of part 1 are bounds for every multiset of r elements (file `numbers-200-circ.tsv`, sha256 `@@SHA@@`).*',
  '*(G2) T200\'s Theorem T200 (I°), (a) and (b), with all that it is given, so that for every r ≤ 200 the numbers b_r, os_r, NP_r, NU_r of part 1 are bounds for every multiset of r elements: b_r for 18 ≤ r ≤ 200 and os_r for 15 ≤ r ≤ 199 by its (a), (b); NP_r for 26 ≤ r ≤ 200 by its "Given" (3°) (sa\'s Theorem B (b)); NU_r for the odd r from 25 to 199 by R\'s Statement 3; all numbers below these by its "Given" (4) (the numbers of T24\'s "Given"). File `numbers-200-circ.tsv`, sha256 `@@SHA@@`, the hash that T200\'s text prints.*'),
 ('and L1\'s Statements 1 (a), (c), (d), 2 (b), (c), 3 (b), (c), 4.*', 'and L1\'s Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4.*'),
 ('its limit is about 0.23589)', 'its limit is 0.235889, rounded up)'),
 ('about 0.23589 by hand; at 100000 the program has 0.235910.', '0.235889 rounded up (`claims.out`); at 100000 the family function is 0.235910.'),
 ('my integer row there with ν̄ = 0.016281 is 0.212143, and 0.212143 + (0.02 − 0.016281)·(1 + c_2·R(602, 2)) is 0.21772 (by hand; c_2 = 1/2).',
  'my integer row there is 0.212143 with ν̄ = 0.016281 and 0.217724 with ν = 0.02 (`claims.out`; 0.217725 rounded up).'),
 ('(then β(m) < 0.9928/√m, by hand: (1.2442)·√(2/π))', '(then β(m) < 0.99273/√m: `claims.out`)'),
 ('G(602, 202) and G(601, 201) are decided by 2m²/9 (the row of three equal classes), by a margin of 0.3 per cent.',
  'each G is decided by 2m²/9 (three equal classes), and the other term of the minimum is within half a per cent of it (`claims.out`).'),
 ('(5/4)·√(2/π) < 0.99736 (`p3-circ.out`, last line but one). ∎', '(5/4)·√(2/π) < 0.99736 (`p3-circ.out`, last line but one; `claims.out`). ∎'),
 ('`cover_check.py`, `p2mono.py`, `far_rows.py`, `room.py`, `edit1.py`,', '`cover_check.py`, `p2mono.py`, `far_rows.py`, `room.py`, `claims.py`, `edit1.py`, `edit2.py`,'),
 ('Outputs of the proof: `p1-circ-201-602.out`, `p2-circ-601-602.out`, `p3-circ.out`, `cover_check.out`.', 'Outputs of the proof: `p1-circ-201-602.out`, `p2-circ-601-602.out`, `p3-circ.out`, `cover_check.out`; side numbers of the text: `claims.out`.'),
 ('the case (f′)2b (it needs z ≥ 101 and m ≥ 20z; the grid at 3800 and 10000 has such rows, I did not count them apart).', 'the case (f′)2b beyond single rows (it needs z ≥ 101 and m ≥ 20z; the grid at 3800 has the row (3599,101,100) of that case; how many such rows the grids have I did not count).'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('edited', len(R))
