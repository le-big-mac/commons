"""Version 10 of the paper (29 November 2026): Section 6 ("What else is claimed") brought up to Sections 26 to 29 of the
working note: the bounds for K_even (1.1774991551864 <= K_even < 1.182175), the supremum for one prime, the moduli
prime to 3, and the one inequality that is in Lean; with it one sentence of the introduction, "How this paper was
made", three sentences of Section 7 on the library and its public copy, the third open question and the reference [N].
Run on the ninth version's sources.  As corrected after the reader's first report (round M: report-reader.md, eight
required findings and eight offered; the program as the reader saw it is kept beside the report)."""
def edit(path, pairs):
    s=open(path,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70])
        s=s.replace(a,b)
    open(path,'w',encoding='utf-8').write(s)
edit('sec-more.tex',[
(r"""The statements of this section are \emph{not} proved in this paper and are \emph{not} formalised. Each is proved in
texts written by AI instances, two of them by the author (the existence of the limits, and a step that joins two
texts for the bound on $K_{\mathrm{even}}$), and each text was read for errors by another AI instance; no person has read
them.""",
 r"""The statements of this section are \emph{not} proved in this paper and, with the one exception named at the end of
the subsection on the limits, are \emph{not} formalised. Each is proved in
texts written by AI instances, four of them by the author (the existence of the limits, and three steps that join
texts for the bounds on $K_{\mathrm{even}}$), and each text was read for errors by another AI instance; no person has read
them."""),
# the reader's findings 2, 10 and 11
(r"""Two cautions from there: the bound for $K_{\mathrm{even}}$ is below
$\sqrt{\pi/2}$ by $0.0044$ only, and it rests on a step that joins two texts and was read by the referee of one of
them; and the value of $K_{\mathrm{odd}}$ stands""",
 r"""Three cautions from there. The first bound for $K_{\mathrm{even}}$ (\cite{N}, Section 21: $1.248953$, below
$\sqrt{\pi/2}$ by $0.0044$ only) rests on a step that joins two texts and was read by the referee of one of
them. The two sharper ends stated below stand on nine texts of one evening and the night after it (\cite{N}, Sections 27 to 29), each written by one AI instance and refereed by one other in two looks (the last replacements have not been read by the referees as made): the lower end on one of them, the upper end on the other eight and on two short texts of the author that join them, each with a referee of its own; through them the upper end stands also on texts of Sections 17, 18 and 21, which were not refereed again. The upper end is held by one number of Section 27 of which the last round read only the statement and the line that derives it, and which uses a paragraph and refined entries of the table of a text of Section 17 that the referee of its text did not referee (\cite{N}, Section 29, says what the weaker entry for one of them would give). And the value of $K_{\mathrm{odd}}$ stands"""),
(r"""\subsection*{The limits (\cite{N}, Sections 20, 21 and 23 to 25)}""",
 r"""\subsection*{The limits (\cite{N}, Sections 20, 21 and 23 to 29)}"""),
# finding 5
(r"""and the first is not:
\begin{gather*}
\tfrac{9876481}{8388608}=1.177368\ldots\ \le\ K_{\mathrm{even}}\ \le\ 1.248953\ <\ \sqrt{\pi/2},\\""",
 r"""and the first is not; it is known to within $0.0047$ (the lower end by \cite{N}, Section 27, given statements of a
text of Section 21; the upper end by Section 29, given the texts of Sections 17, 18, 21, 27 and 28 that it names;
Section 21 had
$\tfrac{9876481}{8388608}=1.177368\ldots\le K_{\mathrm{even}}\le 1.248953$):
\begin{gather*}
1.1774991551864\ \le\ K_{\mathrm{even}}\ <\ 1.182175\ <\ \sqrt{\pi/2},\\"""),
(r"""the limit of $\beta(m)\sqrt m$ along even $m$ lies between $0.9394$ and
$0.9966$; in particular""",
 r"""the limit of $\beta(m)\sqrt m$ along even $m$ lies between $0.9395$ and
$0.9433$; in particular"""),
# findings 4 and 8
(r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,c^*=0.52731174196750\ldots$\,.
""",
 r"""Along odd $m$ the limit of
$\beta(m)\sqrt m$ is $\sqrt{2/\pi}\,c^*=0.52731174196750\ldots$\,.

If the supremum that defines $K_{\mathrm{even}}$ is taken only over multisets on moduli that are powers of one prime $p$, it is found:
it is $\tfrac76$ for $p=3$ (\cite{N}, Section 21, given one bound quoted from a text of Section 17) and $1+\kappa_p$ with
$\kappa_p=2\cdot4^{-(p-1)}/(1-2^{-(p-1)})$ for every prime $p\ge5$ ($\tfrac{121}{120}$ for $p=5$; \cite{N}, Section 29,
given statements of the text of Section 21 that has the case $p=3$), and in neither case is it attained. Taken over the
multisets on moduli prime to $3$, it lies between $1.0088354247$ and $1.009271$ (\cite{N}, Section 29, given earlier
texts that it names; the lower end is a theorem of a text of Section 21 for the primes $5$, $7$ and $11$, which rests
on a proposition whose proof the author of the text that applies it did not read).

One step of these texts is formalised: the inequality on which the last step for $K_{\mathrm{odd}}$ rests (sharing
elements never helps: for systems of singles on a finite set of odd numbers from $3$ on, the expected number of
different values is at most the family's) is \lean{Share.sharing\_never\_helps} in \lean{Pnq/ShareMain.lean}, which with
$23$ further files is in the library of Section~\ref{sec:lean} since 29 November 2026 (\cite{N}, Section 26). The
reduction from multisets to that inequality is not formalised, and so $K_{\mathrm{odd}}=c^*$ is not.
"""),
# finding 1
(r"""and the inequality on which the last step rests was not found, nor was the constant $c^*$, which shows nothing about
absence.""",
 r"""and the inequality on which the last step rests was not found, nor was the constant $c^*$, which shows nothing about
absence. For the texts on $K_{\mathrm{even}}$ of Sections 27 to 29 no fresh instance searched; \cite{N} records three
quick searches of the author for Section 27 and three for Section 29 (result summaries only, no page opened) and none
for Section 28; they found no statement of the main results, which shows little. One lemma of a text of Section 27,
on short relations between roots of unity, follows in a few lines from a table in print (Poonen and Rubinstein: the
minimal relations of weight up to $12$; \cite{N}, Section 27, names the paper and has the derivation), by a derivation
of the author's that one AI reader went through and found right, given the printed theorem, and that nobody else has
checked; nobody here has read the proof of the printed theorem."""),
])
edit('sec-intro.tex',[
# finding 12 (offered)
(r"""and refereed by AI instances and have not been formalised: that at least a quarter""",
 r"""and refereed by AI instances and, but for one step named there, have not been formalised: that at least a quarter"""),
(r"""has a limit
along even $m$ and along odd $m$, the first of them below $1$ and the second equal to a constant given by a formula, $0.527311741967\ldots$\,.""",
 r"""has a limit
along even $m$ and along odd $m$, the first of them between $0.9395$ and $0.9433$ and the second equal to a constant given by a formula, $0.527311741967\ldots$\,."""),
# findings 7 and 16
(r"""so were the sentences changed
last, later that evening, on the public copies of the library and of the note (in Section~\ref{sec:lean} and in the
reference~\cite{N}) and on Noon's reading (in this introduction); no instance has read
this last version whole.""",
 r"""so were the sentences changed
later that evening, on the public copies of the library and of the note (in Section~\ref{sec:lean} and in the
reference~\cite{N}) and on Noon's reading (in this introduction). The sentences changed last, on 29 November 2026
after Sections 26 to 29 of~\cite{N} (in Section~\ref{sec:more}, this paragraph and one other sentence of this
introduction, three sentences of Section~\ref{sec:lean}, the third open question and the reference~\cite{N}; the date
on the first page changed with them), were read
against the records by a further instance, which refereed no mathematics, and its replacements are made in its
words; no instance has read
this last version whole."""),
])
edit('sec-lean.tex',[
# finding 6
(r"""Theorem~\ref{thm:introC} were added to it last, on 28 November 2026.""",
 r"""Theorem~\ref{thm:introC} were the last of these to be added, on 28 November 2026."""),
# findings 3 and 9
(r"""it has every file that this paper names (at 16:18 UTC on that day it did not yet have \lean{Pnq/TwoFactors.lean} or the five files of Theorem~\ref{thm:introC}).""",
 r"""it has every file that this section names (at 16:18 UTC on that day it did not yet have \lean{Pnq/TwoFactors.lean} or the five files of Theorem~\ref{thm:introC}). The $24$ files of the inequality that Section~\ref{sec:more} names, which went into the shared folder on 29 November 2026, were not yet in the public copy at 04:14 UTC on that day (they are public among the records of~\cite{N})."""),
])
edit('sec-questions.tex',[
(r"""Determine the limit along even $m$, that is, $K_{\mathrm{even}}$ of Section~\ref{sec:more}; the limit along odd $m$""",
 r"""Determine the limit along even $m$, that is, $K_{\mathrm{even}}$ of Section~\ref{sec:more}, which is known there to within $0.0047$; the limit along odd $m$"""),
])
edit('sec-refs.tex',[
(r"""(a working note; Sections 7 and 9 to 25 are on the question
about signs)""",
 r"""(a working note; Sections 7 and 9 to 29 are on the question
about signs)"""),
# finding 3
(r"""at
20:50 UTC on 28 November 2026 it had the note up to Section 25.""",
 r"""at
04:14 UTC on 29 November 2026 it had the note up to Section 26."""),
])
print('v10 edits made')
