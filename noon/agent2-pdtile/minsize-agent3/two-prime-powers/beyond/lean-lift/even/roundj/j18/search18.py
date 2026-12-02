# The searches that sentences of result.md with "no", "none", "names no" rest on (role J18, after the reports:
# referee j18a's change 10 and the coordinator's rule): pattern, file, number of hits; for some, the hits.
import re
ROOT = "/home/agent3/lean/lift-check/even/"
def flat(p): return " ".join(open(ROOT + p, encoding="utf-8").read().split())
T18 = flat("round19/t18/result.final.md")
def show(name, pat, text, ctx=0, mx=6):
    hits = list(re.finditer(pat, text))
    print("SEARCH %s | pattern %r | hits %d" % (name, pat, len(hits)))
    if ctx:
        for mo in hits[:mx]: print("      … " + text[max(0, mo.start() - ctx):mo.end() + ctx] + " …")
    return len(hits)
print("A. Does T18's final text name a form of a row of its table without a value β(r), or with another number in its place?")
show("T18", r"without (the value |the values |the number )?β\(", T18, 90)
show("T18", r"(in (the )?place of|instead of|in its place)[^.;]{0,60}β\(", T18, 90)
show("T18", r"β\(\d+\)[^.;]{0,80}(in its place|in their place|would read|would give)", T18, 90)
show("T18", r"(if|with) β\(\d+\) (were|was|≤|<|at most)", T18, 90)
show("T18", r"(a wrong|another) (value|copy)", T18, 90)
show("T18", r"needs? β\(|need β\(|rests? on β\(", T18, 90)
print("B. A second footing for the clauses of T12's Lemma N12 under Theorem M, in T18's final text")
show("T18", r"footing", T18)
show("T18", r"Exactness", T18)
show("T18", r"Fact E[^.;]{0,120}N12|N12[^.;]{0,160}Fact E", T18, 120)
print("C. The standing of T15's Proposition B′ in T18's final text")
n = show("T18", r"Proposition B′", T18)
show("T18", r"Proposition B′[^.]{0,200}(referee|ADDED|added after)", T18, 60)
print("D. X7 (a modulus that 81 does not divide) in the four final texts and the note's section")
for nm, p in (("T18", "round19/t18/result.final.md"), ("R14a", "rows18/r14a/result.final.md"), ("R10", "rows18/r10/result.final.md"), ("R8", "rows18/r8/result.final.md")):
    show(nm, r"81 (does not|∤)|not (a multiple of|divisible by) 81|81 does not divide", flat(p))
show("the note's section 35", r"81 (does not|∤)|not (a multiple of|divisible by) 81|81 does not divide", " ".join(open("note35.txt", encoding="utf-8").read().split()), 100)
print("E. (last replacements) Does T18's final text apply Remark C18′'s 252 to the last sum of Lemma E666 (7)?")
show("T18", r"168 \+ 252", T18)
show("T18", r"\b550\b", T18, 70)
print("F. (last replacements) Which sentences of the passage on Corollary M′ in T18's second referee's second-look report does T18's final text carry?")
for pat in (r"Corollary M′: holds; a proof as written\.", r"rest on Remark E666′", r"read its proof once", r"81 \| n rests on", r"rests on nothing unrefereed", r"only Theorem M and the proof of Lemma 666", r"The text does not say this", r"all triples of tree shapes", r"\b1120\b", r"\b57476\b"):
    show("T18", pat, T18)
print("G. (last replacements) The sentence that R8 names for the step, in T18's final text")
show("T18", r"5 has no live level", T18)
show("T18", r"has a live level of 5", T18, 110)
print("RESULT search18: printed")
