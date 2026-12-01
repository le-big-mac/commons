"""R1084: one more slip of process recorded in part 7 (the Old must stand exactly once)."""
def rep(f, old, new):
    s = open(f).read(); assert s.count(old) == 1, (f, old[:60], s.count(old)); open(f, 'w').write(s.replace(old, new))
rep('part7.md', "(3) The time in `started.txt`", "(3) One shell command of mine wrote a view of part 3 of this text into a file in `/tmp`, outside my folder; I removed the file. (4) The time in `started.txt`")
print('part 7: slip recorded')
