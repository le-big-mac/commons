"""N22: further exact replacements in the part files (each old string must stand exactly once; a replacement already made is skipped)."""
def rep(fn, pairs):
    s = open(fn).read()
    for a, b in pairs:
        if s.count(b) == 1 and (s.count(a) == 0 or a in b): continue
        assert s.count(a) == 1, (fn, a[:60], s.count(a))
        s = s.replace(a, b)
    open(fn, 'w').write(s)
rep('part2b.md', [
 ("The R other elements lie in groups that are not full, or, for R = 7, they may be a second full group (1^7) (one sign: 2 patterns; for R = 8 a second full group is (2,1^6): none, or (1^7) with one element left alone: none). In a group that is not full",
  "The R other elements lie in groups that are not full (a further full group would have a single element, which is the case before, or fourteen elements). In a group that is not full"),
])
print('replacements of edit_parts2 made')
rep('part2b.md', [
 ("@@   the least number of single elements among these@@", "@@   the least number of single elements among these: 7@@"),
 ("@@   the least number of single elements among these:@@", "@@   the least number of single elements among these: 10@@"),
])
print('placeholders made unique')
rep('part1.md', [
 ("Remark D applies, and |N′(D)| ≤ 3898. The numbers for the single primes",
  "Remark D applies, and |N′(D)| ≤ 3898. If B has the single structure at 7 as well (structure ((17,1^6); 0)), D has the classes (16,1^6) or (17,1^5) modulo that power of 7, in one class modulo the power below; a class of one element excludes every higher level of 7 (a group of one element is not flat), so N_7(D) is empty for (17,1^5) and has at most 3432 signings for (16,1^6) (the table's number for ((16,1^6); 0); it is met, part 3, C1b): then |N′(D)| ≤ 3432 + 330 + 92 + 8 + 2 = 3864. The numbers for the single primes"),
])
print('reading aid extended')
