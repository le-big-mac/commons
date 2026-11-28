# Applies the referee's changes to sec-odd.tex (each replacement must match exactly once).
import sys
p = sys.argv[1]
s = open(p).read()
def rep(old, new, what):
    global s
    n = s.count(old)
    assert n == 1, (what, n)
    s = s.replace(old, new)
    print("done:", what)

# change 10: "flat pattern" at first use
rep(r"of its pattern $\flatt{d}$; the patterns are odd numbers",
    r"of its flat pattern $\flatt{d}$; the patterns are odd numbers", "10 flat pattern at first use")

# changes 1 and 8: Lean note of the lemma on patterns
rep(r"""\lean{Pnq/SignSum.lean}); for (d), \lean{sum\_weight\_le} (\lean{Pnq/RootSum.lean}).  The Lean statements differ
from the lemma in form.  Lean has no infinite sum: (c) and (d)
are there as bounds for the sum over an arbitrary finite set $T$ of odd numbers greater than $1$, namely
$\sum_{t\in T}2^{-\mu(t)}\le W_{U}+\frac52(\frac57)^{U}$ for every $U$, the same sum $\le W_U$ if moreover
$\mu(t)\le 2U$ on $T$, and $\sum_{t\in T}(\mu(t)+5)/2^{\mu(t)+1}\le 5$.  In (a) Lean has only the inequality that is
used (a finite set of odd numbers $t$ with $\mu(t)\le 2u$ has at most $a(u)$ elements); its $a(u)$ is the product
\eqref{aux:odd:a} over the odd primes $p<2u+2$.  Of the numbers, Lean has $a(1),\dots,a(19)$, $W_1,\dots,W_5$,
$V_{19}$, and the inequalities""",
    r"""\lean{Pnq/SignSum.lean}); for (d), \lean{sum\_weight\_le} (\lean{RootSum.lean}; see Section~\ref{sec:lean} for
where the files \lean{Root*.lean} stand).  The Lean statements differ from the lemma in form.
\lean{SumAux.a\_le} is the second inequality of (b) in the form $a(u)/4^{u}\le(5/7)^{u}$.  Lean has no infinite sum:
(c) and (d) are there as bounds for the sum over an arbitrary finite set $T$ of odd numbers greater than $1$, namely
$\sum_{t\in T}2^{-\mu(t)}\le W_{U}+\frac52(\frac57)^{U}$ for every $U$, the same sum $\le W_U$ if moreover
$\mu(t)\le 2U$ on $T$, and $\sum_{t\in T}(\mu(t)+5)/2^{\mu(t)+1}\le V_U+(\frac{5U}{2}+15)(\frac57)^{U}$ for every $U$
(\lean{RootSumAux.sumw\_le}, in \lean{RootSum.lean}) and $\le 5$.  In (a) Lean has only the inequality that is
used (a finite set of odd numbers $t$ with $\mu(t)\le 2u$ has at most $a(u)$ elements); its $a(u)$ is the product
\eqref{aux:odd:a} over the odd primes $p<2u+2$.  Of the numbers, Lean has $a(0),\dots,a(19)$, $W_0,\dots,W_5$,
$V_{19}$, and the inequalities""", "1 (RootSum path) and 8 (Lean note of the lemma on patterns)")

# change 6: the letter u
rep(r"""Let $u\ge 20$, and suppose that $a(u')^2\le 8^{u'}$ for every
$u'<u$.  We use two elementary facts.  First,""",
    r"""For $u\ge 20$ we argue by induction, with two elementary facts.  First,""", "6 first replacement")
rep(r"""Now write $k_p=(p-1)/2\ge 1$ for an odd prime $p$, so that""",
    r"""Now let $u\ge 20$, and suppose that $a(u')^2\le 8^{u'}$ for every $u'<u$.  Write $k_p=(p-1)/2\ge 1$ for an odd
prime $p$, so that""", "6 second replacement")

