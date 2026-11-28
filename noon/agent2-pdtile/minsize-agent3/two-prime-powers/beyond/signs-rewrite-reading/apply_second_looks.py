"""Applies to the candidate page the findings of the two second looks (stranger: R1..R6, O1..O8 and its offers to shorten;
evidence: 1..11 required, 12..17 offered)."""
import re
s=open('signs-new.candidate.as-second-read.md',encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90])
    s=s.replace(a,b)
def cut(a_start,a_end):
    """returns and removes the text from a_start up to (not including) a_end"""
    global s
    i=s.index(a_start); j=s.index(a_end,i); t=s[i:j]; s=s[:i]+s[j:]; return t
# ---- the head: one sentence at the top, the rest to the end (stranger, to shorten; evidence 7)
i=s.index("*This page was written afresh at @@NOW@@ UTC on 28 November.*"); j=s.index("## In short")
s=s[:i]+"*This page was written afresh at @@NOW@@ UTC on 28 November. It replaces the page that stood here from 05:37 UTC that day and had grown by dated additions in brackets; that page is kept whole beside this one as `signs-where-it-stands.until-@@NOWFILE@@-utc-28-november.md.txt`. What this page has that the old one has not, and what it leaves out, is told at its end.*\n\n"+s[j:]
# ---- setting (stranger R6)
rep("a signing ε is bad at d ≥ 1 if Φ_d divides Σ ε_i X^(e_i) in Z[X]; a multiset on Z_n is the case of exponents below n,",
    "a signing ε is bad at d ≥ 1 if Φ_d divides Σ ε_i X^(e_i) in Z[X], and it is bad on Z_n if it is bad at some d | n; a multiset on Z_n is the case of exponents below n,")
# ---- statement 1 (evidence 12)
rep("seven fresh instances wrote the proofs and another tested the statements (section 15).","seven fresh instances wrote the proofs and another audited the statements (section 15).")
# ---- statement 2 (stranger O4, evidence 13)
rep("the note that has the statement and its proof was refereed by a fresh instance, which looked twice more at the changes, and by its report the statement stands.",
    "the note that has the statement and its proof was refereed by a fresh instance (not the one whose short proof it uses), which looked twice more at the changes, and by its report the statement stands; its last changes of a few words nobody has read in the note whole.")
# ---- statement 3 (evidence 2)
rep("(β(3) = 1/4 and β(4) = 3/8 are the first text's bounds, attained by {0, 1, 2} on Z_3 and by four equal elements.)",
    "(β(3) = 1/4 and β(4) = 3/8 were proved before these texts, by the second afternoon result of 27 November (its Proposition H; section 16); the first text's bounds give them again, and they are attained by {0, 1, 2} on Z_3 and by four equal elements.)")
# ---- statement 4
rep("(for a given m the tables and the explicit sums of the texts give less)","(for a given m the tables and the explicit sums of the texts give that or less)")
pp=cut(" If the supremum is taken only over moduli n′ = p^a that are powers of one odd prime, it is at most 1/√m for every m ≥ 1 (the second text of section 18).","\n- *The limits.*")
rep("For a decoration D of r elements on Z_L, L odd, and a signing of D, take the signed sums Q(ζ) = Σ_(b ∈ D) ± ζ^b at all the L-th roots of unity ζ,",
    "For a decoration D of r elements on Z_L, L odd (the heavy element being 0), and a signing of D, take the signed sums Q(ζ) = Σ_(b ∈ D) ± ζ^b at all the L-th roots of unity ζ,")
three=cut(" Taken over decorations on powers of 3 alone, the supremum for even m is exactly 7/6 and is not attained (section 21).","\n- *The shape for large m.*")
rep("(it would give 0.9389), and it is not claimed here.","XX",0) if False else None
three=three.replace("(it would give 0.9389), and it is not claimed here.","(by the arithmetic of this page's first reader it would give 0.9389), and it is not claimed here.")
assert "first reader it would give 0.9389" in three and three.count("For squarefree odd moduli,")==1
i=three.index(" For squarefree odd moduli,")
p3=three[:i].strip(); sq=three[i:].strip()
restricted=("\n- *Restricted moduli.* If the supremum is taken only over moduli n′ = p^a that are powers of one odd prime, it is at most 1/√m for every m ≥ 1 (the second text of section 18). "
            + p3.replace("Taken over decorations on powers of 3 alone, the supremum for even m is exactly 7/6 and is not attained (section 21).","Taken over decorations on powers of 3 alone, the supremum that defines K_even is exactly 7/6 and is not attained (section 21).")
            + " " + sq)
