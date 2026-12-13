"""patch-v5.py [write] : the paper's fifth version from its fourth: with three neighbours at every vertex never more than three layers (a
proposition with a proof by hand, added to the remark on the hypotheses); the Coxeter graph: exactly one layer and three; trees of degree four
and five take every number of layers tried.  All patterns are asserted first; the file is written at the end."""
import sys
P = '/home/agent2/crosses-dims/paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
REPS = [
 (r"\date{13 December 2026 (fourth version, after a referee's three reports)}", r"\date{13 December 2026 (fifth version, after a referee's three reports)}"),
 (r"smallest cubic Cayley graphs, with this property. With two path factors,",
  r"smallest cubic Cayley graphs, with this property; and no graph in which every vertex has three neighbours has a perfect code times $P_h$ for any $h\ge4$. With two path factors,"),
 (r"Both codes were checked at every vertex from these formulas (\file{groups/pgl7.py}).",
  r"Both codes were checked at every vertex from these formulas (\file{groups/pgl7.py}). The Coxeter graph itself has a perfect code (of $7$ vertices), and $\mathcal{C}\cp P_2$ has none, since each closed neighbourhood there has five vertices and $56$ is not a multiple of~$5$; with (f) below, $\mathcal{C}\cp P_h$ has a perfect code exactly for $h=1$ and $h=3$."),
 (r"(f) \emph{Four layers.} In a perfect code of $X\cp P_4$ say", r"(f) \emph{Four layers and more; three neighbours.} In a perfect code of $X\cp P_4$ say"),
 (r"whose product with $P_4$ therefore has a perfect code (\file{paper/tree4.py})." + "\n",
  r"whose product with $P_4$ therefore has a perfect code (\file{paper/tree4.py}). A program that hands out types in the same way for any number of layers (\file{trees/treecode.py}) finds a perfect code of (the tree of degree $4$)${}\cp P_h$ for every $h\le17$, and of (the tree of degree $5$)${}\cp P_h$ for every $h\le13$." + "\n"),
 (r"hence none of type $0$, which needs types $2$ and $3$; and a vertex of type $1{+}4$ needs neighbours of type $0$." + "\n" + r"\end{remark}",
  r"hence none of type $0$, which needs types $2$ and $3$; and a vertex of type $1{+}4$ needs neighbours of type $0$." + "\n\n" +
  r"""More is true: \emph{if every vertex of $X$ has exactly three neighbours, then $X\cp P_h$ has no perfect code for any $h$ with $4\le h\le\infty$}; so with three neighbours three layers are the most, and the Coxeter graph attains them.
For $h=4$ this was just shown. Let $h\ge5$, suppose $C$ is a perfect code, and for a vertex $v$ of $X$ let $P(v)$ be the set of the layers $z\le5$ with $(v,z)\in C$. Code vertices of one column are at least three layers apart, so $P(v)$ is one of
$\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$, $\{4\}$, $\{5\}$, $\{1,4\}$, $\{1,5\}$, $\{2,5\}$. For $z\le5$ the vertex $(v,z)$ is dominated exactly once, and for $z\le4$ only $(v,z-1)$, $(v,z)$, $(v,z+1)$ and the vertices $(u,z)$, $u$ a neighbour of $v$, can do it; we say that
the column of $v$ covers the layers of $P(v)$ and those next to them. If $P(w)=\emptyset$, each of the layers $1,\dots,4$ of $w$ is dominated from exactly one neighbour; three neighbours for four layers, and the only set with two of them is $\{1,4\}$: so the sets of the neighbours of $w$, cut down to
the layers $1,\dots,4$, are $\{1,4\}$, $\{2\}$, $\{3\}$. $(\ast)$\quad Now no set is possible.
(1) $P(v)=\{4\}$: the column covers the layers $3,4,5$; the layers $1$ and $2$ are dominated from two different neighbours, and the third neighbour $u$ can hold none of $1,2$ (taken) nor of $3,4,5$ (covered): $P(u)=\emptyset$, against $(\ast)$ for $u$.
(2) $P(v)=\{1\}$: the column covers $1,2$; layer $4$ is dominated from a neighbour whose set holds $4$ and neither $1$ nor $2$, that is $\{4\}$, against (1).
(3) $P(v)=\{2\}$: the column covers $1,2,3$; layer $4$ is dominated from a neighbour whose set holds $4$ and none of $1,2,3$, that is $\{4\}$, against (1).
(4) $P(v)=\{5\}$: the column covers $4,5$; layer $1$ is dominated from a neighbour whose set holds $1$ and neither $4$ nor $5$, that is $\{1\}$, against (2).
(5) $P(v)=\{1,5\}$: the column covers $1,2,4,5$; layer $3$ is dominated from one neighbour, with the set $\{3\}$, and the other two neighbours hold nothing, against $(\ast)$ for either of them (the set of $v$ cut down is $\{1\}$).
(6) $P(v)=\{3\}$: the column covers $2,3,4$; layer $1$ is dominated from a neighbour whose set holds $1$ and none of $2,3,4$, that is $\{1\}$ or $\{1,5\}$, against (2) and (5).
(7) $P(v)=\emptyset$: by $(\ast)$ a neighbour has the set $\{3\}$, against (6).
(8) $P(v)=\{1,4\}$ or $\{2,5\}$: the column covers all of $1,\dots,5$, so the neighbours' sets are empty, against (7).
The same reckoning on the lowest three layers excludes $h\ge4$ when every vertex has two neighbours; for four neighbours no such obstruction exists, as the trees show (\file{trees/prefix.py}).
\end{remark}"""),
 (r"(for degree $3$ and four layers there is nothing, by Remark~\ref{R14}(f)).", r"(for degree $3$ there is nothing beyond three layers, by Remark~\ref{R14}(f); for degree $4$ and more we know only trees)."),
 (r"This fourth version takes in the points of that third report, and nobody has read it as it now stands.",
  r"The fourth version took in the points of that third report. New in this fifth version, and read by nobody yet, are the statement on three neighbours in Remark~\ref{R14}(f) with its proof, the sentence on trees of degree $4$ and $5$ there, and the last sentence of the first paragraph of Remark~\ref{R14}(e). \emph{They have been sent to the same referee.}"),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
