"""one-off: assemble24.py cut the table lines in the middle of an entry (an entry holds '; ' itself): the entries are now split
at '; ' between a number and '('; four wordings in part3.md and part4.md"""
def rep(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
rep('assemble24.py', [
 ("items = l.split('; '); k = int(m2.group(1))", "items = re.split(r'(?<=\\d); (?=\\()', l); k = int(m2.group(1))"),
])
rep('part3.md', [
 ("t = 864, 960, 1120 are met (`built24b.out`); t = 1152, 1632, 2176, 1280 and t″ = 32, 240, 320, 30 are bounds (what is met is in `built24b.out` and in the lines \"heavy\" of (3)).",
  "t = 864, 1152, 960, 1280, 1120 are met and t = 1632, 2176 are probed by 1536, 2048 (the lines of (2)); t″ = 32, 240, 320, 30 are bounds that no count of mine meets (for (12,4,4,2,2) and (12,6,2,2,2) the largest count is the number less t″)."),
])
rep('part4.md', [
 ("My family `eleven` and the search on Z_1001 are weak tests of this step (they met nothing beyond the number of the list at 7 with 8, 6 or 4 more).",
  "The family `aligned` asserts the step on random multisets laid for it (part 3 (3)); the family `eleven` and the search on Z_1001 are weak tests of it (they met nothing beyond the number of the list at 7 with 8 more)."),
 ("a missed structure of the lowest level with more than 30928 − 14572 − … signings would matter only above 16356.",
  "a missed structure would touch 30928 only if it had more than 30928 − 14572 = 16356 signings at powers of 5."),
 ("the 6 of the kind 13 with its three forms and that it excludes the forms of 11;", "the 6 of the kind 13 and that it excludes the signings of 11 under the four full groups;"),
])
print('ok')
