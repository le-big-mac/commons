"""Version 8 of the paper (28 November 2026, evening): Section 6 (claims not proved here), two sentences of the
introduction, the third open question and the reference [N], after sections 24 and 25 of the note (K_odd = c*).
Run on the seventh version's sources.  This is the program as corrected after the reading of the changed sentences
(reader-V8/report.md) and after its second look (report-2.md: two replacements); the program as that reader first saw it is reader-V8/revise_v8.as-read.py.txt."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('sec-more.tex',[
(r"and the text for $K_{\mathrm{odd}}$ was written in about an hour and refereed in two parts by two instances.",
 r"and the value of $K_{\mathrm{odd}}$ stands on texts of a single day (\cite{N}, Sections 23 to 25), each written by one AI instance within about an hour and refereed by one other instance or, in two parts, by two (through these texts the value stands also on texts of Section 21, which were not refereed again); its last step joins two texts that had one referee each: each of the two referees says that the two texts fit, and nobody has refereed both."),
(r"\subsection*{The limits (\cite{N}, Sections 20, 21 and 23)}", r"\subsection*{The limits (\cite{N}, Sections 20, 21 and 23 to 25)}"),
(r"""that belongs to such a shape, not with the share of an actual multiset. The constants are not known:
\[
\tfrac{9876481}{8388608}=1.177368\ldots\ \le\ K_{\mathrm{even}}\ \le\ 1.248953\ <\ \sqrt{\pi/2},
\qquad 0.660887\ <\ K_{\mathrm{odd}}\ \le\ 0.661843 .
\]""",
 r"""that belongs to such a shape, not with the share of an actual multiset. Of the two constants the second is found, by
the two texts of \cite{N}, Section 25, and given the texts of Sections 23 and 24 (and, through them, of Section 21),
and the first is not:
\begin{gather*}
\tfrac{9876481}{8388608}=1.177368\ldots\ \le\ K_{\mathrm{even}}\ \le\ 1.248953\ <\ \sqrt{\pi/2},\\
K_{\mathrm{odd}}\ =\ c^*\ =\ 0.66088726098033224\ldots
\end{gather*}
Here $c^*$ is the supremum of the mean that defines $K_{\mathrm{odd}}$ above over one explicit family: for a finite
set of odd primes with product $L$, the multiset on $\Z_L$ of the elements $t\,L/p$ ($p$ in the set,
$1\le t\le p-1$), which has one element in each nonzero residue class modulo each of the primes, each element being
$\equiv 0$ modulo the other primes (\cite{N}, Section 25: no multiset does better). In closed terms: let
each odd prime $p$ be \emph{flat} independently with probability $2^{-(p-2)}$, let $F_P$ be the set of flat primes up
to $P$, and let $\sigma(F)$ be the number of different subset sums of $F$, the empty sum included; then
$c^*=\lim_{P\to\infty}\tfrac12\,\mathbb{E}\bigl[\sigma(F_P)\,;\,F_P\ne\emptyset\bigr]$. Different subsets can have
equal sums ($3+13=5+11$ is the first case); without such coincidences the value would be
$\tfrac12\bigl(\prod_p(1+2^{-(p-2)})-\prod_p(1-2^{-(p-2)})\bigr)=0.66088729513\ldots$, the products over the odd
primes, and $c^*$ is below that by $3.4155\cdot10^{-8}$."""),
(r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,K_{\mathrm{odd}}$ and lies between $0.52731$ and $0.528075$.""",
 r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,c^*=0.52731174196750\ldots$\,."""),
(r"""the printed theorem, and \cite{DZ} itself could not be read).""",
 r"""the printed theorem, and \cite{DZ} itself could not be read). For the texts on $K_{\mathrm{odd}}$, \cite{N}
(Sections 24 and 25) records what two further searches found: one of their statements, and of a second the case of a
divisor without a repeated prime, follow, by lines that the searches wrote and that the author has read (nobody else
has), from classical statements on vanishing sums of roots of unity as the searches quote them (Theorem~1 and
Lemma~1 of~\cite{CJ}); one case (the vanishing sums of least length) of a description that one of the texts proves
(the sets of residues of least rank) is, by a search's reading, stated in~\cite{CJ} as an exercise, without a proof;
and the inequality on which the last step rests was not found, nor was the constant $c^*$, which shows nothing about
absence."""),
])
edit('sec-intro.tex',[
(r"along even $m$ and along odd $m$, the first of them below $1$ and the second between $0.5273$ and $0.5281$.",
 r"along even $m$ and along odd $m$, the first of them below $1$ and the second equal to a constant given by a formula, $0.527311741967\ldots$\,."),
(r"""the records by a further instance, and its replacements are made in its words; no instance has read
this last version whole.""",
 r"""the records by a further instance, and its replacements are made in its words. The sentences changed last, on the
evening of 28 November 2026 after the limit along odd $m$ was found (in Section~\ref{sec:more}, two places of this
introduction, the third open question and the reference~\cite{N}), were read against the records by one more
instance, which refereed no mathematics, and its replacements are made in its words; no instance has read
this last version whole."""),
])
edit('sec-questions.tex',[
(r"\item \emph{The limits.} Determine the two limits of Section~\ref{sec:more}.",
 r"\item \emph{The limits.} Determine the limit along even $m$, that is, $K_{\mathrm{even}}$ of Section~\ref{sec:more}; the limit along odd $m$ is found on paper, given the texts that Section~\ref{sec:more} names. Is the supremum $c^*$ attained by a multiset? And formalise either limit."),
])
edit('sec-refs.tex',[
(r"(a working note; Sections 7 and 9 to 23 are on the question", r"(a working note; Sections 7 and 9 to 25 are on the question"),
])
print('v8 edits made')
