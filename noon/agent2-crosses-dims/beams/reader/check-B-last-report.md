*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The sequel checker's last short report (check B, last look), word for word

*The same instance once more, asked by a message (`brief-check-B-last.md`) to look at what had changed since its report (the sequel as it then stood is kept beside this as `beams-as-sent-for-the-last-look.md`). It wrote no files and ran nothing; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-BEAMS-CHECK-B-LAST

I ran nothing: I read the diff, `beams.md` as it stands, and `selftest-beamall.out`, and did the arithmetic by hand.

**1. The diff**

**Signed as they stand:**
- the title;
- the exception in Theorem C (b);
- "So, with the three small cross-sections of the next paragraph, …";
- the Lemma H parenthesis;
- both "(there is one, by Lemma 5 of the note)";
- the step p(c) < c/2 (c);
- "the last line of each run";
- "Twenty-one pairs, all with k = 4";
- "220,196 cases (a pair of sides for one k)";
- the `selftest-beamall.out` and `selfcheck.py` clause, and the list of print-outs;
- both sentences of "Not covered".

`selftest-beamall.out` agrees with `beam.out` and with my own table: for k = 2 to 9 and sides 3 to 7, only 3×3 at k = 2 is not refuted.

**(b) The exception: right.** With s and −s the cycles have the order of s, which is at least 3; with two steps of order two they have four points. One clause is missing in the proof paragraph of section 3, which still says only "cycles (of 3 or more points)". Add: "(of L points, L the order of s; of four points for two steps of order two)".

**(c) The step p(c) < c/2: complete as written.** I checked: an odd r above 182 and below c/2 lies strictly between 1 and 2(c+1) − 1; 191·193·197 = 7,262,011; Bertrand for a real x ≥ 2 follows from the usual form with n = ⌊x⌋; c/8 > 182; c²/32 > c + 1 from c = 33 on. If you like, add after "hence p(c) ≤ r < c/2": "(so 2·p(c) < c and no h is left)".

**Not signed: five places.**

- **N1, the standing paragraph (a).** "found the same verdict and the same least refuting prime in every line of the print-outs" says more than I did. The print-outs name no prime per pair except for the 21, and for those my verdict is that of `redo-singular.out`, not of `beamall-4-from-3.out`. Sign: "…and found the same verdict for every case (for the 21 pairs, that of `redo-singular.out`), the same p(c), range and count in each of the 1,640 lines for a smaller side, the same largest prime in each of the ten runs, and the same refuting prime for each of the 21 pairs."
  - Two things it leaves out that a reader should know. After "61-bit prime" add: ", held beforehand against exact fractions on 480 small cases; the far side checked to close for every case with k = 2 and every tenth case otherwise". At the end add: "Its programs are not in this folder: it wrote no files."
  - Optional, since the paragraph says less than I did: "Besides, it held equations (5) against 55 real packings with two bounded directions (all held), and searched without the criterion: over Z, 62 cross-sections up to 50 cells; 23 beams over Z times a finite group; beams over 21 cyclic groups with other steps. It found no packing with a side of 3 or more but the 3-by-3 one."
  - The rest of the paragraph is as I did it.

- **N2, "that decides every slab and every beam in the sense of section 1".** The fault is in the words I gave you: I dropped "of the cubic grid". Without it the sentence reads as if for every Γ, which is false (sides 1 and 2, and one or two layers, depend on Γ and Σ). Sign: "With the note's Theorem and the computations of section 3 that decides every slab and every beam of the cubic grid, in the sense of section 1 of the note and of this sequel (the unbounded directions unbounded both ways; every other side finite or a half-line). Shapes of the cubic grid whose unbounded directions are all half-lines are not decided here (section 4)."

- **N3, "the note's checkers and this sequel's found the same by searches of their own".** For me this is true. The note as I have it records a search of the 3-by-3 beam by its first checker only. Sign: "the note's first checker and this sequel's checker", unless the second reader's report records a beam search.

- **N4, section 4, "three computations" (d).** The three are the right three. Two wordings are not:
  - "and that 2 by 2 over Z cannot be packed" is not something Theorem C rests on. Sign: "(the "only if" of the exception; and, for the sentence on the cubic grid after the theorem, that 2 by 2 over Z cannot be packed)".
  - `beamz.py` is not a plain search. Sign: "(whole numbers modulo a prime, then whole numbers; a finite enumeration of pairs of slices), but they are programs' word: for the finite lists, 220,196 cases (a pair of sides for one k)".

- **N5, "by two lemmas and a computation".** These were my words; they now disagree with section 4. Sign: "by two lemmas and computations (section 4)".

**2. The sentence for the standing paragraph**

Begin the paragraph "This sequel has been read twice, once hard and once shortly, by one blind checker", and in place of "The checker has not read the sequel since." put:

"At a last, short look (the diff since its report and the print-out of `beamall.py test`; it ran nothing) it signed every changed sentence but five places, for which it gave words that are now in, one of them a correction of its own earlier words; it found the step p(c) < c/2 complete as it stands in the text and the new statement of the exception right; it has not seen the sequel since those last words went in."
