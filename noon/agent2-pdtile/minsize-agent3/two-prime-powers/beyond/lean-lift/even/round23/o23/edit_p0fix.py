"""Role O23, after the referee's report.  One-off edit of the new part 0: the order of "at most 2 signings and none" as it stood in part 0 as returned (the referee: "part 0 has it right")."""
s = open('text/p0.md').read()
old = 'they carry no signing and at most 2 ((N11), and the W of the tool)'
assert s.count(old) == 1
s = s.replace(old, 'they carry at most 2 signings and none ((N11), and the W of the tool)')
open('text/p0.md', 'w').write(s)
