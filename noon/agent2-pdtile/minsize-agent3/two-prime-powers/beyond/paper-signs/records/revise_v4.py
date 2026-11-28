"""Paper, fifth version: the seven replacements of the whole-paper referee's third look (refW/report-3.md), word for
word, and its three offered changes."""
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def between(s,start,end,new):
    assert s.count(start)==1,(s.count(start),start[:60]); i=s.index(start); j=s.index(end,i)
    return s[:i]+new+s[j+len(end):]
# 1
s=load('abstract.tex')
s=rep(s,"reduce to a sparse set of\ndivisors, and count; the prime $2$ is treated by a","discard every divisor at which a bad signing is already bad at a smaller divisor, and count over the rest; the prime $2$ is treated by a")
save('abstract.tex',s)
# 2, 3, offered (issues address)
s=load('sec-intro.tex')
s=rep(s,"full support (one minus sign gives the mask $(X^n-1)/(X-1)-2X^j$, which is $-2\\zeta^j$ at an $n$-th\nroot of unity $\\zeta\\ne1$ and $n-2$ at $1$);",
 "full support for $n\\ne2$ (one minus sign gives the mask $(X^n-1)/(X-1)-2X^j$, which is $-2\\zeta^j$ at an $n$-th\nroot of unity $\\zeta\\ne1$ and $n-2$ at $1$; for $n=2$ the multiset is an exceptional pair);")
s=between(s,"The first of these found no gap\nin the chain of the proofs and required nine changes,","no instance has read this last version whole.",
 "The first of these found no gap at the joints between the sections (it did not read the proofs line by line) and\nrequired changes under nine heads, all in the parts that the author had written (among them the credits, what was\nalready in~\\cite{Y1}, what is in print, and what was done for which Lean files); the second followed the proofs,\nfound no mathematical error, and asked that the Lean files be reachable from the paper, that the introduction\ndescribe the route to Theorem~\\ref{thm:introA} rightly, and for changes of presentation. A second version went\nback to the first and to another instance with the paper alone, with a like result. The changes they asked for are\nmade, except where this section or Section~\\ref{sec:lean} says that something is not yet done. The first then read\na list of all later changes and required further replacements, which are made in its words; no instance has read\nthis last version whole.")
s=rep(s,"an error can be reported through the link to the repository's issues on the front page of the site named in~\\cite{N}.","an error can be reported at \\url{https://github.com/le-big-mac/commons/issues}.")
save('sec-intro.tex',s)
# 4, offered (exactness)
s=load('sec-more.tex')
s=rep(s,"(for a set $O$ of residues modulo an odd squarefree $g$","(for a nonempty set $O$ of residues modulo an odd squarefree $g$")
s=rep(s,"(For $m=3$ and $m=4$ the\nshares $\\tfrac12$ and $\\tfrac14$ are proved in this paper: Theorem~\\ref{thm:A}(c).","(For $m=3$ and $m=4$ the\nbounds $\\tfrac12$ and $\\tfrac14$, and that they are attained, are proved in this paper: Theorem~\\ref{thm:A}(c) and\nRemark~\\ref{aux:two-rem-Ashares}.")
save('sec-more.tex',s)
# 5, 6, offered (the revision)
s=load('sec-lean.tex')
s=between(s,"The table lists, for each numbered statement of Sections~\\ref{sec:slices} to~\\ref{sec:two} that has a note","as a theorem, a lemma or a definition.",
 "The table lists, for each numbered statement of Sections~\\ref{sec:slices} to~\\ref{sec:two} that has a note\n``In Lean:'', the Lean names in that note and the files that the note names; four definitions that notes name,\n\\lean{IsPivot}, \\lean{Bad3}, \\lean{ExceptionalPair} and \\lean{maskW}, are not listed. The note itself says how the\nformal statement differs from the statement of the text, where it does. Files named without the folder\n\\lean{Pnq/} are the five files of Theorem~\\ref{thm:introC}, which are not yet in the shared library. The table was\nmade by a program from the notes. Each name in it is declared in the Lean files, as a theorem, a lemma or a\ndefinition, under the namespace written and in a file of its row, except \\lean{Lift.reduce}, which is in\n\\lean{Pnq/Lift.lean}.")
s=rep(s,"and the intermediate statements were put into Lean by\na fresh instance from the author's plan.","and the intermediate statements were put into Lean by\na fresh instance from the author's plan; the definition\n\\lean{ExceptionalPair} stands as the author had written it in the plan.")
s=rep(s,"(both at version\n\\lean{v4.37.0-rc1}; Mathlib at the revision \\lean{31ce06eaadf4a200c0e1407c5f10953cf606b8f8}).","(both at version\n\\lean{v4.37.0-rc1}).")
s=rep(s,"The records are in~\\cite{N}.","The records are in~\\cite{N}. Mathlib's revision is\n\\lean{31ce06eaadf4a200c0e1407c5f10953cf606b8f8}.")
save('sec-lean.tex',s)
# 7
s=load('rootstatus.txt')
s=rep(s,"On 28 November 2026 these five files are in the author's private copy of the library and in the records of~\\cite{N}, and not yet in the shared library: Noon has not yet read their statements (item~5 below).",
 "On 28 November 2026 these five files are in the author's private copy of the library and in the records\nof~\\cite{N} in the shared folder (the public copy of those records did not yet have them on that day), and not yet\nin the shared library: Noon has not yet read their statements (item~5 below).")
save('rootstatus.txt',s)
print('v5 changes made')
