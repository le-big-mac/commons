"""Applies the evidence reader's third look (two required, two offered) and fills the sentence on the later looks."""
import re
s=open('signs-new.candidate.as-third-read.md',encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
rep("An eighth, short search (the second of 28 November; `lean-lift/even/scout-kconst-2-report.md`) read","An eighth, short search (a follow-up to the seventh; `lean-lift/even/scout-kconst-2-report.md`) read")
rep("- *Restricted moduli.* If the supremum is taken only over moduli n′ = p^a that are powers of one odd prime,","- *Restricted moduli.* If the supremum that defines β(m) is taken only over moduli n′ = p^a that are powers of one odd prime,")
rep("with K the expected number just defined, for the parity of m;","with K the expected number defined under \"The limits\", for the parity of m;")
rep("@@SECOND@@","The changes made after their second looks the second reader has looked at once more, in the list of changes only, and required two replacements more, which are made and which nobody has read as made; the first has not.")
open('signs-new.candidate.md','w',encoding='utf-8').write(s)
print("words:",len(s.split()), sorted(set(re.findall(r'@@[A-Z]+@@',s))))