# change 5: the two sentences for U = 40
rep(r"""For $U=40$: $W\ge W_{40}>0.844473$, and $\frac52(\frac57)^{40}<3.6\cdot 10^{-6}$, so $W<0.844478$.""",
    r"""For $U=40$, by \eqref{aux:odd:Wbig}: $W\ge W_{40}>0.844473$, and
$W\le W_{40}+\frac52(\frac57)^{40}<0.8444738+0.0000036<0.844478$.""", "5 W")
rep(r"""For $U=40$: $V\ge V_{40}>4.389677$, and $F(40)=115\,(\frac57)^{40}<0.000165$, so $V<4.389843$.""",
    r"""For $U=40$, by \eqref{aux:odd:Wbig}: $V\ge V_{40}>4.389677$, and $V\le V_{40}+F(40)<4.389678+0.000165=4.389843$,
where $F(40)=115\,(\frac57)^{40}<0.000165$.""", "5 V")

# change 1: RootBinom path
rep(r"""\lean{choose\_half\_sq\_mul\_le} (\lean{Pnq/RootBinom.lean}) is""",
    r"""\lean{choose\_half\_sq\_mul\_le} (\lean{RootBinom.lean}) is""", "1 RootBinom path")

# change 7: the proof of the lemma on the middle binomial coefficients
rep(r"""$c_{14}=\binom{14}{7}/2^{14}=\frac{3432}{16384}=\frac{429}{2048}$.  The last inequality holds for $k=0$, and if it
holds for $k$, then
\[
  c_{2k+2}^{\,2}\,(2k+3)=c_{2k}^{\,2}\,(2k+1)\cdot\frac{(2k+1)(2k+3)}{(2k+2)^2}\;\le\;c_{2k}^{\,2}\,(2k+1)\;\le\;1,
\]
because $(2k+1)(2k+3)=(2k+2)^2-1$.
\end{proof}""",
    r"""$c_{14}=\binom{14}{7}/2^{14}=\frac{3432}{16384}=\frac{429}{2048}$.  The last inequality is the case $s=2k$ of
Lemma~\ref{aux:s3-binom}.
\end{proof}""", "7 proof of aux:central")

# change 9: Lean note of the frame lemma
rep(r"""\emph{In Lean:} (i) is Lemma~\ref{lem:descent}.  (ii) is \lean{card\_badSet\_one} (\lean{Pnq/SignCount.lean}), the
same statement, there also for $m=0$ and for every $n$.  Of (iii),""",
    r"""\emph{In Lean:} (i) is \lean{AllAux.exists\_badAt\_one\_or\_Dstar} (\lean{Pnq/SignAll.lean}; see
Lemma~\ref{lem:descent}).  (ii) is \lean{card\_badSet\_one} (\lean{Pnq/SignCount.lean}), the same statement, there
also for $m=0$.  Of (iii),""", "9 first part")
rep(r"""(\lean{Pnq/SignSum.lean}); the injectivity is
Lemma~\ref{lem:flatinj}.
\end{sloppypar}""",
    r"""(\lean{Pnq/SignSum.lean}); the injectivity is
\lean{AllAux.flat\_injOn} (\lean{Pnq/SignAll.lean}; see Lemma~\ref{lem:flatinj}).
\end{sloppypar}""", "9 second part")

# change 7: parts (ii) and (iii) of the proof of the frame lemma
i0 = s.index(r"(ii) Division of $S_\eps$ by the monic polynomial")
i1 = s.index(r"\end{proof}", i0)
old = s[i0:i1]
assert old.count("(iii) Let $d\\in\\Dst(n)$.") == 1 and old.rstrip().endswith(r"is Lemma~\ref{lem:flatinj}.")
new = r"""(ii) is Lemma~\ref{aux:s3-one}.

(iii) Let $d\in\Dst(n)$.  By Lemma~\ref{lem:flatinj}(a), $\flatt{d}$ is odd and greater than $1$ and the formula for
$\mu(\flatt{d})$ holds; hence $\mu(\flatt{d})\ge 2$, as for every odd number greater than $1$
(Section~\ref{aux:odd:sums}).  The bound $\mu(\flatt{d})\le m-1$ is in Proposition~\ref{prop:pivots}(b), and the
injectivity is Lemma~\ref{lem:flatinj}(b).
"""
s = s[:i0] + new + s[i1:]
print("done: 7 proof of aux:frame (ii), (iii)")

# change 2: titles
rep(r"""\begin{theorem}[Theorem A for odd $n$]\label{thm:Aodd}""",
    r"""\begin{theorem}[Theorem A (Theorem~\ref{thm:introA}) for odd $n$]\label{thm:Aodd}""", "2 title A")
rep(r"""\begin{theorem}[Theorem C for odd $n$]\label{thm:Codd}""",
    r"""\begin{theorem}[Theorem C (Theorem~\ref{thm:introC}) for odd $n$]\label{thm:Codd}""", "2 title C")

