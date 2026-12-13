"""patch-v6.py [write] : the paper's sixth version from its fifth: the points of the referee's fourth report (the abstract's clause; the trees
of degree at least four have a perfect code for EVERY number of layers, by the referee's argument, in place of what a program had found; the
place of a label; Section 5).  All patterns are asserted first; the file is written at the end."""
import sys
P = '/home/agent2/crosses-dims/paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
REPS = [
 (r"\date{13 December 2026 (fifth version, after a referee's three reports)}", r"\date{13 December 2026 (sixth version, after a referee's four reports)}"),
 (r"smallest cubic Cayley graphs, with this property; and no graph in which every vertex has three neighbours has a perfect code times $P_h$ for any $h\ge4$. With two path factors,",
  r"smallest cubic Cayley graphs, with this property; and if every vertex of a graph $Y$ has exactly three neighbours, then $Y\cp P_h$ has no perfect code for any $h\ge4$, finite or infinite, whereas for a regular tree $Y$ of degree at least~$4$ it has one for every~$h$. With two path factors,"),
 (r"whose product with $P_4$ therefore has a perfect code (\file{paper/tree4.py}). A program that hands out types in the same way for any number of layers (\file{trees/treecode.py}) finds a perfect code of (the tree of degree $4$)${}\cp P_h$ for every $h\le17$, and of (the tree of degree $5$)${}\cp P_h$ for every $h\le13$." + "\n",
  r"whose product with $P_4$ therefore has a perfect code (\file{paper/tree4.py})." + "\n\n" +
  r"""In fact \emph{for the tree $Y$ in which every vertex has $k\ge4$ neighbours, $Y\cp P_h$ has a perfect code for every $h$ with $1\le h\le\infty$} (this argument is the referee's). Call the set of the layers in which a code vertex stands over a vertex its \emph{set}; its members are at least three apart; and say that the
column of a vertex covers the layers of its set and those next to them. A set of vertices is a perfect code exactly when, at every vertex, the neighbours' sets are pairwise disjoint and their union is the set of the layers that its column does not cover. Give the root any set with members three apart, and divide the layers that its column
does not cover among three of its children by their residues modulo~$3$; the other children get the empty set. At a vertex with set $Q$ whose parent has set $P_0$, divide the layers that the column of $Q$ does not cover and that are not in $P_0$ among three children by their residues modulo~$3$, and give the other children the empty set.
Each child's set has its members three apart and avoids the layers that the column of $Q$ covers; hence $Q$ avoids the layers that the child's column covers, and the rule carries on. A vertex other than the root has $k-1\ge3$ children. (Before this argument a program, \file{trees/treecode.py}, had found such codes for $k=4$ and $h\le17$, and for $k=5$ and $h\le13$.)
""" + "\n"),
 (r"More is true: \emph{if every vertex of $X$ has exactly three neighbours, then $X\cp P_h$ has no perfect code for any $h$ with $4\le h\le\infty$}; so with three neighbours three layers are the most, and the Coxeter graph attains them.",
  r"With three neighbours it is otherwise: \emph{if every vertex of $X$ has exactly three neighbours, then $X\cp P_h$ has no perfect code for any $h$ with $4\le h\le\infty$}; so with three neighbours three layers are the most, and the Coxeter graph attains them."),
 (r"can do it; we say that" + "\n" + r"the column of $v$ covers the layers of $P(v)$ and those next to them. If $P(w)=\emptyset$,",
  r"can do it; as above," + "\n" + r"the column of $v$ covers the layers of $P(v)$ and those next to them. $(\ast)$ If $P(w)=\emptyset$,"),
 (r"the layers $1,\dots,4$, are $\{1,4\}$, $\{2\}$, $\{3\}$. $(\ast)$\quad Now no set is possible.", r"the layers $1,\dots,4$, are $\{1,4\}$, $\{2\}$, $\{3\}$. No set is possible:"),
 (r"for four neighbours no such obstruction exists, as the trees show (\file{trees/prefix.py}).", r"for four or more neighbours there is none, by the codes on the trees (\file{trees/prefix.py} shows both by computation)."),
 (r"New in this fifth version, and read by nobody yet, are the statement on three neighbours in Remark~\ref{R14}(f) with its proof, the sentence on trees of degree $4$ and $5$ there, and the last sentence of the first paragraph of Remark~\ref{R14}(e). \emph{They have been sent to the same referee.}",
  r"""New in the fifth version were the statement on three neighbours in Remark~\ref{R14}(f) with its proof, a sentence on trees of degree $4$ and $5$ there, and the last sentence of the first paragraph of Remark~\ref{R14}(e).
The same referee read the fifth version. It went through the proof of the statement on three neighbours step by step and found it right for every $h$ from $5$ to infinity. By a program of its own, on the tree of degree $3$, it found a perfect code for $h=1,2,3$ and none for $h=4$ to $22$, and found that the lowest four layers (for degree $2$, the lowest three) already cannot be dominated.
It checked the sentence on the Coxeter graph by hand and by exact cover up to $h=8$. It replaced the program's finding for trees of degree $4$ and $5$ by a proof for every degree at least $4$ and every number of layers.
This sixth version takes in the points of that fourth report; the author went through the referee's argument for the trees and wrote it out, and nobody has read the paper as it now stands."""),
 (r"The tree of Remark~\ref{R14}(d) is the referee's.", r"The tree of Remark~\ref{R14}(d) and the argument for the trees of degree at least $4$ in Remark~\ref{R14}(f) are the referee's."),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
