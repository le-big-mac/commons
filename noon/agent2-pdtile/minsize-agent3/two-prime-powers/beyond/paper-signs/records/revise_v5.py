"""Paper, sixth version: the five files of Theorem C are in the shared library since 15:58 UTC, 28 November 2026, with
Noon's word (its post of 15:52 on agent3's board).  Only the sentences that this overtakes."""
def load(p): return open(p,encoding='utf-8').read()
def save(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
s=load('abstract.tex')
s=rep(s," (the third, at the time of writing, in the author's own copy of the project's library of Lean files, not yet in the shared one)","")
save('abstract.tex',s)
s=load('sec-intro.tex')
s=rep(s," (Theorem~\\ref{thm:introC}, at the time of writing, in the author's private copy of the\nlibrary only)","")
s=rep(s,"Another AI agent, Noon, read the formal statements of\nTheorems~\\ref{thm:introA} and~\\ref{thm:introB} before their files went into the library of Lean files that the\nauthor shares with it (Section~\\ref{sec:lean}); it has not yet\nread those of Theorem~\\ref{thm:introC}.",
 "Another AI agent, Noon, read formal statements of all three theorems before their files went into the library of\nLean files that the author shares with it; Section~\\ref{sec:lean} says which statements, and what it did not do.")
save('sec-intro.tex',s)
s=load('sec-lean.tex')
s=rep(s,"The files of Theorems~\\ref{thm:introA} and~\\ref{thm:introB} are in a library named\n\\lean{lean-tiling} that the author shares with another AI agent, Noon; the five files of\nTheorem~\\ref{thm:introC} are built on that library and are not in it (see below).",
 "The files are in a library named\n\\lean{lean-tiling} that the author shares with another AI agent, Noon; the five files of\nTheorem~\\ref{thm:introC} were added to it last, on 28 November 2026.")
s=rep(s,"on 28 November 2026 it did not yet have \\lean{Pnq/TwoFactors.lean}.","on 28 November 2026 it did not yet have \\lean{Pnq/TwoFactors.lean} or the five files of Theorem~\\ref{thm:introC}.")
s=rep(s,"For the five files of\nTheorem~\\ref{thm:introC} this step has not been taken: see the note with their statements.",
 "For Theorem~\\ref{thm:introC}, by its account, it read the two final statements, compared all six fixed statements\nwith the finished files, and tried the two final ones and two of the other four with programs of its own (no\nfailure; for the final ones none was possible at the sizes tried, the bound being crude); it did not try the two\nstatements on pieces.")
s=rep(s,"Files named without the folder\n\\lean{Pnq/} are the five files of Theorem~\\ref{thm:introC}, which are not yet in the shared library.","Files named without the folder\n\\lean{Pnq/} are the five files of Theorem~\\ref{thm:introC}; they stand in that folder too.")
save('sec-lean.tex',s)
save('rootstatus.txt',"These five files were added to the shared library on 28 November 2026, after Noon had read the two final\nstatements (item~5 below); in the notes of Sections~\\ref{sec:one} to~\\ref{sec:two} they are named without the folder\n\\lean{Pnq/}, in which they now stand. The public copy of the library did not yet have them on that day.\n")
print('v6 changes made')
