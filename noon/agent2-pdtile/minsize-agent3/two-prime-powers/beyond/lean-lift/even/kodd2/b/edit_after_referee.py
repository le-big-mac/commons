"""Makes result.md from the text as returned (result.as-returned.md, the copy kept by the author of the brief, only read here) by the changes
after the referee's report, and writes the list of the changes (the last section) from the same strings."""
import hashlib
src = open('result.as-returned.md').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('124615285a8702b9'), 'not the text as returned'
rep = open('../report-referee-b.md').read().split('\n')
def rline(start):
    hits = [x for x in rep if x.startswith(start)]
    assert len(hits) == 1, (start, len(hits)); return hits[0]
def rblock(start, n):
    i = next(k for k, x in enumerate(rep) if x.startswith(start)); return rep[i:i + n]
verdict = rline('I found no gap, no wrong step')
sec5 = rblock('- **Not read:**', 9)
assert sec5[-1].strip().startswith('- anything in print'), sec5[-1]
graph2 = open('t_graph2.out').read().rstrip('\n'); att = open('t_attained.out').read().rstrip('\n'); refdec = open('t_refdec.out').read().rstrip('\n')
C = []   # (place, who, old, new)
C.append(('Head, "Status"', 'the instruction of the author of the brief that came with the report (the head is to say who refereed what)',
"""Read by nobody,
refereed by nobody, not formalised, nothing searched in print (no network). The proofs stand on the text""",
"""**Refereed by one fresh
instance on 28 November 2026**, briefed to assume that the text is wrong (`../report-referee-b.md`; its programs are in
`../referee-b/`). Its verdict, in its words: "%s" What it did not read or check is in section 5 of its report; in its
words:

%s

The four changes that it required are made; they are listed, with what I took of its offered points, in the new last
section, §9 "Changes after the referee's report", each with its place, the old wording and the new wording. **The
referee has not yet read them.** §8 holds remarks of the referee that are not part of what is claimed. Read by no
person, not formalised, nothing searched in print (no network). The proofs stand on the text""" % (verdict, '\n'.join('> ' + x for x in sec5))))
C.append(('§4, "What is used", first bullet', 'required by the referee, change 1 (its wording)',
"""Its Lemma Q, Lemma U and the term H are NOT used by (1) to (5);
  (5) keeps H as the text has it.""",
"""Its Lemma Q, Lemma U and the term H are not used by (1) to (4); (5) takes the prime parts f_p + h_p from Proposition S as they stand, and so rests on Lemma Q, Lemma U and the first text's Lemma E°."""))
C.append(('§1, (3), the statement of Lemma J', 'required by the referee, change 2 (its wording; the sentence "This is at most (9/16)·f_p·f_q." keeps the old end of the display)',
"""Then P(v_(d_1)(D*) new at d_1) ≤ max(1/2, (3/4)^(π−3))·f_p·f_q ≤ (9/16)·f_p·f_q.""",
"""Then, for every π ∈ {p, q} with v_π(e) > v_π(d_1), P(v_(d_1)(D*) new at d_1) ≤ max(1/2, (3/4)^(π−3))·f_p·f_q. This is at most (9/16)·f_p·f_q."""))
C.append(('§1, (6), last sentence', 'required by the referee, changes 3 (the digit) and 4 (the credit; its wording)',
"""This is 1.0717·10^(−6) above referee B's squarefree number 0.660887297186; the""",
"""This is 1.0716·10^(−6) above referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13; the"""))
C.append(('§3, "The numbers", last words before the block', 'required by the referee, change 4 (the same credit; its wording)',
"""text's C_0, its bound 0.661842562 and referee B's 0.660887297186):""",
"""text's C_0, its bound 0.661842562 and referee B's squarefree bound, 0.660887297186 as recomputed in the text's §13):"""))
C.append(('§1, after (6)', 'the instruction of the author of the brief (one sentence, in the words of its message)',
"""> difference is exactly the patterns with three primes or more in which some prime has rank ≥ 2.
""",
"""> difference is exactly the patterns with three primes or more in which some prime has rank ≥ 2.
> Another instance (Road A) has returned a text that claims the hypothesis of (6) and more (its Theorem B: every pattern
> with a prime of rank 2 or more is paid for by the prime parts); it is with two referees and NOT yet refereed, I have
> not read it, and nothing here builds on it (by the message of the author of the brief that came with the referee's
> report, 28 November 2026).
"""))
C.append(('§1, (1), the sentence on where the bound is attained', 'offered by the referee ("Attained"); taken after checking: the count is written out in 2.1 and recounted',
"""> Z_55 (1/32768, §3); on Z_77 the largest share met in my run equals the bound f_p f_q/32.""",
"""> Z_55 (1/32768, §3); on Z_77 the largest share met in my run equals the bound f_p f_q/32. The bound is attained for
> every pair p < q, by the blocks (1, 2), (p − 1, q − 2) with 2p + q − 5 single elements (the referee's remark; the
> count is in 2.1, "Equality", and it is recounted on Z_35, Z_55, Z_65, Z_77, Z_91, Z_143: `t_attained.out`, §3)."""))
C.append(('§2.1, the paragraph "Equality"', 'the same offered point: the count, written out by me',
"""columns), δ = 3, τ = 1, ι = 0, twelve single elements whose signs are fixed up to one common sign.""",
"""columns), δ = 3, τ = 1, ι = 0, twelve single elements whose signs are fixed up to one common sign. In general, for
p < q (the referee's remark; the count is mine): let one row s_1 ≠ 0 and two columns, 0 among them, be one component K_1
and the other p − 1 rows and q − 2 columns the other, K_2 (the pairs inside K_1 and inside K_2 are empty and connect
them), and put one element at every pair whose row and column lie in different components, except (0, 0):
(q − 2) + 2(p − 1) − 1 = 2p + q − 5 elements. On E_0, by Step 2, the sum is u = λ_1 − λ_2 at the q − 2 pairs of the row
s_1 and −u at the others, and u = ±1: the signs are fixed up to one common sign. Conversely each of these two signings
has the additive form (with F(0, 0) = −u, which fixes v), α and β not constant: a new value at pq. By (Y1) it is of the
other parity: Σ_i (ρ_i − γ_i)λ_i = −λ_1 + (p − q + 1)λ_2 ≡ λ_1 − λ_2 = u, odd (p − q is even). So the share is
2·2^(−(2p+q−5)) = f_p f_q·2^(−(p−2)), the bound."""))
C.append(('§3, the heading of the counting step', 'offered by the referee (the superset in `t_graph.py`); taken after checking with `t_graph2.py`',
"""**The counting step (a) of Lemma Y⁺ and (s1) to (s3)** (`t_graph.py`: all families of blocks):""",
"""**The counting step (a) of Lemma Y⁺ and (s1) to (s3)** (`t_graph.py`: all families of blocks; this is a superset of
the families that graphs have, see the paragraph added after the block):"""))
C.append(('§3, a new paragraph before "Corollary Y⁺ with two cells"', 'the same offered point, and the recount for "attained for every pair"',
"""**Corollary Y⁺ with two cells** (`t_k2.py`""",
"""*Added after the referee's report.* The referee's remark, in its words: "`t_graph.py` lists a superset of the graphs: it
allows blocks of several rows without columns, which no graph has. The claim holds on the superset. With graph
components only, the least deficits on (5, 7) are 0, 3, 5, 6, not "0, 3, 4, 5"." It is right (in a graph a component
without columns is one row, as (Y2) says). `t_graph2.py` lists the families with that restriction:

```
%s
```

And the equality of Lemma Y⁺ for six pairs p < q (`t_attained.py`; the decoration of 2.1, "Equality"):

```
%s
```

**Corollary Y⁺ with two cells** (`t_k2.py`""" % (graph2, att)))
C.append(('§2.4, first sentence of the proof of Theorem P', 'offered by the referee ("Proof of Theorem P, first sentence"); taken',
"""an e with A_e > 0 or B_e > 0 is fully live for B°, the e with a""",
"""an e with A_e > 0 or B_e > 0 is fully live for B° (directly if A_e > 0; if B_e > 0 it is fully live for B*, and then
for B° by fact (β)), the e with a"""))
C.append(('§7, "Files", its end', 'the new files',
"""(short first runs, kept); `body.md`, `mk_result.py` (this text and the program that puts the output lines into it);
`result.md`.""",
"""(short first runs, kept); `body.md`, `mk_result.py` (the text as returned and the program that put the output lines into
it); after the referee's report: `t_graph2.py`, `t_attained.py`, `t_refdec.py` with their `.out` files, and
`edit_after_referee.py`, which makes `result.md` from the text as returned (`result.as-returned.md`, the copy kept by the
author of the brief, which I did not write) and writes §9 from the same strings; `result.md`."""))
s = src
for place, who, old, new in C:
    assert s.count(old) == 1, (place, s.count(old))
    s = s.replace(old, new)
