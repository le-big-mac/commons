p = 'part3.md'; s = open(p).read()
old = "@@OUT:test_rows20-odd.out:200@@\n"
new = """@@OUT:test_rows20-odd.out:200@@

**For the first splits with a class of odd size these random multisets met no signing of II or III at all** (the columns show 0 there), so the two runs above test the Rules (R3), (R5), (R6) in name only. A third run, added for that, BUILDS the classes from random trees of 3-splits inside each class (kind `built`; most of its multisets have a first split with a class of odd size), same assertions:

@@OUT:test_rows20-built.out:200@@
"""
assert old in s; s = s.replace(old, new)
old = "The lines below are the programs' own output lines (long lines cut at \"…\")."
new = "The lines below are the programs' own output lines (long lines cut at \"…\"; in the lists of largest values the multisets are left out here and stand in the output files)."
assert old in s; s = s.replace(old, new); open(p, 'w').write(s); print('part 3 edited')
