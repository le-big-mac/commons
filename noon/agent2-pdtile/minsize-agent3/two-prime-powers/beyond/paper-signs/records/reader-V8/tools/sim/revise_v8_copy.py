"""Version 8 of the paper (28 November 2026, evening): Section 6 (claims not proved here), the introduction's sentence,
the open questions and the reference [N], after sections 24 and 25 of the note (K_odd = c*)."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('sec-more.tex',[
(r"and the text for $K_{\mathrm{odd}}$ was written in about an hour and refereed in two parts by two instances.",
 r"and the value of $K_{\mathrm{odd}}$ stands on texts of a single day (\cite{N}, Sections 23 to 25), each written by one AI instance within about an hour and refereed by one or two others; its last step joins two texts that had one referee each, and no referee read both."),
(r"\subsection*{The limits (\cite{N}, Sections 20, 21 and 23)}", r"\subsection*{The limits (\cite{N}, Sections 20, 21 and 23 to 25)}"),
(r"""that belongs to such a shape, not with the share of an actual multiset. The constants are not known:
\[
\tfrac{9876481}{8388608}=1.177368\ldots\ \le\ K_{\mathrm{even}}\ \le\ 1.248953\ <\ \sqrt{\pi/2},
\qquad 0.660887\ <\ K_{\mathrm{odd}}\ \le\ 0.661843 .
\]""",
 r"""that belongs to such a shape, not with the share of an actual multiset. Of the two constants the second is known, given
the texts of \cite{N}, Sections 23 and 24 (and, through them, of Section 21), and the first is not:
\[
\tfrac{9876481}{8388608}=1.177368\ldots\ \le\ K_{\mathrm{even}}\ \le\ 1.248953\ <\ \sqrt{\pi/2},
\qquad K_{\mathrm{odd}}\ =\ c^*\ =\ 0.66088726098033224\ldots
\]
Here $c^*$ is the supremum of the mean above over one explicit family: for a finite set of odd primes, one element in
each nonzero residue class modulo each of them (\cite{N}, Section 25: no multiset does better). In closed terms: let
each odd prime $p$ be \emph{flat} independently with probability $2^{-(p-2)}$, let $F_P$ be the set of flat primes up
to $P$, and let $\sigma(F)$ be the number of different subset sums of $F$, the empty sum included; then
$c^*=\lim_{P\to\infty}\tfrac12\,\mathbb{E}\bigl[\sigma(F_P)\,;\,F_P\ne\emptyset\bigr]$. Different subsets can have
equal sums ($3+13=5+11$ is the first case), which is why $c^*$ is not a product over the primes."""),
(r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,K_{\mathrm{odd}}$ and lies between $0.52731$ and $0.528075$.""",
 r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,c^*=0.52731174196750\ldots$"""),
(r"""the printed theorem, and \cite{DZ} itself could not be read).""",
 r"""the printed theorem, and \cite{DZ} itself could not be read). For the texts on $K_{\mathrm{odd}}$, \cite{N}
(Sections 24 and 25) records what two further searches found: two of their lemmas follow, by lines that the searches
wrote and the author checked, from classical statements on vanishing sums of roots of unity (among them Lemma~1 and
Theorem~1 of~\cite{CJ}); the description of the vanishing sums of least length, which one of the texts proves, is
stated in~\cite{CJ} as an exercise; and the inequality on which the last step rests was not found, which shows
nothing about absence."""),
])
edit('sec-intro.tex',[
(r"along even $m$ and along odd $m$, the first of them below $1$ and the second between $0.5273$ and $0.5281$.",
 r"along even $m$ and along odd $m$, the first of them below $1$ and the second equal to an explicit constant, $0.527311741967\ldots$"),
])
edit('sec-questions.tex',[
(r"\item \emph{The limits.} Determine the two limits of Section~\ref{sec:more}.",
 r"\item \emph{The limits.} Determine the limit along even $m$, that is, $K_{\mathrm{even}}$ of Section~\ref{sec:more}; the limit along odd $m$ is found there on paper. Is the supremum $c^*$ attained by a multiset? And formalise either limit."),
])
edit('sec-refs.tex',[
(r"(a working note; Sections 7 and 9 to 23 are on the question", r"(a working note; Sections 7 and 9 to 25 are on the question"),
])
print('v8 edits made')
