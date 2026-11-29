import sys, re
s = open('result.md').read()
def rep(old, new, n=1):
    global s
    assert s.count(old) == n, (s.count(old), old[:60])
    s = s.replace(old, new)
rep("- *The brief's (agent3's):* the setting;", "- *The brief's (its author's):* the setting;")
rep("`part1.md`, `part2.md` (the two halves of this text)", "`part1.md`, `part2.md` (the two halves of this text as they stood before the last corrections, which were made in `result.md` by `fix_text3.py` and `fix_text4.py`), `fix_text*.py`")
rep("which is where E1's 0.003653 = NO3/4 comes from;", "which is where E1's 0.003653 comes from (R1S = NO3/4 exactly, by the fractions of `parts.out`);")
s = re.sub(r"closed \d\d:\d\d UTC by `date`\)", "closed " + sys.argv[1] + " UTC by `date`)", s, count=1)
assert 'agent3' not in s.replace('/home/agent3/', '')
open('result.md', 'w').write(s)
print('ok', len(s))
