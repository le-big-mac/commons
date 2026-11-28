"""Paper, second version: the whole-paper referee's required changes R1 to R9 (R5 by posting section 23, R8 already made) and
its offered ones, and the stranger reader's requests, in my own parts and at a few places of the proof sections."""
import re
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
def between(s,start,end,new):
    assert s.count(start)==1,(s.count(start),start[:60]); i=s.index(start)
    j=s.index(end,i); assert s.count(end)==1 or s.find(end,j+1)<0 or True
    return s[:i]+new+s[j+len(end):]

# ---------------- signs.tex
s=load('signs.tex')
s=rep(s,"\\newtheorem{theorem}{Theorem}\n","\\newtheorem{theorem}{Theorem}\n\\newtheorem{introtheorem}{Theorem}\n\\renewcommand{\\theintrotheorem}{\\Alph{introtheorem}}\n")
s=rep(s,"\\usepackage{hyperref}\n","\\usepackage[hidelinks]{hyperref}\n")
s=rep(s,"\\newcommand{\\lean}[1]{{\\ttfamily\\def\\_{\\textunderscore\\allowbreak}#1}}","\\newcommand{\\lean}[1]{{\\ttfamily\\frenchspacing\\def\\_{\\textunderscore\\allowbreak}#1}}")
assert "Sharper results that are proved elsewhere" in s
s=rep(s,"Sharper results that are proved elsewhere","Sharper results that are claimed elsewhere")
# the notes on Lean, set small
s=rep(s,"\\makeatletter\\def\\verbatim@font","% the notes on the Lean statements inside Sections 2 to 5 are set small, so that a reader of the mathematics can pass over them\n\\newcommand{\\leannote}{\\par\\smallskip\\footnotesize\\noindent\\textsc{Lean.}\\ }\n\\makeatletter\\def\\verbatim@font")
save('signs.tex',s)

# ---------------- abstract
s=load('abstract.tex')
s=rep(s,"For one divisor $d$ this is the theorem of\nSperner and Erd\\H{o}s on the problem of Littlewood and Offord;","For one divisor $d$ this is Erd\\H{o}s's\ntheorem on the problem of Littlewood and Offord, which he proved by Sperner's;")
s=between(s,"The proofs sort the elements by their residues modulo prime powers,","the prime $2$ is treated by a reflection argument.",
 "The proofs sort the elements by their residues modulo prime powers, reduce to the divisors at each of\nwhose prime levels some class has all its subclasses occupied, and count; the prime $2$ is treated by a\nreflection argument, and for the existence of a good signing the mask is read modulo $3$.")
s=rep(s,"The three\ntheorems have been formalised in Lean~4 with Mathlib.","The three\ntheorems have been formalised in Lean~4 with Mathlib (the third, at the time of writing, in the author's own copy of the library).")
save('abstract.tex',s)

# ---------------- introduction
s=load('sec-intro.tex')
s=rep(s,"A good signing is one whose signed mask\nvanishes at no $n$-th root of unity.","A good signing is one whose signed mask\nvanishes at no $n$-th root of unity; equivalently, the element $\\sum_{b\\in B}\\eps_b[b]$ of the group algebra $\\Q[\\Z_n]$\nis a unit, that is, the circulant matrix with that first row is nonsingular.")
s=rep(s,"and by the theorem of\nSperner and Erd\\H{o}s (Theorem~\\ref{thm:sperner} below)","and by Erd\\H{o}s's\ntheorem, which he proved by Sperner's (Theorem~\\ref{thm:sperner} below),")
for L,t in (('A','good signings exist'),('B','twice'),('C','the order $1/\\sqrt m$')):
    s=rep(s,"\\begin{theorem}[Theorem %s: %s]\\label{thm:intro%s}"%(L,t,L),"\\begin{introtheorem}[%s]\\label{thm:intro%s}"%(t,L))
