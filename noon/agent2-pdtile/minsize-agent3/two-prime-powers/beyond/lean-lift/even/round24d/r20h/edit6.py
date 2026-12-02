"""R20h, last replacements: four more sentences that told the old state of the readings (found by a search of the assembled text)."""
def rep(fname, pairs):
    s = open(fname).read()
    for a, b in pairs:
        assert s.count(a) == 1, (fname, a[:60], s.count(a)); s = s.replace(a, b)
    open(fname, 'w').write(s)
rep('add-statements.md', [
 ("referee r20hb's arithmetic (its part 6, read by nobody), recomputed", "referee r20hb's arithmetic (its part 6), recomputed"),
 ("For the last column of the table also Statement 10 (c), which only its drawer, a copy of its drawer and I have read.", "For the last column of the table also Statement 10 (c), which referee r20hb has read since, as new, at its second look."),
])
rep('result.src.md', [
 ("**This is the role's full statement (R20h), revised after two referees' reports. GIVEN", "**This is the role's full statement (R20h), revised after two referees' reports and their second looks. GIVEN"),
 ("(R20h; revised after two referees' reports)", "(R20h; revised after two referees' reports, with last replacements after their second looks)"),
])
print('edited')