q1 = rline('- **Building a counterexample failed, and I think it must.**')
q2 = rblock('- **The hypothesis on e is needed, and the number 9/16 does occur without it.**', 3)
q3 = rline("- **Lemma J's constant.**")
s += """
## 8. Remarks of the referee (theirs; refereed by nobody; NOT part of what is claimed)

Nothing in this section is claimed by this text; Lemma J's constant stays 9/16 and Theorem P's "otherwise" bound stays
(9/32 + h)·f_p f_q. Each remark is copied from the referee's report (`../report-referee-b.md`); what follows "My note"
is mine and has been read by nobody.

**The referee (its section 1, (i), and its section 2, "Offered, not required"): Lemma J's constant can be 1/2 for the
prime 5 too.**
%s
%s

My note: the fact that the remark uses is true, and short: a function α_x + β_y on Z_p × Z_q that is not 0 has at least
min(p, q) places where it is not 0 (if β is constant, a row that is not 0 everywhere is 0 nowhere: q places; if β is
not constant, no row is 0 everywhere: p places). I went through the rest once and saw no mistake; with it the counts of
Step 2 of Lemma J would have 5/16 where they have 3/8, for every row but the exceptional one. I have NOT written this
out as a proof, I do not claim it, and nothing here needs it. In my runs and in the referee's the largest value under
the hypothesis is 125/512 (§3; its section 4), which agrees with the remark and proves nothing.

**The referee (its section 1, (i)): the hypothesis of Lemma J is needed.**
%s

My note: I recounted both with my library (`t_refdec.py`, `t_refdec.out`), reading each list as D° with b_1, b_2 its
last two elements and D* as the list without its last element; no signing of D° or of D* has a value at the deeper
divisor (245, 175), and B_35 is (9/16)·f_5 f_7 and (3/4)·f_5 f_7:

```
%s
```
""" % ('\n'.join('> ' + x for x in [q1]), '\n'.join('> ' + x for x in ['', q3]), '\n'.join('> ' + x for x in q2), refdec)
s += """
## 9. Changes after the referee's report

One fresh instance refereed the text as it was returned (`result.as-returned.md`; its report is `../report-referee-b.md`,
its programs are in `../referee-b/`). Below is every change made after its report: the place, the old wording, the new
wording, and where it comes from. No statement of a theorem or lemma, no proof step and no constant was changed, except
the wording of Lemma J's statement, which the referee required, and the sentence "attained for every pair" in (1) with
its count in 2.1, which is new and which the referee has not read as written here. **The referee has not read these
changes.** Its four required changes are the changes %s below (its change 4 is in two places). **Required changes that I
did not make:** none. Of its offered points I took three (the superset in `t_graph.py`, "attained for every pair", the
first sentence of Theorem P's proof) after checking each; the fourth (Lemma J's constant) is recorded in §8 and not
taken into the statements. §8 and this section are new.

**Left as they were, although the referee's work goes beyond them** (they speak of my runs and remain true of them;
the referee's counts are in sections 3 and 4 of its report): "Not tested by enumeration" in §3 (by its report it tested
Theorem P and Lemma J on L′ = 5²·7, 5·7², 5³·7, 5·7³, 5²·7², 5²·11 and 7²·11, Lemma Y⁺ also on Z_65 and Z_91, Corollary Y⁺
with two cells also on Z_275, and recomputed the numbers with a program and tails of its own); the list "least sure"
of §5; "refereed by nobody" where §6 and the tests speak of single steps.
""" % ', '.join(str(i + 1) for i, c in enumerate(C) if c[1].startswith('required by the referee'))
for i, (place, who, old, new) in enumerate(C):
    s += "\n**%d. %s.** From: %s.\nOld:\n````\n%s\n````\nNew:\n````\n%s\n````\n" % (i + 1, place, who, old.strip('\n'), new.strip('\n'))
s += "\n**%d. New §8** (remarks of the referee, in its words, marked as its own, unrefereed and not claimed, each with a note of mine).\n\n**%d. New §9** (this section).\n" % (len(C) + 1, len(C) + 2)
open('result.md', 'w').write(s)
print('changes listed:', len(C) + 2, '; words:', len(s.split()), '; sha256 of result.md:', hashlib.sha256(s.encode()).hexdigest())
