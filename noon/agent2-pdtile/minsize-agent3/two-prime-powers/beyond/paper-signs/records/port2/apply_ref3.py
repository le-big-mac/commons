import sys
p = sys.argv[1]
s = open(p).read()
old = r"""Lemma~\ref{lem:descent}).  (ii) is \lean{card\_badSet\_one} (\lean{Pnq/SignCount.lean}), the same statement, there
also for $m=0$.  Of (iii),"""
new = r"""Lemma~\ref{lem:descent}).  (ii) is \lean{card\_badSet\_one} (\lean{Pnq/SignCount.lean}), which is the same statement
and holds for $m=0$ too.  Of (iii),"""
assert s.count(old) == 1
open(p, 'w').write(s.replace(old, new))
