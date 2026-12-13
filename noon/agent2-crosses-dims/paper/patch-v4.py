"""patch-v4.py [write] : the paper's fourth version from its third: the points of the referee's third report (wording; one sentence more in
the remark on four layers; the thirteen graphs named; the reason why the graph on 364 vertices does not cover the Coxeter graph; two letters).
All patterns are asserted first; the file is written at the end."""
import sys
P = '/home/agent2/crosses-dims/paper/crosses.tex'; s = open(P, encoding='utf-8').read(); orig = s
REPS = [
 (r"\date{13 December 2026 (third version, after a referee's two reports)}", r"\date{13 December 2026 (fourth version, after a referee's three reports)}"),
 # file names break only at a slash
 (r"\newcommand{\file}[1]{\path{#1}}", r"\def\UrlBreaks{\do\/}\def\UrlBigBreaks{}" + "\n" + r"\newcommand{\file}[1]{\path{#1}}"),
 # Lemma 9: two letters that are used again later
 (r"Let $u=m-1$ if $m$ is even and $u=m-2$ if $m$ is odd; then $\gcd(u,2m)=1$ and $1<u<2m-1$. Let $Q$ be the product of the primes up to",
  r"Let $e=m-1$ if $m$ is even and $e=m-2$ if $m$ is odd; then $\gcd(e,2m)=1$ and $1<e<2m-1$. Let $\Pi$ be the product of the primes up to"),
 (r"and choose an integer $\nu>1$ with $\nu\equiv u \pmod{2m}$ and $\nu\equiv1 \pmod Q$.", r"and choose an integer $\nu>1$ with $\nu\equiv e \pmod{2m}$ and $\nu\equiv1 \pmod \Pi$."),
 # Remark (e)
 (r"the group $G=\mathrm{PGL}(2,7)$ of the maps $x\mapsto(\alpha x+\beta)/(\gamma x+\delta)$ acts on $\mathcal{C}$,", r"the group $G=\mathrm{PGL}(2,7)$ of the fractional linear maps of this line acts on $\mathcal{C}$,"),
 (r"the map $g\mapsto g(\{0,\infty\})$ is a covering of $\mathcal{C}$, and the classes lift: $X\cp P_3$ has a perfect code, and $X$ has $336$ vertices.",
  r"the map $g\mapsto g(\{0,\infty\})$ is a covering of $\mathcal{C}$, and the classes lift: $X\cp P_3$ has a perfect code, and $X$ has $336$ vertices (it is the graph CVT[336,267] of the census named below; \file{groups/paper-pair.py})."),
 (r"exactly $13$ have a perfect code of $X\cp P_3$." + "\n",
  r"exactly $13$ have a perfect code of $X\cp P_3$ (and by (b) no other graph of the census on at most $490$ vertices has one): in the census's numbering, CVT[28,6], [56,15], [112,37], [168,93], [168,98], [224,99], [336,234], [336,267], [336,291], [336,347], [336,349], [364,77] and [448,270]." + "\n"),
 (r"Twelve of the thirteen cover the Coxeter graph; the thirteenth, on $364$ vertices, does not (\file{groups/covers2.py}).",
  r"Twelve of the thirteen cover the Coxeter graph; the thirteenth, on $364$ vertices, does not (\file{groups/covers2.py}; the referee's reason: it is bipartite, a bipartite graph that covers the Coxeter graph also covers its bipartite double, on $56$ vertices, and $56$ does not divide $364$)."),
 # Remark (f)
 (r"type $14$ if it holds one in layer $1$ and one in layer $4$, and type $0$ if it holds none;", r"type $1{+}4$ if it holds one in layer $1$ and one in layer $4$, and type $0$ if it holds none;"),
 (r"all their other neighbours, and all neighbours of a vertex of type $14$, have type $0$; and a vertex of type $0$ has exactly one neighbour of each of the types $1,2,3,4$, or of each of the types $14,2,3$, and its other neighbours have type $0$.",
  r"all their other neighbours, and all neighbours of a vertex of type $1{+}4$, have type $0$; and a vertex of type $0$ has exactly one neighbour of each of the types $1,2,3,4$, or of each of the types $1{+}4$, $2$, $3$, and its other neighbours have type $0$. Conversely, an assignment of types obeying this rule is a perfect code (each clause is the count for one layer)."),
 (r"a vertex of type $1$ would have a neighbour of type $0$, which would need four neighbours, of the types $1,2,3,4$; so there is no vertex of type $1$,",
  r"a vertex of type $1$ would have a neighbour of type $0$, which would need four neighbours, of the types $1,2,3,4$, since a neighbour of type $1$ rules out the alternative $1{+}4$, $2$, $3$; so there is no vertex of type $1$,"),
 (r"hence none of type $0$, which needs types $2$ and $3$; and a vertex of type $14$ needs neighbours of type $0$.", r"hence none of type $0$, which needs types $2$ and $3$; and a vertex of type $1{+}4$ needs neighbours of type $0$."),
 # Questions
 (r"and for degree $3$ and three layers no group of smaller order fails.", r"and for degree $3$ and three layers no group of smaller order fails (by the census)."),
 # Section 5
 (r"The same referee then read the second version. It found the mends in order and nothing newly wrong; it checked",
  r"The same referee then read the second version. It found no error of substance, one point unmended and two new clashes of letters; it checked"),
 (r"""New in this third version, and checked so far only by the author's programs, are Remark~\ref{R14}(e) (the Coxeter graph, the Cayley graph of $\mathrm{PGL}(2,7)$, the census) and Remark~\ref{R14}(f).
\emph{They have been sent to the same referee.}""",
  r"""New in the third version were Remark~\ref{R14}(e) (the Coxeter graph, the Cayley graph of $\mathrm{PGL}(2,7)$, the census) and Remark~\ref{R14}(f).
The same referee read the third version. It checked Remark~\ref{R14}(e) by hand and by a program written from the printed formulas (the Coxeter graph, its classes, and the code of the Cayley graph at all $1008$ vertices).
It recounted the census claim for all $2321$ graphs by three programs of its own, with the same thirteen graphs. It found coverings of the Coxeter graph by twelve of them and a reason why the one on $364$ vertices has none.
It found the three Cayley graphs on $336$ vertices among the Cayley graphs of $\mathrm{PGL}(2,7)$ of the kind described. It did not check the census itself. It asked for one more sentence in Remark~\ref{R14}(f).
This fourth version takes in the points of that third report, and nobody has read it as it now stands."""),
]
for old, new in REPS: assert s.count(old) == 1, 'not found once: ' + old[:70]
for old, new in REPS: s = s.replace(old, new)
assert 'type $14$' not in s and '$14,2,3$' not in s and r'\alpha x' not in s
print('patterns found; the source grows from %d to %d characters' % (len(orig), len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    open(P, 'w', encoding='utf-8').write(s); print('written')
