# replacements in plan-below.md after holding its numbers against the outputs (each must match exactly once)
p = open('plan-below.md').read()
reps = [
 ("for odd m 0.24·M(m) at 25, 0.20 at 80 (the exact number at 23 is 0.178)",
  "for odd m 0.24·M(m) at 25, 0.20 at 79 (the exact number at 23 is 0.178)"),
 ("(`chk_p3.out`; ratio about 1.4 for odd r, about 10 for even r)",
  "(`chk_p3.out`; the bound is 1.0 to 1.5 times the exact number for odd r, 9 to 14 times for even r from 10 on)"),
 ("0.0046355·2^r is 2.2 to 2.5 times NP(r) for r = 10, …, 24.",
  "0.0046355·2^r is 2.2 to 2.6 times NP(r) for r = 10, …, 24."),
 ("With the odd rules the odd sizes stand at 0.59 to 0.63 (the exact value at 23 is 0.5415) and no row with an odd class is the largest.",
  "With the odd rules the odd sizes from 25 to 199 stand at 0.58 to 0.60 in the best justified run (the exact value at 23 is 0.5415), and at no even size of that run is a row with an odd class the largest."),
 ("and the largest fixed points are (2,2): 1/6 + 2ν, and (6,6), (10,10) close to it (`fixpts2.out`: 0.1899 at ν = 0.0116, 0.2167 at 0.025, 0.2508 at 0.04, room 0.2533).",
  "and the largest fixed point is that of (2,2), 1/6 + 2ν, for the smaller constants (0.1899 at ν = 0.0116, 0.2167 at 0.025) and that of (10,10) at ν = 0.04 (0.2508, where (2,2) has 0.2467); the room is 0.2533 (`fixpts2.out`; (6,6) is close behind in each)."),
 ("0.0034766 is 0.009271·c_3, so by the joining above",
  "0.0034766 is 0.009271·c_3 cut after seven places (it is above 0.375·0.0092702, the number before rounding that the combination text gives for Theorem V (a)), so by the joining above"),
 ("m = 26 needs of 4 nothing and of 5 only NU(25): 0.8.",
  "m = 26 needs of 4 nothing and of 5 only NU(25) (my os(23) enters its row (23,3) only, which closes with the trivial os(23) as well: 2·947100 + 311083 against 2760319): 0.8."),
 ("the table lines of section 42 of the note.",
  "the table lines of section 42 of the note and the note's section headings (for what sections 46 and 47 say)."),
]
for old, new in reps:
    assert p.count(old) == 1, old
    p = p.replace(old, new)
open('plan-below.md', 'w').write(p)
print("replacements made:", len(reps))
