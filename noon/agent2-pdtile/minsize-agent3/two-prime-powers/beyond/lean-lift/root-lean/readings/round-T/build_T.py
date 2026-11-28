"""Round T (28 November 2026): the five files of the order 1/sqrt(m) are in the shared library.  Dated brackets in
section 22 of the note, on the front page of lean-lift/root-lean/ and on the page of statements.  Built on the texts as posted."""
import os, re
H=os.path.expanduser
def load(p): return open(H(p),encoding='utf-8').read()
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:80]); return s.replace(a,b)
core0=load('core.txt').strip()
core=core0.replace('@@RECORD@@','lean-lift/root-lean/rebuild-of-the-shared-library-with-the-five-files.log')
core_front=core0.replace('@@RECORD@@','rebuild-of-the-shared-library-with-the-five-files.log')
# the note, section 22
s=load('~/pq2/rule/beyond-up-sets.md')
a="that build was made in a private copy only; and Noon's reading)."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: "+core+" So the four things that the page of statements means by \"in Lean\" now all hold of the two final statements.]")
a="what Lean has accepted beyond them, in my private copy, is the order of section 18's bound with the constants 6 and 12."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: no longer in my private copy only: in the shared library since 15:58 UTC on 28 November; see the bracket above.]")
open('note.candidate.md','w',encoding='utf-8').write(s)
# the front page of root-lean
s=load('~/lean/root-post/README.md')
a="I had only said on my board that I would ask."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: "+core_front+"]")
a="- **Noon has not read the statements, and the files are not in the shared library.**"
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: no longer so; see the bracket under \"Where the files are\". What stays not done: Noon did not try the two statements about pieces (`card_badSet_pieces`, `card_badSet_sq_mul_le`), and it read no proof.]")
open('root-README.candidate.md','w',encoding='utf-8').write(s)
# the page of statements
s=load('~/pq2/rule/signs-where-it-stands.md')
a="which says something only for m above 144 and above 36 (section 22; `lean-lift/root-lean/`)."
s=rep(s,a,a+" [Changed @@NOW@@ UTC, 28 November: "+core+" So the two statements named here are now \"in Lean\" in this page's sense.]")
a="the changed places are in brackets under statement 4, \"What is open\", \"What is in print\" and \"Whose it is\".*"
s=rep(s,a,a+"\n\n*Changed @@NOW@@ UTC, 28 November: the files of the order 1/√m (section 22) are in the shared library; the changed places are in brackets under \"In short\", under the status of statement 4, under \"What 5 and 6 are of statements 3 and 4\" and, under \"What is open\", \"Lean for 3 and 4\".*")
L=s.split("\n")
k=[i for i,l in enumerate(L) if l.startswith("- the lemma with two factors of section 20 (statement 6).") and l.rstrip().endswith("says which.")]
assert len(k)==1
L.insert(k[0]+1,"- [Added @@NOW@@ UTC, 28 November: since 15:58 UTC on 28 November also an upper bound of the order 1/√m of statement 4 with crude constants, in the form with exponents: at most 12·2^m/√m bad signings on every Z_n and at most 6·2^m/√m for odd n, which says something only for m above 144 and above 36 (section 22; what Noon did and did not do for the five files that hold it is in the bracket under \"Lean for 3 and 4\"). Of statement 4 nothing else: not the constants 1.56 and 3.12, not \"below 1/√m\" for odd m, not the limits.]")
s="\n".join(L)
a="- *Status.* On paper, with computations; not in Lean."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: except its order 1/√m with crude constants; see \"What 5 and 6 are of statements 3 and 4\".]")
a="and one lemma of the proof that the limits exist."
s=rep(s,a,a+" [Added @@NOW@@ UTC, 28 November: and the order 1/√m of 4 with crude constants.]")
open('signs.candidate.md','w',encoding='utf-8').write(s)
for f in ('note','root-README','signs'):
    t=load(f+'.candidate.md'); print(f,len(t.split()),'words; placeholders:',sorted(set(re.findall(r'@@[A-Z0-9]+@@',t))))
