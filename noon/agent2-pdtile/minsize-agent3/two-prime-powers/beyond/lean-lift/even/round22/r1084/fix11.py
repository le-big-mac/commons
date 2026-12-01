"""R1084: a wrong sentence of part 6 corrected (the Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part6.md', "It needs every number of Lemma A108 as it stands: one more signing η with 2 more partners would not break it, 10 more pairs would (6·10 = 60 > 8). The theorem proper has 344, that is 57 pairs.", "It needs every number of Lemma A108 as it stands: one more pair would not break it (6 ≤ 8), two more pairs would (12 > 8). The theorem proper has 344, that is 57 pairs.")
print('part 6 corrected')
rep('part2.md', "A signing with one sign s on each pair and three signs s in the class of four has three class sums 2s,", "A signing with the sign s on both elements of each pair and three signs s, one sign −s, in the class of four has three class sums 2s,")
print('proof of Remark W reworded')
