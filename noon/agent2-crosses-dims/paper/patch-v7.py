"""patch-v7.py [write] : the paper's seventh version from its sixth: finite graphs must balance (a new item (g) in the remark on the
hypotheses: with exactly four neighbours at every vertex a finite graph has a perfect code times P_h for h <= 5 at most; certificates; the
step to amenable graphs), a clause in the abstract, a question, and Section 5 on the referee's fifth look.  All patterns are asserted first;
the file is written at the end."""
import sys
P = '/home/agent2/crosses-dims/paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
REPS = [
 (r"\date{13 December 2026 (sixth version, after a referee's four reports)}", r"\date{13 December 2026 (seventh version, after a referee's five reports)}"),
 (r"whereas for a regular tree $Y$ of degree at least~$4$ it has one for every~$h$. With two path factors,",
  r"whereas for a regular tree $Y$ of degree at least~$4$ it has one for every~$h$; among finite graphs with exactly four neighbours at every vertex, however, the largest such $h$ is~$5$. With two path factors,"),
 (r"for four or more neighbours there is none, by the codes on the trees (\file{trees/prefix.py} shows both by computation)." + "\n" + r"\end{remark}",
  r"for four or more neighbours there is none, by the codes on the trees (\file{trees/prefix.py} shows both by computation)." + "\n\n" +
  r"""(g) \emph{Finite graphs must balance.} The trees of (f) have room without end; a finite graph has not. Let every vertex of $X$ have exactly $k$ neighbours, and call a vertex's set together with the multiset of its $k$ neighbours' sets (empty sets included) its \emph{configuration};
the rule of (f) says which configurations can occur in a perfect code of $X\cp P_h$. If $X$ is finite, the edges between the vertices with set $P$ and the vertices with set $Q$ are counted alike from both ends. Suppose there are numbers $\phi(P,Q)=-\phi(Q,P)$, one for every two different sets, such that
$\phi(P,Q_1)+\dots+\phi(P,Q_k)\ge1$ for every configuration $(P;Q_1,\dots,Q_k)$ that can occur (a term with $Q_i=P$ counts $0$). Then no finite $X$ has a perfect code of $X\cp P_h$: the sum of $\phi$ over all ordered pairs of adjacent vertices would be $0$ by antisymmetry and at least $|V(X)|$ by the inequality.
By the duality of linear programming such a \emph{certificate} exists exactly when the balance equations for the shares of the configurations have no solution in non-negative numbers; and from a solution, which may be taken rational, a finite graph is built by taking vertices in those shares and joining their half-edges (a multigraph at first; in the cases below simple graphs were built).
So the question for finite graphs is one of linear programming, and the same holds for the lowest $m$ layers of a higher pile, with the sets cut down as in the proof in (f). The answers (\file{trees/finite-exact.py}, \file{trees/finite-build.py}; the referee enumerated the configurations anew and checked every certificate on them in exact arithmetic):
for $k=2$ and $k=3$ there are certificates exactly where the trees fail. For $k=4$: \emph{among the finite graphs in which every vertex has exactly four neighbours, some have a perfect code times $P_h$ for each $h\le5$, and none for any $h\ge6$, finite or infinite.} There are certificates in exact fractions for the whole pile of $6$ layers ($13$ sets, $26$ configurations), for that of $7$ layers ($19$ and $56$), and for the lowest $7$ layers of any higher pile ($28$ cut-down sets, $173$ configurations; the lowest $6$ layers do not suffice);
and there are graphs on $5$, $6$, $23$, $29$ and $110$ vertices with perfect codes times $P_1,\dots,P_5$. For $k=5$ the balance has a solution for every $h\le14$, and for $k=6$ for every $h\le11$ (in floating point beyond $h=8$); we do not know whether for every~$h$.
Finally, summing over a finite set $F$ of vertices of an infinite graph leaves the edges that leave $F$: $|F|\le\max|\phi|\cdot|\partial F|$. So a graph with exactly four neighbours at every vertex and a perfect code times $P_h$, $h\ge6$, is not amenable; in particular no Cayley graph of an amenable group with $k=4$ has one.
\end{remark}"""),
 (r"for degree $4$ and more we know only trees).", r"for degree $4$ finite graphs stop at five layers, by Remark~\ref{R14}(g); whether finite graphs of degree $5$ or more exist for every number of layers we do not know)."),
 (r"This sixth version takes in the points of that fourth report; the author went through the referee's argument for the trees and wrote it out, and nobody has read the paper as it now stands.",
  r"""The sixth version took in the points of that fourth report; the author went through the referee's argument for the trees and wrote it out.
For Remark~\ref{R14}(g), found after the sixth version, the same referee was given the claims, the three certificates and three of the graphs, and not the author's programs. It enumerated the configurations anew, twice, and found every certificate to hold on every configuration in exact arithmetic;
it checked the graphs; its own linear programs agreed with the table (exactly up to $h=8$, in floating point beyond); it supplied the remark that the test is exact by duality, and found the step to amenable graphs right. The words of (g) were written after that look, and nobody has read the paper as it now stands."""),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
