"""one-off (run after fix_parts5.py): two wordings; the number of ((2^7); 10) in part 7 comes from tab24 by the assembling program"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('part2b.md', [
 ("and they have sum 0 for R ≤ 8 (subclasses of 2, 4, 6, 8 elements; 5 + 3 and 7 + 1 are impossible) and for R = 10 except in at most 2 patterns",
  "and they have sum 0 for R = 0, 2, 4, 6, 8 (subclasses of 2, 4, 6, 8 elements; 5 + 3 and 7 + 1 are impossible) and for R = 10 except in at most 2 patterns"),
])
rep('part4.md', [
 ("(33020: it did not leave out the signings of sum 0 when ten elements lie outside the group); corrected before any statement used it (`fix_tab1.py`: for R = 10 the others have sum 0 except in at most 2 patterns); the number is 764 now.",
  "(33020 in the first output, which the corrected run overwrote: it did not leave out the signings of sum 0 when ten elements lie outside the group); corrected before any statement used it (`fix_tab1.py`: for R = 10 the others have sum 0 except in at most 2 patterns); the number is @@NS7A@@ now."),
])
rep('assemble24.py', [
 ("    if key == 'START':", "    if key == 'NS7A':\n        import tab24; return str(tab24.NS7[((2,) * 7, 10)])\n    if key == 'START':"),
])
print('ok')