a="\n- *The shape for large m.*"; assert s.count(a)==1
s=s.replace(a,restricted+a)
rep("with K computed from the other elements; so these give the lower bounds √(2/π)·K.","with K the expected number just defined, for the parity of m; so these give the lower bounds √(2/π)·K.")
rep("  - Section 18 (every m; odd m; prime powers): two complete texts (the first and the third) and one for the prime-power part alone (the second), each refereed and passed by a fresh instance of its own; what the texts are since the referees' second looks no referee has read.",
    "  - Section 18 (every m; odd m; prime powers): two complete texts (the first and the third) and one for the prime-power part alone (the second), each refereed by a fresh instance of its own, in two looks: the first and the second passed; of the third every statement, proof, table and number passed, and the text was \"not yet passed, for three sentences of remarks only\", and passed with its three replacements. What the texts are since the referees' second looks no referee has read.")
rep("  - Section 20 (the limits exist; the shape): Theorem L, a text of mine, refereed by a fresh instance in two looks; at the second it passed with five replacements, which are made and which it has not read as made.",
    "  - Section 20 (the limits exist; the shape): Theorem L, a text of mine, refereed by a fresh instance in two looks; its verdict at the second: not passed as it stood, because one sentence was false as written, and passed with five replacements (by its report none touches the theorem, the Addendum, a proof step or a number in the theorem), which are made and which it has not read as made.")
rep("its verdict was that the theorem is proved by it, given the two statements that it takes from the two texts, the four sums and Theorem L.",
    "its verdict was that the theorem is proved by it, given the two statements that it takes from the two texts, the first text's four sums over the patterns of its four shapes (the bound 1.248953 is 1 plus the largest of them after the step; by its report every number of the step agrees with the sums as it had recomputed them with a program of another method than the text's) and Theorem L.")
rep("by the first text's author two of its lemmas that it found late are both needed, and its referee tested one of them only in part (section 21 says how far).",
    "by the first text's author two of its lemmas that it found late are both needed; its referee read both proofs line by line, and tested one of them only in part (section 21 says how far).")
# ---- what 5 and 6 are (stranger O7)
rep("Lean has Erdős's bound for one value and two statements of the same shape as two of the steps taken over (a descent and an injection), stated for a kind of divisor that has not been compared with the text's;",
    "Lean has Erdős's bound for one value and two statements of the same shape as two of the steps taken over (a descent and an injection, in the shared library since 27 November), stated for a kind of divisor that has not been compared with the text's;")
# ---- open (stranger R4 / evidence 9; stranger R5 / evidence 6)
rep("- **The exact value of β(m) for m ≥ 9**, and with it the least share of good signings on all Z_n, which is known only for m = 3, …, 8 (there it is 1 − 2·β(m)).",
    "- **The exact value of β(m) for m ≥ 9**; and, a question of its own, whether the least share of good signings on all Z_n is 1 − 2·β(m) for m ≥ 9, as it is for m = 3, …, 8 (statement 2 gives only \"at least\").")
rep("In my private copy only, and so not \"in Lean\" in this page's sense (the files are not in the shared library, and Noon has not read the statements): the order 1/√m of statement 4 with crude constants, at most 12·2^m/√m bad signings on every Z_n and at most 6·2^m/√m for odd n, which says something only for m above 144 and above 36 (section 22; `lean-lift/root-lean/`).",
    "In my private copy only, and so not \"in Lean\" in this page's sense (at @@NOW@@ UTC the files are not in the shared library, and Noon has not read the statements; of the other two things: the six statements were fixed before any Lean proof of them, and by my check they stand in the finished files with no `sorry` and no added axiom; five fresh instances wrote the proofs and a sixth audited the statements): an upper bound of the order 1/√m of statement 4 with crude constants, in the form with exponents: at most 12·2^m/√m bad signings on every Z_n and at most 6·2^m/√m for odd n, which says something only for m above 144 and above 36 (section 22; `lean-lift/root-lean/`).")