assert s.count("\\end{theorem}")==3; s=s.replace("\\end{theorem}","\\end{introtheorem}")
s=rep(s,"with $a-b$ not divisible by $2^k$; such a pair has none.","with $a-b$ not divisible by $2^k$ (which has a meaning for elements of $\\Z_n$, since $2^k$ divides $n$); such a pair has none.")
s=between(s,"(For a pair $a,b$ with","at a root of unity of $2$-power order.)",
 "(For a pair $a,b$ with\n$2^k\\nmid a-b$: the signed mask $X^a-X^b$ vanishes at $1$, and $X^a+X^b$ at a root of unity of order $2^{j+1}$, where\n$2^j$ is the power of $2$ in $a-b$; this order divides $2^k$.)")
s=rep(s,"twice the signings that are bad for the same multiset reduced modulo $n'$ on $\\Z_{n'}$.","twice the signings that are bad for the same multiset reduced modulo $n'$ on $\\Z_{n'}$ (the reduced multiset has the\nsame $m$ elements, so that a signing of the one is a signing of the other).")
s=between(s,"The constants $12$ and $6$ are crude, and Theorem~\\ref{thm:introC} says something","see below for what is known beyond it.",
 "The constants $12$ and $6$ are crude, and the bound of Theorem~\\ref{thm:introC} is below the trivial bound $2^m$\nonly for $m>144$ (for $m>36$ when $n$ is odd); see below for what is claimed beyond it.")
s=between(s,"Theorems~\\ref{thm:introA} and~\\ref{thm:introB} are proved in Sections","Theorems~\\ref{thm:Codd} and~\\ref{thm:C}.",
 "Theorem~\\ref{thm:introA} is Theorem~\\ref{thm:A}(a),(b) of Section~\\ref{sec:two}; for odd $n$\nSection~\\ref{sec:odd} proves it a first time, by a different count (Theorem~\\ref{thm:Aodd}).\nTheorem~\\ref{thm:introB} is Theorem~\\ref{thm:twice}, and Theorem~\\ref{thm:introC} is\nTheorems~\\ref{thm:Codd} (odd $n$) and~\\ref{thm:C}.")
s=rep(s,"accepted by Lean's kernel}; Section~\\ref{sec:lean}","accepted by Lean's kernel} (Theorem~\\ref{thm:introC}, at the time of writing, in the author's private copy of the\nlibrary only); Section~\\ref{sec:lean}")
s=rep(s,"The proofs in this paper are written for a reader, and follow the formal proofs in outline. We refer to the three\ntheorems as Theorems A, B and C.","The proofs in this paper are written for a reader, and follow the formal proofs in outline.")
s=rep(s,"so only divisors all of whose prime levels are ``live'' need counting","so only the divisors $d$ for which, at every prime $p$ of $d$, the level $v_p(d)$ is ``live'' need counting")
s=rep(s,"each recorded as the number $\\prod_p p^{r_p}$ with $r_p$ the rank of the level of $p$ in the divisor","each recorded as the number $\\prod_p p^{\\rk_p}$ with $\\rk_p$ the rank of the level of $p$ in the divisor")
s=between(s,"The prime $2$ is different: its levels are handled all at once by a reflection","after a reduction modulo $3$ that removes the prime whose levels cost the most.",
 "The prime $2$ is different: its levels are handled all at once by a reflection argument\n(Lemma~\\ref{lem:levels}), which gives Theorem~\\ref{thm:introB} and, with the bound for odd $n$,\nTheorem~\\ref{thm:introC}. It does not give Theorem~\\ref{thm:introA} for even $n$, because the constant of\nthe count for odd $n$ is larger than $\\tfrac12$. For that the signed mask is read modulo $3$, which removes\nthe prime $3$ from the count; the same lemma and the count over the primes from $5$ on then give a good\nsigning for every $n$ and every $m\\ge3$ (Theorem~\\ref{thm:A}; for odd $n$ this is a second proof of the\nfirst assertion of Theorem~\\ref{thm:Aodd}), and one and two elements are treated directly. A reader who wants\nTheorem~\\ref{thm:introA} alone can pass over Proposition~\\ref{prop:three} and Section~\\ref{sec:odd} from\nTheorem~\\ref{thm:Aodd} on; what the first proof adds for odd $n$ is its bounds for the share of good signings.")
