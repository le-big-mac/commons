# edit3.py -- corrections of the source text after my reading of result.md in place (each replacement must match once)
p = 'result.src.md'
s = open(p).read()
R = [
 ('Both are in R\'s Statement 2; T200 found that Remark O7 changes nothing up to 200; here it carries a constant.',
  'Both are in R\'s Statement 2. Of Remark O7 T200 says that without it "no X(m) and no b(r) changes in either statement" (every os(r) does) and that it "is needed nowhere" up to 200; here it carries the constant V̄.'),
 ('  M(m − s)/M(m) = R_s/2^s;  so  Z(m−s) ≤ (R_s/2^s)·M(m) [m − s even], O ≤ Ū·(R_s/2^s), b ≤ (1+Ū)·(R_s/2^s), NP ≤ ν̄·(R_s/2^s), NU ≤ (1+ν̄)·(R_s/2^s) for an even m − s; b = O ≤ W̄·(R_s/2^s), os ≤ V̄·(R_s/2^s), NU ≤ ū_s·(R_s/2^s) for an odd m − s.',
  '  M(m − s) = (R_s/2^s)·M(m). So, in units of M(m), the numbers of 3.0 for a size m − s > 200 are: for an even m − s: Z = R_s/2^s, O ≤ Ū·R_s/2^s, b ≤ (1+Ū)·R_s/2^s, NP ≤ ν̄·R_s/2^s, NU ≤ (1+ν̄)·R_s/2^s; for an odd m − s: M = R_s/2^s, b = O ≤ W̄·R_s/2^s, os ≤ V̄·R_s/2^s, NU ≤ ū_s·R_s/2^s. And 2^(m−s) = (2^(−s)/c_m)·M(m), which rises with m.'),
 ('(it takes U(r)/M(r) itself where I take ū(r), which is larger by about 0.00002 at 3801)',
  '(the differences, 0.00002 and 0.00001, are of the size of ū(r) − U(r)/M(r), which is 0.0000154 at 3801 by the two numbers of L1\'s part 0; which of the two that output takes I did not look up)'),
 ('its rows of one even and two odd classes are smaller than mine at 600 (0.16947 against 0.195068) because its table is the one with sa\'s NP\\*: with T200\'s star file mine is 0.163757 at 602 (`p1-star-201-602.out`).',
  'its largest row of one even and two odd classes at 600 is smaller than mine (0.16947 against 0.195068); with T200\'s star file mine is 0.163757 at 602 (`p1-star-201-602.out`), so the table moves that row by more than the difference; the plan\'s run has another table, ν = 0.02 and u = 1/5 (by the plan\'s text), and I did not take the difference apart further.'),
 ('Statements 1 (a), (c), (d), 2 (b), (c), 3 (b), (c), 4 as quoted in 3.0.', 'Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4 as quoted in 3.0.'),
 ('so it has about the room of the tightest row, 0.0058 (0.0105 for the heavy families);', 'so it has a little less than the room of the tightest row (0.005865; 0.010510 for the heavy families);'),
 ('all runs of the proof were repeated with the final programs by `runall1.sh`, with the same numbers as before.',
  'all runs of the proof were repeated with the final programs by `runall1.sh`, with the same numbers as before; the test run on 603 to 800 was made before that change and was not repeated.'),
 ('nothing of a size above m, and of the size m only NP_m.', 'nothing of a size above m, and of the size m only NP_m; the sizes taken go down to 1 (a class of one element has b = 0; (R5) takes NU of a class and one element, down to NU of two elements).'),
 ('`claims.py`, `edit1.py`, `edit2.py`,', '`claims.py`, `edit1.py`, `edit2.py`, `edit3.py`,'),
]
for a, b in R:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)
open(p, 'w').write(s)
print('edited', len(R))
