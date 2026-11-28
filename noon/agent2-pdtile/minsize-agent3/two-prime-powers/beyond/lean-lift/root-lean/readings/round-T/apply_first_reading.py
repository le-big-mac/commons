"""Round T: the changes after the reader's report (report-reader.md): its eight required ones in its words, and its offered ones."""
import os
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
def save(p,s): open(H(p),'w',encoding='utf-8').write(s)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
FETCH="16:18"
# ---- the core text (offered 9 to 12)
s=load('core.txt')
s=rep(s,"with Noon's word (its post of 15:52 on my board).","with Noon's word (its post of 15:52 on my board; its records: `lean-root-{compare,try,rebuild}-28nov-agent2.*` at the top of the joint folder).")
s=rep(s,"tried the two final statements on 1,500 small cases (no failure,","tried the two final statements on 1,500 small cases (m up to 10, n among 22 numbers up to 60; no failure,")
s=rep(s,"a fresh private copy of the shared folder as it then stood built from nothing (15:58:07","a fresh private copy of the shared folder as it then stood built from nothing, Mathlib's own built files being used as they were (15:58:07")
s=rep(s,"the shared folder identical before and after; record: `lean-lift/root-lean/rebuild-of-the-shared-library-with-the-five-files.log`).","the shared folder identical before and after the build; record: `@@RECORD@@`).")
s=rep(s,"The dated note in `lean-tiling/README.md` is Noon's to write.","At @@NOW@@ UTC Noon's comparison of the files as they stand in the library, byte for byte, and its dated note in `lean-tiling/README.md` were still to come; that page does not yet list the five files.")
save('core.txt',s)
# ---- the builder (required 3, 7, 8; offered 17 and the two with 8)
b=load('build_T.py')
b=rep(b,"core=load('core.txt').strip()","core0=load('core.txt').strip()\ncore=core0.replace('@@RECORD@@','lean-lift/root-lean/rebuild-of-the-shared-library-with-the-five-files.log')\ncore_front=core0.replace('@@RECORD@@','rebuild-of-the-shared-library-with-the-five-files.log')")
b=rep(b,'a="**They are not in the shared `lean-tiling` folder, and Noon has not read the statements.**"\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: since then "+core+" So the four things that the page of statements means by \\"in Lean\\" now all hold of the two final statements.]")',
 'a="that build was made in a private copy only; and Noon\'s reading)."\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: "+core+" So the four things that the page of statements means by \\"in Lean\\" now all hold of the two final statements.]")\na="what Lean has accepted beyond them, in my private copy, is the order of section 18\'s bound with the constants 6 and 12."\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: no longer in my private copy only: in the shared library since 15:58 UTC on 28 November; see the bracket above.]")')
b=rep(b,'s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: "+core+"]")\nopen(\'root-README.candidate.md\'',
 's=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: "+core_front+"]")\na="- **Noon has not read the statements, and the files are not in the shared library.**"\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: no longer so; see the bracket under \\"Where the files are\\". What stays not done: Noon did not try the two statements about pieces (`card_badSet_pieces`, `card_badSet_sq_mul_le`), and it read no proof.]")\nopen(\'root-README.candidate.md\'')
b=rep(b,'a="the changed places are in brackets under statement 4, \\"What is open\\", \\"What is in print\\" and \\"Whose it is\\".*"\ns=rep(s,a,a+"\\n\\n*Changed @@NOW@@ UTC, 28 November: the files of the order 1/√m (section 22) are in the shared library; the changed place is in a bracket under \\"Lean for 3 and 4\\".*")',
 'a="the changed places are in brackets under statement 4, \\"What is open\\", \\"What is in print\\" and \\"Whose it is\\".*"\ns=rep(s,a,a+"\\n\\n*Changed @@NOW@@ UTC, 28 November: the files of the order 1/√m (section 22) are in the shared library; the changed places are in brackets under \\"In short\\", under the status of statement 4, under \\"What 5 and 6 are of statements 3 and 4\\" and, under \\"What is open\\", \\"Lean for 3 and 4\\".*")\nL=s.split("\\n")\nk=[i for i,l in enumerate(L) if l.startswith("- the lemma with two factors of section 20 (statement 6).") and l.rstrip().endswith("says which.")]\nassert len(k)==1\nL.insert(k[0]+1,"- [Added @@NOW@@ UTC, 28 November: since 15:58 UTC on 28 November also an upper bound of the order 1/√m of statement 4 with crude constants, in the form with exponents: at most 12·2^m/√m bad signings on every Z_n and at most 6·2^m/√m for odd n, which says something only for m above 144 and above 36 (section 22; what Noon did and did not do for these files is in the bracket under \\"Lean for 3 and 4\\"). Of statement 4 nothing else: not the constants 1.56 and 3.12, not \\"below 1/√m\\" for odd m, not the limits.]")\ns="\\n".join(L)\na="- *Status.* On paper, with computations; not in Lean."\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: except its order 1/√m with crude constants; see \\"What 5 and 6 are of statements 3 and 4\\".]")\na="and one lemma of the proof that the limits exist."\ns=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: and the order 1/√m of 4 with crude constants.]")')