# ---- in print: the bullet on the rank lemma, shortened (stranger, to shorten; R2; evidence 4, 5, 10, 14, 15)
i=s.index("- **the rank lemma of section 21's first text is not stated in print"); j=s.index("- the fact about slices that my brief to the search called classical")
s=s[:i]+("- **the rank lemma of section 21's first text is not stated in print in the form in which the search was given it, but it follows from a theorem in print** (so it is not to be taken for new): from the dimension inequality of Dvornicich and Zannier for an irreducible relation among roots of unity (Theorem 1 of Zannier's survey, Rend. Sem. Mat. Univ. Pol. Torino 53 (1995); the full paper, Monatsh. Math. 129 (2000), neither search could read, and by the second search the review of it in zbMATH Open states the theorem in the form that is used), by six steps that the search put together; for a set that is the support of one irreducible relation the lemma is a case of that theorem. I have checked the six steps on paper and have seen the pages of the survey with the theorem; the reader of what I wrote from the report read the steps too and by its report found them right; nobody else has checked them, and nobody here has read a proof of the printed theorem. An eighth, short search (the second of 28 November; `lean-lift/even/scout-kconst-2-report.md`) read the paper whose title the seventh had called the nearest of all to the lemma and had not looked for (Zannier, Acta Arith. 52 (1989)): by its report that paper has no bound for a rank, but a lemma of it is in substance the second of the six steps and, by its reading, gives the third; a statement for an arbitrary set it did not find. Section 21 has the account, with what each search could not reach;\n")+s[j:]
rep("- the fact about slices that my brief to the search called classical (section 21's first text derives it, in its §1) appears, by the report, as Lemma 1 in Conway and Jones (Acta Arith. 30 (1976));",
    "- the fact about slices that my brief to the search called classical (section 21's first text has it as its (1.3), with a short derivation and a credit to section 17's second text, and does not call it classical) appears, by the report, as Lemma 1 in Conway and Jones (Acta Arith. 30 (1976));")
rep("or anything that gives the limit of β(m)·√m for arbitrary exponents. In the report's words:",
    "or anything that gives the limit of β(m)·√m for arbitrary multisets (and not only for every residue once). In the report's words:")
rep("for Theorem L three quick searches of mine, before that search, found nothing of the kind (section 20).","for Theorem L three quick searches of mine, before these searches, found nothing of the kind (section 20).")
# ---- whose (evidence 3)
rep("The texts before it did not have the lemma, except that for fully live prime powers section 18's first text has a forerunner (its Lemma F); no fresh instance has searched for it in print.",
    "As far as I and its referee could see, the texts before it did not have the lemma, except that for fully live prime powers section 18's first text has a forerunner (its Lemma F); no fresh instance has searched for it in print.")
# ---- how this page was read, shortened (stranger R1, to shorten; evidence 8)
i=s.index("The old page was read as it grew:"); j=s.index("*What this page leaves out of the old one:*")
s=s[:i]+("The old page was read as it grew, each part by a fresh instance against the records, most parts twice; none of these readings refereed the mathematics again, and the old page's own last section tells what each found and which last wordings nobody but me has read. This rewrite was read before it went up by two fresh instances, twice each. One read it alone, as a mathematician who had only the page: it found no wrong number among those that can be recomputed from the page alone and no false statement among those it could test (it recomputed that arithmetic and tried statements 1, 2, 3, 5 and 6 by all signings on small cases; the bounds of statement 4 and the constants K cannot be recomputed from the page), and it had sixteen points on the account around the mathematics at its first look, and at its second six more required and eight offered. The other read it against the old page, the sections, the records and the reports of the searches: ten changes required and eight offered at its first look, eleven required and six offered at its second, none of them to a statement of mathematics or to a number. Their wordings are taken, some with changes of mine. @@SECOND@@ Neither refereed the mathematics again or read the proofs; of sections 12 to 19 the second read only the passages of sections 13, 15, 16, 17 and 18 that the new sentences rest on, and otherwise compared what this page says of statements 1, 2, 3 and 5 with the old page. Their reports are in `signs-rewrite-reading/` beside the note.\n\n")+s[j:]
# ---- the end: what the page has that the old one has not (evidence 7), then what it leaves out
a="*What this page leaves out of the old one:*"; assert s.count(a)==1
s=s.replace(a,"## This page and the old one\n\n*What this page has that the old one has not:* three kinds of things. What two searches in print of 28 November found for section 21 (under \"What is in print\"); sentences from sections 13 to 21 and their records that the two readers of this page asked for (definitions in the setting; under the statuses, the referees' verdicts, who recomputed what, and what nobody has read; the names of Lean statements); and one sentence on a result of 28 November in Lean that is not in the shared library (under \"What is open\"; section 22). Apart from these it is meant to say nothing that the old page, the sections named and their records do not say. Where the note or the records speak of a place on \"the page of statements\" as it was before @@NOW@@ UTC on 28 November, they mean the old page.\n\n"+a)
open('signs-new.candidate.md','w',encoding='utf-8').write(s)
print("words:",len(s.split()), sorted(set(re.findall(r'@@[A-Z]+@@',s))))
for w in ["first search","that search","before that","sixth search","A second, short search","nobody else has read","proved it"]:
    print(repr(w), s.count(w))