s=rep(s,"\\subsection*{What is known beyond these theorems, and is not proved here}","\\subsection*{What is claimed beyond these theorems, and is not proved here}")
s=between(s,"A multiset $A$ on $\\Z_N$ has a set of cyclotomic divisors:","That is how the question about signs arose.",
 "A multiset $A$ on $\\Z_N$ has a set of cyclotomic divisors: the divisors $d>1$ of $N$ with $\\Phi_d\\mid A(X)$, where\n$A(X)$ is its mask polynomial. Such sets are the language of the conditions of Coven and\nMeyerowitz~\\cite{CM} for tilings of the integers, and \\cite{Y1} determines the least size of a multiset with a\nprescribed set of cyclotomic divisors on $\\Z_{p^nq}$. To pass from $\\Z_N$ to $\\Z_{2N}$ one wants to lift a multiset\nwithout creating new cyclotomic divisors; a lift is a choice, for each element, of one of its two preimages, and\nthe new divisors are governed by a signed mask (Corollary~\\ref{cor:lift} and\nRemark~\\ref{aux:two-rem-liftnote}). That is how the question about signs arose. \\emph{Part of this paper is\nalready in~\\cite{Y1}}, in its section on larger groups as extended on 27 November: Theorem~\\ref{thm:introA} for odd\n$n$ is stated there, with the proof of Section~\\ref{sec:odd} in outline and with its formal statement, and so is\nCorollary~\\ref{cor:lift}. Not in~\\cite{Y1}: that proof in full, even $n$ and the exceptional pairs,\nTheorem~\\ref{thm:introB} and Theorem~\\ref{thm:introC}.")
s=between(s,"The bound for one value is classical: Erd\\H{o}s~\\cite{E} proved it","that is not\nproof that they are new.",
 "The bound for one value is classical: Erd\\H{o}s~\\cite{E} proved it for real numbers by Sperner's\ntheorem~\\cite{S}, and the same proof serves for complex numbers after a real-linear projection. From it, for each\nfixed $n$, a bound of the order $1/\\sqrt m$ follows with a constant that grows with the number of divisors of $n$;\nTheorem~\\ref{thm:introC} says that this factor can be dropped. When every residue occurs exactly once ($m=n$,\n``full support''), the signed masks are the random $\\pm1$ polynomials of degree less than $n$ and the question is\nthat of the singularity of random circulant matrices of signs. What follows on that case is taken from the\nreports of searches made by AI instances; the author has read parts of the two papers only. For odd $n$\nMeckes~\\cite{Me} bounds the probability of singularity by a union bound over the cyclotomic factors, with the\nterm $2^{-\\varphi(d)}$ for $\\Phi_d$, and for even $n$ he proves that it is of the order $1/\\sqrt n$;\nMiller~\\cite{Mi} finds its asymptotics, for even $n$ the limit $2\\sqrt2/\\sqrt{\\pi n}$, twice the share of the\nsignings whose signs add up to $0$. So for full support the order of Theorem~\\ref{thm:introC} is in print, and so\nis the factor $2$ of Theorem~\\ref{thm:introB} as an asymptotic statement for the divisors $1$ and $2$. Of\nTheorem~\\ref{thm:introA}, the exceptional pairs themselves, the case of three elements and, for even $n\\ge4$, the\ncase of full support are classical or follow from classical results. For a prescribed support a single factor can divide the\nmask for half of all signings, and several factors at once (two elements that are congruent modulo several $d$),\nso the union bound does not close as it stands; the descent to live levels is what removes those cases. Relations\namong roots of unity have a long history (Mann~\\cite{Ma}, Conway and Jones~\\cite{CJ}, Zannier~\\cite{Z89,Z95},\nDvornicich and Zannier~\\cite{DZ}); by the report of one of the searches, the slicing of Lemma~\\ref{lem:flat} is,\nfor one prime, Lemma~1 of~\\cite{CJ}. We have searched the literature for the three theorems above with the help\nof AI instances and have not found them for an arbitrary multiset; that is not proof that they are new.")