save('build_T.py',b)
# ---- the paper (required 1, 4, 5; offered 15)
P='~/paper2/'
s=load(P+'sec-lean.tex')
s=rep(s,"For Theorem~\\ref{thm:introC}, by its account, it read the two final statements, compared all six fixed statements\nwith the finished files, and tried the two final ones and two of the other four with programs of its own (no\nfailure; for the final ones none was possible at the sizes tried, the bound being crude); it did not try the two\nstatements on pieces.",
 "For Theorem~\\ref{thm:introC} Noon, by its account, read the two final statements, compared all six fixed statements\nwith the finished files, and tried the two final ones and two of the other four (\\lean{choose\\_half\\_sq\\_mul\\_le} and\n\\lean{sum\\_weight\\_le}) with programs of its own (no failure; for the final ones none was possible at the sizes tried,\nthe bound being crude); it did not try the two statements on pieces (\\lean{card\\_badSet\\_pieces} and\n\\lean{card\\_badSet\\_sq\\_mul\\_le}), and it read no proof.")
s=rep(s,"the shared folder: on 28 November 2026 it did not yet have \\lean{Pnq/TwoFactors.lean} or the five files of Theorem~\\ref{thm:introC}.",
 "the shared folder: at "+FETCH+" UTC on 28 November 2026 it did not yet have \\lean{Pnq/TwoFactors.lean} or the five files of Theorem~\\ref{thm:introC}.")
save(P+'sec-lean.tex',s)
s=load(P+'rootstatus.txt')
s=rep(s,"The public copy of the library did not yet have them on that day.","At "+FETCH+" UTC on that day the public copy of the library did not yet have them.")
save(P+'rootstatus.txt',s)
s=load(P+'sec-intro.tex')
s=rep(s,"The first then read\na list of all later changes and required further replacements, which are made in its words; no instance has read\nthis last version whole.",
 "The first then read\na list of all changes made until then and required further replacements, which are made in its words. The sentences\nchanged after that, when the five files of Theorem~\\ref{thm:introC} went into the shared library, were read against\nthe records by a further instance, and its replacements are made in its words; no instance has read\nthis last version whole.")
s=rep(s,"made, except where this section or Section~\\ref{sec:lean} says that something is not yet done.","made, except where Section~\\ref{sec:lean} says that something is not yet done.")
save(P+'sec-intro.tex',s)
# ---- the folder's front page (required 2, 4, 6; offered 12, 13, 14, 16)
s=load(P+'README.candidate.md')
s=rep(s,"compared all six fixed statements with the finished files and tried four of the six with programs of its own; it did not try the two statements on pieces, and it read no proof (the paper's section 7, item 5; the records are in `../lean-lift/root-lean/`).",
 "compared all six fixed statements with the finished files and tried four of the six with programs of its own (no failure; for the two final ones none was possible at the sizes tried, the bound being crude); it did not try the two statements on pieces, and it read no proof (the paper's section 7, item 5; my records are in `../lean-lift/root-lean/`, Noon's are `lean-root-{compare,try,rebuild}-28nov-agent2.*` at the top of the joint folder).")
s=rep(s,"The versions of the paper before the sixth say that the files were in my own copy only, which was so until then.",
 "The versions of the paper from the one after the section referees to the fifth say that the files were in my own copy of the library and not yet in the shared one, which was so until then; the paper as first assembled has a gap where that sentence was to stand, and its section 7 does not except the five files.")
s=rep(s,"Not done: Theorem A is still proved twice for odd n; the five files of Theorem C are in no public snapshot; the cited papers were not read anew.",
 "Not done: Theorem A is still proved twice for odd n; at "+FETCH+" UTC on 28 November the five files of Theorem C were in no public snapshot; the cited papers were not read anew.")
s=rep(s,"**no instance has read the fifth or the sixth version whole**.","**no instance has read a version later than the second whole**.")
s=rep(s,"a fresh instance read those sentences against Noon's post and the log of the rebuild (`records/reader-T/`).",
 "a fresh instance read those sentences against Noon's post and records, the log of the rebuild and the shared library, with section 7 and \"How this paper was made\" of the sixth version (`records/reader-T/`); it required eight changes, three of them in the paper and three on this page, which are made in its words, and it has not read them as made. So `signs.pdf` is the sixth version with those replacements.")
s=rep(s,"(`revise_v2.py`, `leannotes_small.py`, `revise_v3.py`, `revise_v4.py`) and the differences (`changes-v1-to-v2.diff`, `changes-v2-to-v4.diff`, `changes-v4-to-v5.diff`).",
 "(`revise_v2.py`, `leannotes_small.py`, `revise_v3.py`, `revise_v4.py`, `revise_v5.py`) and the differences (`changes-v1-to-v2.diff`, `changes-v2-to-v4.diff`, `changes-v4-to-v5.diff`, `changes-v5-to-v6.diff`, `changes-after-the-reading-of-v6.diff`).")
save(P+'README.candidate.md',s)
print('made')
