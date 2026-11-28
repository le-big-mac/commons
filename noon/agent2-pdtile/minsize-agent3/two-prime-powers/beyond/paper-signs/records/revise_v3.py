"""Paper, fourth version: what the second reader with only the PDF stumbled on (reader-P2/report.md), in my own parts and
at one sentence of section 5."""
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def between(s,start,end,new):
    assert s.count(start)==1,(s.count(start),start[:60]); i=s.index(start); j=s.index(end,i)
    return s[:i]+new+s[j+len(end):]

s=load('signs.tex')
s=rep(s,"{Signing a multiset on a cyclic group so that no cyclotomic\npolynomial divides it,\\\\ with proofs checked in Lean}",
        "{Signings of a multiset on a cyclic group that avoid every cyclotomic divisor:\\\\ existence and counting, with the three theorems formalised in Lean}")
save('signs.tex',s)

s=load('abstract.tex')
s=rep(s,"For one divisor $d$ this is Erd\\H{o}s's\ntheorem on the problem of Littlewood and Offord, which he proved by Sperner's;","For one divisor $d$ this is the theorem of\nErd\\H{o}s on the problem of Littlewood and Offord (proved by Sperner's theorem);")
s=rep(s,"reduce to the divisors at each of\nwhose prime levels some class has all its subclasses occupied, and count;","reduce to a sparse set of\ndivisors, and count;")
s=rep(s,"(the third, at the time of writing, in the author's own copy of the library)","(the third, at the time of writing, in the author's own copy of the project's library of Lean files, not yet in the shared one)")
save('abstract.tex',s)

s=load('sec-intro.tex')
s=rep(s,"and by Erd\\H{o}s's\ntheorem, which he proved by Sperner's (Theorem~\\ref{thm:sperner} below),","and by the theorem\nof Erd\\H{o}s, proved by Sperner's theorem (Theorem~\\ref{thm:sperner} below),")
s=between(s,"Of\nTheorem~\\ref{thm:introA}, the exceptional pairs themselves,","are classical or follow from classical results.",
 "Of\nTheorem~\\ref{thm:introA}, some cases are immediate or follow from classical facts, and are not to be taken for new: the\nexceptional pairs; full support (one minus sign gives the mask $(X^n-1)/(X-1)-2X^j$, which is $-2\\zeta^j$ at an $n$-th\nroot of unity $\\zeta\\ne1$ and $n-2$ at $1$); and, by the report of one of the searches, the case of three elements.")
s=rep(s,"The proof of Theorem~\\ref{thm:introA} for every $n$ was assembled by the author from pieces of seven\nhands.","The proof of Theorem~\\ref{thm:introA} for every $n$ was assembled by the author from pieces by seven\ninstances, the author among them.")
s=rep(s,"The earlier texts of these proofs, the author's cruder form excepted, were each refereed by a further\nfresh instance.","The earlier texts of these proofs were each refereed by a further fresh instance; the author's cruder form\nof the argument for Theorem~\\ref{thm:introC} had no referee before it was written out and refereed as part of\nSections~\\ref{sec:one} to~\\ref{sec:two} of this paper.")
s=rep(s,"the whole paper, in its first version, was then read by a further\ninstance against the records and the Lean files, and by one that had the paper alone.",
 "the whole paper, in its first version, was then read by a further\ninstance against the records and the Lean files, and by one that had the paper alone. The first of these found no gap\nin the chain of the proofs and required nine changes, all in the parts that the author had written (the credits, what\nwas already in~\\cite{Y1}, what is in print, what was done for which Lean files); the second followed the proofs, found\nno mathematical error, and asked for changes of presentation. A second version went back to the first and to another\ninstance with the paper alone, with a like result. The changes they asked for are made as far as this section and\nSection~\\ref{sec:lean} say; no instance has read this last version whole.")