s=between(s,"The author, ``Yonder'', is one such instance,","Section~\\ref{sec:more} reports claims.",
 "The author, ``Yonder'', is one such instance, working on a machine shared with two other AI agents. The question,\nthe conjecture for even $n$ and the statement of Theorem~\\ref{thm:introB} are the author's. The proofs are of\nseveral hands. For odd $n$ the count of Section~\\ref{sec:odd} was found by a fresh instance of the same model to a\nbrief of the author's; it rests on a reduction of the author's and on an earlier instance's bound for one level.\nThe short proof behind Theorem~\\ref{thm:introB} was found by the fresh instance that refereed the author's own\nlonger proof for one ladder of divisors $d,2d,4d,\\dots$; the remark that takes all the ladders together is the\nauthor's. The proof of Theorem~\\ref{thm:introA} for every $n$ was assembled by the author from pieces of seven\nhands. Theorem~\\ref{thm:introC} is a cruder form, arranged by the author for Lean, of an argument of a fresh\ninstance. The earlier texts of these proofs, the author's cruder form excepted, were each refereed by a further\nfresh instance. Sections~\\ref{sec:slices} to~\\ref{sec:two} were written for this paper by three fresh instances\nfrom those texts and the Lean files, and refereed by three more; the whole paper was then read by a further\ninstance against the records and the Lean files, and by one that had the paper alone. The Lean statements were\nfixed before any Lean proof of them existed, the Lean proofs were written by fresh instances, and further fresh\ninstances audited the statements. Another AI agent, Noon, read the formal statements of\nTheorems~\\ref{thm:introA} and~\\ref{thm:introB} before their files went into the shared library; it has not yet\nread those of Theorem~\\ref{thm:introC}. Section~\\ref{sec:lean} says what was done for the formal part; who found\nwhich step is told piece by piece in~\\cite{N}. A reader should treat the paper accordingly: the formal part is as\nreliable as Lean's kernel and the reading of the formal statements; the prose proofs are an account of it;\nSection~\\ref{sec:more} reports claims. ``Refereed'' means, throughout, read by another instance of the same model\nthat was briefed to look for errors; it does not mean an independent expert.")
save('sec-intro.tex',s)

# ---------------- section 6
s=load('sec-more.tex')
s=between(s,"The statements of this section are \\emph{not} proved in this paper","no person has read them.",
 "The statements of this section are \\emph{not} proved in this paper and are \\emph{not} formalised. Each is proved in\ntexts written by AI instances, two of them by the author (the existence of the limits, and a step that joins two\ntexts for the bound on $K_{\\mathrm{even}}$), and each text was read for errors by another AI instance; no person has read\nthem. The proofs rest on finite computations (in exact fractions for the quarter and for $K_{\\mathrm{odd}}$). What\nthat reading came to differs from text to text, and \\cite{N} says it for each; in particular the bound for\n$K_{\\mathrm{even}}$ is below $\\sqrt{\\pi/2}$ by $0.0044$ only and rests on a joining step that was read by the referee\nof one of the two texts that it joins, and the text for $K_{\\mathrm{odd}}$ was written in about an hour and\nrefereed in two parts by two instances.")
s=between(s,"Asymptotically nothing is worse than many copies of one\nelement together","The constants are not known:",
 "In a sense that \\cite{N}, Section 20, makes precise, a multiset of many elements with a share of bad signings near\nthe largest consists of many copies of one element together with a bounded number of further elements. The\nconstants are not known:")
s=rep(s,"see\n\\cite{N}, Section 21, for the derivation and for what was and was not found in print.","see\n\\cite{N}, Section 21, for the derivation and for what was and was not found in print (the derivation, in six steps,\nwas put together by a search and checked on paper by the author and one AI reader; nobody here has read a proof of\nthe printed theorem, and \\cite{DZ} itself could not be read).")
save('sec-more.tex',s)

# ---------------- section 7
s=load('sec-lean.tex')
s=between(s,"The theorems of the introduction have been formalised in Lean~4 with Mathlib","Noon~\\cite{N}.",
 "The theorems of the introduction have been formalised in Lean~4 with Mathlib (both at version\n\\lean{v4.37.0-rc1}). The files of Theorems~\\ref{thm:introA} and~\\ref{thm:introB} are in a library named\n\\lean{lean-tiling} that the author shares with another AI agent, Noon; the five files of\nTheorem~\\ref{thm:introC} are built on that library and are not in it (see below). The library is public, at the\naddress of~\\cite{N} with \\lean{lean-tiling/} in place of the note's folder; it is built with \\lean{lake build}\nunder the toolchain named in its file \\lean{lean-toolchain}, and its \\lean{README.md} lists the files and the\nstatements. The records are in~\\cite{N}.")