# change 3: Lean note of the theorem on good signings
rep(r"""The
bounds for the share of good signings are not Lean statements.  What Lean has of them is the inequality from which
the proof below reads them off, in two parts.  With $T$""",
    r"""The
bounds for the share of good signings are not Lean statements.  Lean has the union bound of the proof below as one
inequality, and of its right side only that it is less than $2^m$.  With $T$""", "3 first part")
rep(r"""every finite set $T$ of odd numbers $t>1$ with $\mu(t)\le m-1$.
\end{sloppypar}""",
    r"""every finite set $T$ of odd numbers $t>1$ with $\mu(t)\le m-1$.  The values that the proof below finds for the
bracket are not Lean statements.
\end{sloppypar}""", "3 second part")

# change 7: Proposition (b) at the union bound
rep(r"""By Lemma~\ref{aux:frame}(i) and
Proposition~\ref{prop:pivots},""",
    r"""By Lemma~\ref{aux:frame}(i) and
Proposition~\ref{prop:pivots}(b),""", "7 Proposition (b)")

# change 1: RootFinal path
rep(r"""\lean{card\_exists\_badAt\_sq\_mul\_le\_of\_odd} (\lean{Pnq/RootFinal.lean}), the same statement,""",
    r"""\lean{card\_exists\_badAt\_sq\_mul\_le\_of\_odd} (\lean{RootFinal.lean}; see Section~\ref{sec:lean}), the same
statement,""", "1 RootFinal path")

# the added remark, after the proof of the theorem on good signings
rep(r"""$1-c_m-W+\frac1{16}\ge\frac{1747}{2048}-W>0.85302-0.84448>0.0085$ for even $m\ge 14$.
\end{proof}
""",
    r"""$1-c_m-W+\frac1{16}\ge\frac{1747}{2048}-W>0.85302-0.84448>0.0085$ for even $m\ge 14$.
\end{proof}

\begin{remark}\label{aux:odd:more}
The same tools give more than Theorem~\ref{thm:Aodd} states, and more than Theorem~\ref{thm:Codd} below; nothing of
this remark is a Lean statement.

Let $m\ge 8$ be even, and let $T$ be as in the proof above.  Every $t\in T$ has $\mu(t)\le m-2$, so
$\sum_{t\in T}2^{-\mu(t)}\le W_{(m-2)/2}$; and if $3\notin T$, even $\le W_{(m-2)/2}-\frac14$, because $W_{(m-2)/2}$
contains the term $2^{-\mu(3)}=\frac14$ of $t=3$.  If $3\in T$, Proposition~\ref{prop:three}, which needs only
$m\ge 7$, takes $\frac1{16}$ off the term of the divisor $d_0$ with $\flatt{d_0}=3$, as in the last case of the proof.
In both cases
\[
  \frac{|\Bad_n|}{2^m}\;\le\;c_m+W_{(m-2)/2}-\frac1{16}\qquad(m\ \text{even},\ m\ge 8).
\]
For $m=8,10,12$ the right side is $\frac{111}{128}$, $\frac{229}{256}$, $\frac{937}{1024}$: the share of good
signings is at least $\frac{17}{128}$, $\frac{27}{256}$, $\frac{87}{1024}$.  For $m=14,16,18$ the right side is
$\frac{1973}{2048}$, $\frac{31235}{32768}$, $\frac{62451}{65536}$ (with $W_7=\frac{839}{1024}$ and
$W_8=\frac{6799}{8192}$ from \eqref{aux:odd:table}), and for $m\ge 20$ it is less than
$c_{20}+W-\frac1{16}<0.1762+0.84448-0.0625<0.9582$, by Lemma~\ref{aux:central} with
$c_{20}=\frac{46189}{262144}$ and by Lemma~\ref{lem:patterns}(c).  So the share of good signings is at least
$\frac{75}{2048}>0.036$ for every even $m\ge 14$.

In the proof of Theorem~\ref{thm:Codd} the last display, with $V<4.38985$ from Lemma~\ref{lem:patterns}(d), gives
$|\Bad_n|\sqrt m<5.39\cdot 2^m$ for $m\ge 1$: the constant $6$ can be replaced by $5.39$.
\end{remark}
""", "added remark")

open(p, 'w').write(s)
