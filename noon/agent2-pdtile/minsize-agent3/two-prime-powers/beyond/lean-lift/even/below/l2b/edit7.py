# edit7.py -- the source text, asm.py and claims.py after the finer form of (f')2b (each replacement must match once)
def sub(path, R):
    s = open(path).read()
    for a, b in R:
        assert s.count(a) == 1, (path, a[:70], s.count(a))
        s = s.replace(a, b)
    open(path, 'w').write(s)

sub('claims.py', [
 ("print('(1 + 0.2442)*sqrt(2/pi) < %s' % dec(Fr(12442, 10000) * sqrt_up(2 / PI), 5))",
  "print('(1 + 0.2392)*sqrt(2/pi) < %s' % dec(Fr(12392, 10000) * sqrt_up(2 / PI), 5))"),
])
sub('asm.py', [
 ("('d-p1-circ-nu022145.out', 'rows that fail: 0')", "('d-p1-circ-nu026791.out', 'rows that fail: 0')"),
 ("('d-p1-circ-U2442.out', 'rows that fail: 0')", "('d-p1-circ-U2392.out', 'rows that fail: 0')"),
])
sub('result.src.md', [
 ('Its least room is 0.005865, the least of the whole proof.', 'Its least room is 0.010973 (the case (f′)2a).'),
 ('even sizes: 0.005865 (the hand estimate (f′)2b for the rows of one even and two odd classes that are not heavy; the largest such row that I formed is 0.149699, at 10000, and the largest of the case (f′)2b itself 0.053941); among the heavy rows 0.010510 (the family (11,11) at 602, bound 0.239490; its limit is 0.235889, rounded up);',
  'even sizes: 0.010510, the heavy family of one large even class and two classes of eleven elements, at 602 (bound 0.239490; its limit is 0.235889, rounded up); next 0.010973, the hand estimate (f′)2a for rows of one even and two odd classes that are not heavy (the largest such row that I formed is 0.149699, at 10000);'),
 ('the proof closes with ν up to 0.022145 (the heavy families alone: 0.026791), with 6.95 in the place of the 0.85 of Lemma Uo, and with Ū down to 0.2442;',
  'the proof closes with ν up to 0.026791, with 6.95 in the place of the 0.85 of Lemma Uo, and with Ū down to 0.2392;'),
 ('so m ≥ 2020. II ≤ ū(m−z)·R(m, z) with ū(m − z) ≤ ū(1919) and R(m, z)² < 20/19. III: Π = c_x·c_z·R(m, x+z) with c_x ≤ 1/2, c_z ≤ c_101 = c_102 < √(2/(102π)) ((1a), (2b)), and R(m, x+z)² ≤ (m+1)/(m − x − z) < (10/9)·(2021/2020) (x + z < 2z ≤ m/10).',
  'so m ≥ 2020. II ≤ (R6″) ≤ NU(x+z)·M(y) + NP(y+z)·2^x. First term: x + z is odd and at least 201: at most ū(201)·c_(x+z)·c_y/c_m < ū(201)·√(2(m+1)/(π·(x+z)·y)) ((4)), and (x+z)·y ≥ 201·(m − 201) (201 ≤ x + z < m/10), so it is below ū(201)·√(2·2021/(π·201·1819)) (falling in m). Second term: ν̄·R(m, x)·Z(m) as in (f′)1, with R(m, x)² ≤ m/(m − x) < 20/19 (x < z ≤ m/20). III: Π = c_x·c_z·R(m, x+z) with c_x ≤ 1/2, c_z ≤ c_101 = c_102 < √(2/(102π)) ((1a), (2b)), and R(m, x+z)² ≤ (m+1)/(m − x − z) < (10/9)·(2021/2020) (x + z < 2z ≤ m/10). (A first form of this case took II ≤ ū(m−z)·R(m, z) from (R6), as in 2a; it holds too, with 0.244136 in the place of 0.076865: the line of information in `p3-circ.out`.)'),
 ('one even and two odd 0.068378 (0.244136);', 'one even and two odd 0.068378 (0.239028, the estimate of its case (f′)2a);'),
 ('and 0.053941 at 10000 (estimate 0.244136).', 'and 0.053941 at 10000 (estimate 0.076865).'),
 ('So the estimate with the least room, (f′)2b, stands far above its rows where I formed them: the integer rows there take the other terms of (R6) and (R6″), which my estimate leaves out.',
  'This test led to the finer form of (f′)2b: its rows were far below the first estimate 0.244136, because the integer rows take (R6″), which the first form left out; the form of 3.3 takes it, and the test was run again with it.'),
 ('ν = 0.022145 (`d-p1-circ-nu022145.out`), 6.95 for 0.85 (`d-p1-circ-uB695.out`), Ū = 0.2442 (`d-p1-circ-U2442.out`). So: **ν would have to grow from 0.016281 to above 0.022145 for this proof to fail** (and above 0.026791 for the heavy families at 602 to fail; the difference is the room of my hand estimate (f′)); **the 0.85 of Lemma Uo to above 6.95**; and the constant 0.190110 itself enters with the weight R(m, z) ≥ 1, so it has a little less than the room of the tightest row (0.005865; 0.010510 for the heavy families); **Ū may be taken down to 0.2442** with W̄, V̄ as they are (then β(m) < 0.99273/√m: `claims.out`); a smaller Ū needs a finer (f′).',
  'ν = 0.026791 (`d-p1-circ-nu026791.out`), 6.95 for 0.85 (`d-p1-circ-uB695.out`), Ū = 0.2392 (`d-p1-circ-U2392.out`). So: **ν would have to grow from 0.016281 to above 0.026791 for this proof to fail** (the heavy families at 602 fail first); **the 0.85 of Lemma Uo to above 6.95** (the estimate (f′)2a fails first, the heavy families at 7.01); and the constant 0.190110 itself enters with the weight R(m, z) ≥ 1, so it has a little less than the room of the tightest row, 0.010510; **Ū may be taken down to 0.2392** with W̄, V̄ as they are (then β(m) < 0.98874/√m: `claims.out`); below that the heavy families fail at 602 with A alone.'),
 ('the estimates (f′)2a, (f′)2b give 0.234401 and 0.239509. The statement would be the same with the room 0.0105 in the place of 0.0059.',
  'the estimates (f′)2a, (f′)2b give 0.234401 and 0.067491. The statement would be the same, with the least room 0.015137 in the place of 0.010510.'),
 ('and the estimates (f′)2a, (f′)2b fail (0.255624, 0.260747)', 'and the estimate (f′)2a fails (0.255624)'),
 ('and a finer (f′). I did not try.', 'and a finer (f′)2a. I did not try.'),
 ('**0.244136** ((f′)2b); 0.239028 ((f′)2a); 0.150417 ((f′)1) |', '0.239028 ((f′)2a); 0.150417 ((f′)1); 0.076865 ((f′)2b) |'),
 ('So the least room is 0.005865 of Z(m) for the even sizes (an estimate by hand; the rows that it covers were at most 0.149699 where I formed them, and tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22, by the planner\'s remark on I9, which I did not prove), 0.044941 of M(m) for b and 0.038687 of M(m) for os.',
  'So the least room is 0.010510 of Z(m) for the even sizes (the family (11,11) at 602), next 0.010973 (the estimate (f′)2a by hand; the rows that it covers were at most 0.149699 where I formed them, and tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22, by the planner\'s remark on I9, which I did not prove); 0.044941 of M(m) for b and 0.038687 of M(m) for os.'),
 ('is used for z > m/20, its first, ū·R(m, z), for z ≤ m/20.',
  'is used for z > m/20, its first, ū·R(m, z), for z ≤ m/20 when z is a smallest class; when the even class is the smallest, the other half of (R6″), NU(x+z)·M(y) + NP(y+z)·2^x, which the plan does not name.'),
 ('1. **(f′)2a and (f′)2b** (room 0.010973 and 0.005865): the case split', '1. **(f′)2a** (room 0.010973) **and (f′)2b** (room 0.173136; its form with (R6″) was written after the first assembly of this text): the case split'),
 ('A first estimate of (O4′) without the split at m/4 came to 0.5525 by hand, above 11/20.',
  'A first estimate of (O4′) without the split at m/4 came to 0.5525 by hand, above 11/20. The first form of (f′)2b (II by (R6), as in 2a) held with a room of 0.005865 only; test 8 showed its rows far below it, and the form with (R6″) took its place (room 0.173136). After that `room.py`, the estimates with other constants, the runs of (P1) at the end values and test 8 were made again (`runall3.sh`); the outputs of (P1) at the first end values (ν = 0.022145, Ū = 0.2442) were removed.'),
 ('`edit1.py`, `edit2.py`, `edit3.py`, `edit4.py`, `runall1.sh`, `runall2.sh`,', '`edit1.py` to `edit7.py`, `runall1.sh`, `runall2.sh`, `runall3.sh`,'),
 ('equal to within 10⁻⁶ in seven of the eleven kinds', 'equal to within 0.000001 in seven of the eleven kinds'),
])
print('edited')
