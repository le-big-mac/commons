"""Role O23, after the referee's report.  One-off edit: one sentence of Proposition R2 made exact (the three counts of the recount)."""
s = open('text/p1.md').read()
old = 'has 48620 signings bad at 7 and 3104 at 35, 49132 in N_7(B) (recounted by me: `recount-r.out`)'
assert s.count(old) == 1
s = s.replace(old, 'has 48620 signings bad at 7, 3104 bad at 35, and 49132 bad at 7 or at 35, which is N_7(B) (recounted by me: `recount-r.out`)')
open('text/p1.md', 'w').write(s)
