"""Role R888, last replacements: three more sentences and the check of old phrases (through the wrapper, with no job running)."""
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
def patch(name, reps):
    s = open(D + name).read()
    for old, new in reps:
        assert s.count(old) == 1, (name, s.count(old), old[:90]); s = s.replace(old, new)
    open(D + name, 'w').write(s)
patch('part2.md', [("≤ 70 + 8 + 2 = 80 with either source of it.", "≤ 70 + 8 + 2 = 80 with the 70 of either source.")])
patch('part4.md', [
 ("Made further by me (read by nobody): the counts", "Made further by me (read since, as new, by both referees at their second looks): the counts"),
 ("the expectation is corrected and the run made again.", "the expectation is corrected and the run made again. **At the last replacements, after the second looks:** every run went through the wrapper, one at a time, all in the foreground: the variant with 118 of `s888g.py` and then `o1.py` again (referee r888b's change 1 of its second report), the new helper `o1lists.py` (the six lists of the referees' remark), the text scripts `last1.py` to `last4.py`, and the assembly. One stop: the first assembly of that sitting wrote the text and then ended with status 1 at its own new check for old phrases: it looked for \"unread)\" and found it in a sentence about referee r888b's offer of 495906, where it is true; I narrowed the check to the phrases that the two second reports name and assembled again."),
])
a = open(D + 'assemble.py').read()
old = ', "given also N24\'s Proposition P24 (iii)", "unread)"):'
assert a.count(old) == 1
a = a.replace(old, ', "given also N24\'s Proposition P24 (iii)", "(referee r888a\'s, unread)", "(V6), unread)", "any referee\'s folder;", "after the run of (4′);", "(`built888.py`: 15 multisets", "49952 and 18944 when all three classes have signings in O", "by a referee\'s count (role R888", "Neither form needs H24, a statement of round24d, or one of N24\'s two propositions."):')
open(D + 'assemble.py', 'w').write(a)
print('last4: done')
