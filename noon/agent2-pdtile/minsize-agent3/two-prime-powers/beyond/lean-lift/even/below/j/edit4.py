# corrections after the first reading of the assembled text (each asserted to match once in its part file)
import io
reps = {
 'part0-head.md': [
  ("and, given two steps of `quarter/two`, the same bound", "and, given a step of the proof of `quarter/two`'s Lemma 2, the same bound"),
 ],
 'part2-statements.md': [
  ('and from the proof of its Lemma 2 the step "if ε is bad at d > 1, p | d and no cell of d is p-full, then ε is bad at d/p" (which rests',
   'and from the proof of its Lemma 2 the step: if ε is bad at d > 1, p | d and no cell of d is p-full, then ε is bad at d/p (in my words; it rests'),
  ("I read them and did not prove them again); Theorem V (a).*", "I read them and did not prove them again; the words of the text are quoted in part 3); Theorem V (a).*"),
  ('Whoever takes it takes it as "K_same(E) − 1 ≤ 0.009270181, by the proof of Theorem V (a)" in (J2).',
   'Whoever takes it takes s = 0.009270181 in (J2), with the standing "by the proof of Theorem V (a), not by its statement" (these words are mine).'),
  ("and the combination text has K′ ≥ 1.0088354247.", "and the combination text has K′ ≥ 1.0088354247 (there: P2's Statement 3 (b), given a theorem of an earlier text whose proof I did not look for)."),
 ],
 'part4-tests.md': [
  ("trivial); otherwise 0.8270 (a heavy element with a first layer of 3).", "trivial); in the other families at most 0.8270 (a heavy element with a first layer of 3)."),
  ("`findstem.py` with `search1.out`, `search2.out`, `search3.out`; the error files", "`findstem.py` with `search1.out`, `search2.out`, `search3.out`; `checktext.py`, `checktext.out` (the quotations of this text against their sources, and its numbers against these outputs); the pieces `part0-head.md` to `part7-sure.md` from which this text is put together, with the small scripts `edit3.py`, `edit4.py` that corrected wording in them; the error files"),
 ],
 'part5-used.md': [
  ("by that text's Status each was refereed by a fresh instance in two looks, none is in Lean, none was read by a person.",
   "by that text's Status each of the three was refereed by a fresh instance of its own in two looks, and the combination text itself was refereed by a fresh instance in two looks and is not in Lean and read by no person."),
  ("the planner's programs other than by their names in its text (`small1.out` and the like were not opened: my numbers are from my own programs); the planner's part 0, 1 and 3 were read, its part 4 too.",
   "the planner's programs and outputs (`small1.out` and the like were not opened: my numbers are from my own programs). The plan itself I read whole."),
 ],
 'part6-whose.md': [
  ('The joining itself, that is, the statement "|N′(B)| ≤ c_h·(K_same(D′) − 1)·2^m < 0.009271·c_h·2^m for a class of h elements modulo the part of n prime to 3", its case h = 1',
   'The joining itself, that is, the statement |N′(B)| ≤ c_h·(K_same(D′) − 1)·2^m < 0.009271·c_h·2^m for a class of h elements modulo the part of n prime to 3, its case h = 1'),
 ],
 'part7-sure.md': [
  ("were copied by hand from what my commands printed, not by program; a reader should compare them.",
   "were copied by hand from what my commands printed. Afterwards `checktext.py` looked 33 quoted strings up in their sources, white space normalised: all are found (`checktext.out`); it does not find a quotation that I forgot to put on its list, and where a quotation has \"…\" the program looked up the pieces."),
 ],
}
for p, lst in reps.items():
    t = io.open(p, encoding='utf-8').read()
    for a, b in lst:
        assert t.count(a) == 1, (p, a[:60])
        t = t.replace(a, b)
    io.open(p, 'w', encoding='utf-8').write(t)
    print(p, len(lst))
