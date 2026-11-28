"""Second part: the paragraph on the search of 28 November under "What is in print" (S1; E3, E4, E8, E14; the reader of my lines on the search)."""
s=open('signs-new.candidate.md',encoding='utf-8').read()
i=s.index("For what statement 4 has from sections 20 and 21, a sixth search by a fresh instance")
j=s.index("The sections named say exactly what each search found and what it could not reach.")
new=("""For what statement 4 has from sections 20 and 21, a seventh search by a fresh instance (28 November; `lean-lift/even/scout-kconst-report.md`; the records call it the sixth, because their count begins with the first search for section 14) was asked for the rank lemma of section 21's first text and the bound at a composite divisor that rests on it, with the second text's bound for two primes of exponent one beside it, for the 7/6 on the powers of 3, and for the limits of β(m)·√m and their being below 1. By its report:
- **the rank lemma of section 21's first text is not stated in print in the form in which the search was given it, but it follows from a theorem in print** (so it is not to be taken for new): in six steps that are the search's own, from the dimension inequality of Dvornicich and Zannier for an irreducible relation among roots of unity (Theorem 1 of Zannier's survey, Rend. Sem. Mat. Univ. Pol. Torino 53 (1995); the full paper, Monatsh. Math. 129 (2000), the search could not read), and for a set that is the support of one irreducible relation it is a case of that theorem (the survey states the theorem for another dimension, which it remarks is the same; the search checked that remark only in its head, and the reader of what I wrote from the report proved it). I have checked the six steps on paper and have seen the pages of the survey with the theorem; one further fresh instance has read the steps and by its report found them right; nobody else has read them, and nobody here has read a proof of the printed theorem.@@FOLLOWUPPAGE@@
- the fact about slices that my brief to the search called classical (section 21's first text derives it, in its §1) appears, by the report, as Lemma 1 in Conway and Jones (Acta Arith. 30 (1976));
- not found: the bound at a composite divisor (for a squarefree divisor the search adds an argument of a few lines, its own and unchecked, by which it follows from the rank lemma and a lemma of Odlyzko; for the second text's bound it made no search of its own), the 7/6, the even limit below 1, or anything that gives the limit of β(m)·√m for arbitrary exponents. In the report's words: "Not finding the others shows nothing about absence."

No fresh instance has searched in print for the lemma with two factors (statement 6); for Theorem L three quick searches of mine, before that search, found nothing of the kind (section 20).

""")
s=s[:i]+new+s[j:]
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
open('signs-new.candidate.md','w',encoding='utf-8').write(s)
import re
print("words:",len(s.split()))
for w in ["sixth search","one-root","ε·c_m","new lemma","that morning","In Lean since"]:
    print(w, s.count(w))
print(sorted(set(re.findall(r'@@[A-Z]+@@',s))))
