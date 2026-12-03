# rev2.py -- second pass over the revised source, after reading result.md in place: wording on Theorem V and on (3°).
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = [
("So Theorem V (a), which stands under J's numbers and with them under the smaller table T26, does not stand under these numbers.",
 "So Theorem V (a), which stands under J's numbers and with them under the smaller table T26, is not among what sa takes, by sa's own words (what the texts under sa take in their turn was traced by nobody: part 7)."),
("falls away, and all else of (3\\*) stays but the evenness of (J3), which the step (ii′) takes from R instead; in sa's words (its part 5, of what Lemma J (ii) and Lemma J′ are themselves given): \"@@QSANONE@@\". Of J's text there remain under NP°(m) Lemma J1 (i) and (F2): sa's first sentence has both on the prime power footing, which is under both rows.",
 "falls away, and all else of (3\\*) stays as sa lists it. Of what Lemma J (ii) and Lemma J′ are themselves given sa says (its part 5): \"@@QSANONE@@\". Of (J3) sa takes only the evenness, and for NP°(m) the step (ii′) takes the evenness from R's (H); so of J's text there remain under NP°(m), by what sa says it takes, Lemma J1 (i) and (F2): sa's first sentence has both on the prime power footing, which is under both rows."),
("and of J's text only Lemma J1 (i), (F2) and one line of (J3); not Theorem V of the combination text, which stands under the numbers of the smaller table T26);",
 "and of J's text only Lemma J1 (i), (F2) and one line of (J3); by sa's words not Theorem V of the combination text, which stands under the numbers of the smaller table T26);"),
("what sa takes of J's text, and that Theorem V is not under these numbers;",
 "what sa takes of J's text, and that by sa's words Theorem V is not among it;"),
("Theorem V (a) of the combination text, which stands under T26's numbers, stands under neither statement here; of the three",
 "Theorem V (a) of the combination text, which stands under T26's numbers, is taken by neither statement here (by sa's words; what the texts under sa take was traced by nobody); of the three"),
("that Theorem V is not under sa: found in sa's words, one place.",
 "that sa does not use Theorem V: sa's words, found in one place (what the texts under sa take was traced by nobody)."),
]
for old, new in E:
    assert s.count(old) == 1, (s.count(old), old[:70])
for old, new in E:
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('done')