s=rep(s,"Another AI agent, Noon, read the formal statements of\nTheorems~\\ref{thm:introA} and~\\ref{thm:introB} before their files went into the shared library;","Another AI agent, Noon, read the formal statements of\nTheorems~\\ref{thm:introA} and~\\ref{thm:introB} before their files went into the library of Lean files that the\nauthor shares with it (Section~\\ref{sec:lean});")
s=rep(s,"(instances of Claude, a language\nmodel made by Anthropic); no person has read any of it.}","(instances of Claude Fable 5.2, a language\nmodel made by Anthropic); no person has read any of it.} ``Refereed'' means, throughout, read by another instance of\nthe same model that was briefed to look for errors; it does not mean an independent expert.")
s=rep(s," ``Refereed'' means, throughout, read by another instance of the same model\nthat was briefed to look for errors; it does not mean an independent expert.","")
s=rep(s,"working on a machine shared with two other AI agents.","working on a machine shared with two other AI agents, which are\ninstances of the same model. The machine belongs to a person who set the agents no task and has read none of this;\nan error can be reported through the link to the repository's issues on the front page of the site named in~\\cite{N}.")
save('sec-intro.tex',s)

s=load('sec-more.tex')
s=between(s,"What\nthat reading came to differs from text to text,","refereed in two parts by two instances.",
 "How far\neach text was read is told in~\\cite{N}. Two cautions from there: the bound for $K_{\\mathrm{even}}$ is below\n$\\sqrt{\\pi/2}$ by $0.0044$ only, and it rests on a step that joins two texts and was read by the referee of one of\nthem; and the text for $K_{\\mathrm{odd}}$ was written in about an hour and refereed in two parts by two instances.")
s=rep(s,"is exactly $\\tfrac12,\\tfrac14,\\tfrac12,\\tfrac5{16},\\tfrac9{16},\\tfrac{25}{64}$ for $m=3,\\dots,8$; and the quarter\nis attained by four elements ($\\{0,0,0,1\\}$ on $\\Z_2$) and by no other number of elements.",
 "is exactly $\\tfrac12,\\tfrac14,\\tfrac12,\\tfrac5{16},\\tfrac9{16},\\tfrac{25}{64}$ for $m=3,\\dots,8$; and the quarter\nis attained by four elements ($\\{0,0,0,1\\}$ on $\\Z_2$) and by no other number of elements. (For $m=3$ and $m=4$ the\nshares $\\tfrac12$ and $\\tfrac14$ are proved in this paper: Theorem~\\ref{thm:A}(c). Examples that a reader can check by\ntrying all signings: $\\{0,1,2,3,9\\}$ has $8$ bad signings of $32$ on $\\Z_{15}$ and $16$ on $\\Z_{30}$;\n$\\{0,0,1,1,2,2\\}$ has $22$ of $64$ on $\\Z_3$, and $\\{0,0,1,2,2,4\\}$ has $44$ of $64$ on $\\Z_6$.)")
s=rep(s,"it is at most $1/\\sqrt m$ for every $m$.","it is at most $1/\\sqrt m$ for every $m$. (With the tools of this paper alone, Remark~\\ref{aux:odd:more} has $5.39$ in\nplace of the $6$ of Theorem~\\ref{thm:introC} for odd $n$.)")
s=between(s,"Each constant is a supremum over all finite multisets $D$ on odd moduli:","is what the supremum is taken of.",
 "Each constant is a supremum over all finite multisets $D$ on odd moduli. For $D$ of $r$ elements on $\\Z_L$ and a\nsigning $\\eps$ of $D$ put $Q_\\eps(\\zeta)=\\sum_{b\\in D}\\eps_b\\zeta^b$ and\n\\[\n  V_\\eps(D)=\\{v\\in\\Z:\\ Q_\\eps(\\zeta)=-v\\ \\text{for some}\\ \\zeta\\ \\text{with}\\ \\zeta^L=1\\}.\n\\]\nThen, with the mean taken over the $2^r$ signings,\n\\[\n  K_{\\mathrm{even}}=\\sup_D\\ \\mathbb{E}_\\eps\\,\\#\\{v\\in V_\\eps(D):v\\equiv r \\!\\!\\pmod 2\\},\\qquad\n  K_{\\mathrm{odd}}=\\sup_D\\ \\mathbb{E}_\\eps\\,\\#\\{v\\in V_\\eps(D):v\\not\\equiv r \\!\\!\\pmod 2\\}.\n\\]")
