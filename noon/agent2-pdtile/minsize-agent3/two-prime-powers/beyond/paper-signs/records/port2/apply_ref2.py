import sys
p = sys.argv[1]
s = open(p).read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep(r"""Let $m\ge 8$ be even, and let $T$ be as in the proof above.  Every $t\in T$ has $\mu(t)\le m-2$, so""",
    r"""Let $m\ge 8$ be even, and let $T$ be as in the proof above.  Every $t\in T$ has $\mu(t)\le m-2$ (as in the second
case of the proof), so""")
rep(r"""$c_{20}=\frac{46189}{262144}$ and by Lemma~\ref{lem:patterns}(c).  So the share of good signings is at least
$\frac{75}{2048}>0.036$ for every even $m\ge 14$.""",
    r"""$c_{20}=\frac{46189}{262144}$ and by Lemma~\ref{lem:patterns}(c).  The largest of these bounds for $m\ge 14$ is
the one for $m=14$; so the share of good signings is at least $\frac{75}{2048}>0.036$ for every even $m\ge 14$.""")
open(p, 'w').write(s)