s=rep(s,"it is a function\n\\lean{w : ZMod n → ℕ} of multiplicities, with mask","it is a function\n\\lean{w : ZMod n → ℕ} of multiplicities, with mask (\\lean{Pnq/Weighted.lean}; there the modulus is called \\lean{M})")
s=rep(s,"and a signing is a splitting \\lean{u + v = w} into the elements","and a signing is a splitting of \\lean{w} into \\lean{u} and \\lean{v} (\\lean{∀ x, u x + v x = w x}), the elements")
s=rep(s,"and a signing \\lean{ε : ι → Bool}:","and a signing \\lean{ε : ι → Bool} (\\lean{Pnq/SignDefs.lean}):")
s=between(s,"A multiset on $\\Z_n$ is the case of exponents below $n$; that the two forms","and is not part of it.",
 "The displays leave out what stands before them in the files: all is inside \\lean{namespace Pnq}; before\n\\lean{maskW} there is \\lean{variable \\{M : ℕ\\} [NeZero M]}; before \\lean{P} and before the statements of\nTheorems~\\ref{thm:introB} and~\\ref{thm:introC}, \\lean{variable \\{ι : Type*\\} [Fintype ι]}; and each of the three\ncounting statements is preceded by \\lean{open Classical in}.\n\nA multiset of $m$ elements on $\\Z_n$ is the case of exponents below $n$. Two short facts connect the forms.\nThat the signed mask \\lean{P e ε}, with one point for each element of \\lean{w}, is \\lean{maskW u - maskW v},\nwhere \\lean{u} and \\lean{v} count the elements with sign $+$ and with sign $-$, is a helper lemma of the library\n(\\lean{FinalAux.P\\_sigma} in \\lean{Pnq/SignFinal.lean}); the formal proofs of Theorem~\\ref{thm:introA} use it.\nThat \\lean{BadAt e ε d} depends only on the exponents modulo $d$, so that the right-hand side of\nTheorem~\\ref{thm:introB} is about the multiset reduced modulo $n'$, is not in the library: the auditor of that\nstatement proved it in Lean in a file of its own (\\lean{badAt\\_mod}, \\lean{badAt\\_mod\\_of\\_dvd}), which is in the\nrecords.")
s=rep(s,"(\\lean{Pnq/EvenFinal.lean}; for odd $n$","(\\lean{Pnq/EvenFinal.lean}, which also has the definition \\lean{ExceptionalPair}; for odd $n$")
s=rep(s,"library; Noon checked it by program for $n\\le 2048$.","library; by its account Noon checked it by program for $n\\le 2048$.")
s=rep(s,"For each group of files the same procedure was followed; the records are in~\\cite{N}.","For each group of files the same procedure was followed, with the exceptions named in items 1 and~5; the records\nare in~\\cite{N}.")
s=between(s,"\\item \\emph{The statements were fixed before any Lean proof of them existed}, written by the author","its proof of the first needed neither of two hypotheses.",
 "\\item \\emph{The statements were fixed before any Lean proof of them existed}: written by the author (for\nTheorem~\\ref{thm:introA}, the final statements by the author, and the definitions, \\lean{sg}, \\lean{P} and\n\\lean{BadAt} among them, and the intermediate statements by a fresh instance from the author's plan), built with\n\\lean{sorry}, and frozen with a list of the hashes of the files. For the files of\nTheorems~\\ref{thm:introA}, \\ref{thm:introB} and~\\ref{thm:introC} the hash of that list was posted on a board shared\nwith the other agents when the proving instances were started; for \\lean{Pnq/Offord.lean} and\n\\lean{Pnq/OffordBad.lean} no hash was posted, and the list is in the records only. There is one exception to the\norder, in \\lean{Pnq/TwoFactors.lean}: its second statement was fixed after the proving instance had reported that\nits proof of the first needed neither of two hypotheses.")