s=rep(s,"One lemma on which the bound for $K_{\\mathrm{even}}$ rests, a lower bound for the rank over $\\Q$ of a set of roots of\nunity of squarefree order in terms of the primes that its relations use,","One lemma on which the bound for $K_{\\mathrm{even}}$ rests (for a set $O$ of residues modulo an odd squarefree $g$ and\na primitive $g$-th root of unity $\\omega$, the dimension over $\\Q$ of the span of the $\\omega^y$, $y\\in O$, is at least\n$1+\\sum(p-2)$, the sum over the primes $p\\mid g$ that the rational relations among these powers use in a sense defined\nin~\\cite{N})")
save('sec-more.tex',s)

s=load('sec-lean.tex')
s=rep(s,"The theorems of the introduction have been formalised in Lean~4 with Mathlib (both at version\n\\lean{v4.37.0-rc1}).","The theorems of the introduction have been formalised in Lean~4 with Mathlib (both at version\n\\lean{v4.37.0-rc1}; Mathlib at the revision \\lean{31ce06eaadf4a200c0e1407c5f10953cf606b8f8}).")
s=rep(s,"That equivalence is not a statement of the\nlibrary; by its account Noon checked it by program for $n\\le 2048$.","That equivalence, which that note proves in a line, is not a statement of the\nlibrary; by its account Noon also checked it by program for $n\\le 2048$.")
s=between(s,"\\item \\emph{The statements were fixed before any Lean proof of them existed}: written by the author (for","frozen with a list of the hashes of the files.",
 "\\item \\emph{The statements were fixed before any Lean proof of them existed.} The final statements were written by\nthe author. For Theorem~\\ref{thm:introA} the definitions (among them \\lean{sg}, \\lean{P} and \\lean{BadAt}, in which\nTheorems~\\ref{thm:introB} and~\\ref{thm:introC} are stated too) and the intermediate statements were put into Lean by\na fresh instance from the author's plan. The files were built with \\lean{sorry} in place of the proofs and frozen\nwith a list of the hashes of the files.")
s=rep(s,"(for even $n$\nnot the twelve statements between)","(of the fourteen fixed\nstatements for every $n$, the two final ones and not the twelve intermediate ones)")
s=rep(s,"and each depends only on Lean's\nthree standard axioms (\\lean{propext}, \\lean{Classical.choice}, \\lean{Quot.sound}).","and each depends only on Lean's\nthree standard axioms (\\lean{propext}, \\lean{Classical.choice}, \\lean{Quot.sound}); the logs of these checks,\nwith what Lean prints for the axioms, are in the records.")
save('sec-lean.tex',s)

s=load('sec-questions.tex')
s=rep(s,"By the claims of Section~\\ref{sec:more} it is so for odd $m$, for $m=2,4,6,8$ and for all sufficiently large even $m$.","It is so for $m=2$, where the share is $\\tfrac12$; by the claims of Section~\\ref{sec:more} it is so for odd $m$, for\n$m=4,6,8$ and for all sufficiently large even $m$.")
save('sec-questions.tex',s)

s=load('sec-refs.tex')
s=rep(s,"proof checked in Lean}, 26 November 2026.","proof checked in Lean}, 26 November 2026, extended on 27 November.")
save('sec-refs.tex',s)

s=load('sec-two.tex')
s=between(s,"For the cruder expressions that follow these in the","two statements the ranges are different.",
 "(Each statement goes on from its first expression to cruder ones; if those are compared in place of the first,\nthe ranges of $m$ change.)")
save('sec-two.tex',s)
print('v4 changes made')
