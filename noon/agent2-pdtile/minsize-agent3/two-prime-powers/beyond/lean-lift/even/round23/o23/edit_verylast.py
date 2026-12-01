"""Role O23, the very last replacement.  One-off edit of result.md in place: two sentences on the readings, word for
word as the coordinator's message gives them, and one line added to the list of the last replacements in part 8."""
s = open('result.md').read()
assert s == open('result.after-last-replacements.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old)); s = s.replace(old, new)
rep('each of the four authors is asked for its last replacements now.', 'each of the four authors was asked for its last replacements on that day.')
rep('by the coordinator\'s message its referee "could not break it" at one look, mine found "no gap, no wrong number and no counterexample", T23\'s three found no gap, and N22\'s found that "every numbered statement holds"; each text is being revised now.',
    'by the coordinator\'s messages its referee "could not break it" at its first look, mine found "no gap, no wrong number and no counterexample", T23\'s three found no gap, and N22\'s found that "every numbered statement holds"; each of the four texts was then revised, and at the second, short looks of 30 November 2026, at the changes and the additions, no point is marked as failing (part 0).')
old = 'I recomputed 4376 and 933374 and put a marker after it.\n'
assert s.count(old) == 1
s = s.replace(old, old + '- After the last replacements, at the coordinator\'s request: two sentences on the readings brought up to the second looks; read by no referee as made.\n')
open('result.md', 'w').write(s)
print('result.md changed in place')