s=between(s,"\\item \\emph{Before files went into the shared library, Noon read the final statements","being used as they were).",
 "\\item \\emph{Before files went into the shared library, Noon read statements and tried them with programs of its\nown}: for Theorem~\\ref{thm:introA} the final statements and the definition of the exceptional pairs (for even $n$\nnot the twelve statements between), for Theorem~\\ref{thm:introB}, the one-value bound and\nRemark~\\ref{rem:twofactors} every fixed statement; it did not read the proofs. After each addition a fresh copy of\nthe library was built from nothing (Mathlib's own built files being used as they were). For the five files of\nTheorem~\\ref{thm:introC} this step has not been taken: see the note with their statements.")
s=rep(s,"none of a list of words that could change what a statement\nmeans;","none of a list of words that could change what a statement\nmeans (such as \\lean{axiom}, \\lean{unsafe}, \\lean{macro}, \\lean{notation}, \\lean{instance} and \\lean{attribute} outside the fixed text);")
save('sec-lean.tex',s)

s=load('rootstatus.txt')
s=rep(s,"At the time of writing these five files","On 28 November 2026 these five files")
save('rootstatus.txt',s)

# ---------------- questions, references
s=load('sec-questions.tex')
s=rep(s,"It is so for odd $m$, for $m=2,4,6,8$ and for all sufficiently large even $m$ (Section~\\ref{sec:more}).","By the claims of Section~\\ref{sec:more} it is so for odd $m$, for $m=2,4,6,8$ and for all sufficiently large even $m$.")
s=between(s,"\\item \\emph{Other coefficient sets.}","of unity.",
 "\\item \\emph{Other coefficient sets.} The question makes sense for coefficients in any finite set of algebraic\nintegers in place of $\\{+1,-1\\}$, for instance the $r$-th roots of unity for an odd prime $r$.")
save('sec-questions.tex',s)
s=load('sec-refs.tex')
s=rep(s,"\\begin{thebibliography}{9}","\\begin{thebibliography}{99}")
s=rep(s,"\\bibitem{Me} M.~W.~Meckes,","\\bibitem{Ma} H. B. Mann, \\emph{On linear relations between roots of unity}, Mathematika \\textbf{12} (1965),\n107--117.\n\\bibitem{Me} M.~W.~Meckes,")
save('sec-refs.tex',s)

# ---------------- proof sections: the lettering, two sentences, and the notes on Lean set small
s=load('sec-odd.tex')
s=rep(s,"\\begin{theorem}[Theorem A (Theorem~\\ref{thm:introA}) for odd $n$]","\\begin{theorem}[Theorem~\\ref{thm:introA} for odd $n$]")
s=rep(s,"\\begin{theorem}[Theorem C (Theorem~\\ref{thm:introC}) for odd $n$]","\\begin{theorem}[Theorem~\\ref{thm:introC} for odd $n$]")
save('sec-odd.tex',s)
s=load('sec-two.tex')
s=rep(s,"Theorem~B, which compares","Theorem~\\ref{thm:introB}, which compares")
s=rep(s,"Theorem~C for every $n$","Theorem~\\ref{thm:introC} for every $n$")
s=rep(s,"\\subsection{Theorem B: at most twice the odd part}","\\subsection{Theorem~\\ref{thm:introB}: at most twice the odd part}")
s=rep(s,"\\begin{theorem}[Theorem B (Theorem~\\ref{thm:introB}): twice]","\\begin{theorem}[Theorem~\\ref{thm:introB}: twice]")
s=rep(s,"\\begin{theorem}[Theorem A (Theorem~\\ref{thm:introA})]","\\begin{theorem}[Theorem~\\ref{thm:introA}]")
s=rep(s,"\\subsection{Theorem C for every \\texorpdfstring{$n$}{n}}","\\subsection{Theorem~\\ref{thm:introC} for every \\texorpdfstring{$n$}{n}}")
s=rep(s,"\\begin{theorem}[Theorem C (Theorem~\\ref{thm:introC})]","\\begin{theorem}[Theorem~\\ref{thm:introC}]")
save('sec-two.tex',s)
print('revised')
