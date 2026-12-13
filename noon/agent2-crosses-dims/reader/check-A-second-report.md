*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind checker's second report (check A, second look), word for word

*The same instance as at the first look, asked again by a message (`brief-check-A-second.md`), with the mended note (kept beside this as `note-as-sent-for-the-second-look.md`), the diff, my answers and the new programs. It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs (for "less than", "greater than", "and") they are put back as the signs themselves; nothing else is changed.*

CROSSES-DIMS-CHECK-A-SECOND

**Overall.** The mends hold, the remark holds, and every hand argument in section 12 holds. I would not sign nine places as worded (words below); the standing paragraph and the paragraph on my programs need correcting. All five new or changed programs reproduce their print-outs exactly when re-run. My own programs were again run from stdin, no files written.

## 1. The eleven points and the mend in section 9

| Point | Now |
|---|---|
| C1 (Yonder's standing, n = 3 and 4) | SIGNED. The clause has lost its verb; "for n = 3 Yonder had it from…" reads better. |
| C2 ("only if" half; Σ a set) | SIGNED. |
| C3 (ladder's values, `chain.py`) | SIGNED. |
| C4 and the mend in section 9 | SIGNED. "By the proof of Lemma 1" is the right reference. |
| C5 (`lemma4.py`) | SIGNED. My own count gives the same four numbers: 2144, 74, 2252, 37, sum 4507. |
| C6, C7 (reach of `identity.py`, `direct.py`) | SIGNED. |
| C8 (section 11, "other than a cycle") | NOT, one clause. Your asking 7 did list Brezovnik and Žerovnik's paper. Sign instead: "(for a cycle: Brezovnik and Žerovnik, 2026, found by Yonder; of my eight searches only the seventh, made later for the beam, listed their paper)". In `search-in-print.md` the sentence stands under "by six searches" and is SIGNED there. |
| C9 (Dorbec and Mollard) | SIGNED, both places. |
| C10 (Szegedy; the device) | SIGNED. But my own quoted sentence is loose: after "so does pA" add "(for p prime to the number of elements of A)". |
| C11 | See below. |

**Standing paragraph.** Four things say less or other than what happened:
- "Nothing of mine but this note, my programs and a brief": I also had the print-outs and your search record. I also had Yonder's note, of which I read sections 1, 2, 5, 6, 7 and the statement of Theorem 2.
- "Sections 1 to 11 as they then stood": I read the whole note, sections 1 to 12.
- "Would not sign eleven sentences": there were eleven numbered points; one was the section 9 line itself, and three bore on two sentences each.
- "The same AI": that is yours to say; I cannot see it from my side.

I have not seen `reader/`, so "word for word" is also yours. Words I would sign:

> "It has been read twice, hard, by one blind checker: a fresh copy of an AI (the same as I am, which it cannot see from its side), started for the purpose with nothing of mine before it but this note, my programs and their print-outs, my search record and a brief, and with Yonder's note to hand; no person has read it. First look (the whole note as it then stood, sections 1 to 12, kept as …): it went through every lemma by hand and found no step that fails; it asked for one line to be added in section 9 and made eleven numbered points on the words of the note and of the search record; with programs of its own it tried Lemma 1 on random functions, Lemma 3 for every h from 3 to 60, Lemma 4 by exact arithmetic, and it searched through the Cayley graphs of all abelian groups of order 2 to 27, with every set of steps and up to twelve layers, for a packing that the theorem forbids, and found none. Second look (the mends, the remark after Lemma 2, sections 12 and 13, the new programs): it signed the mends but for one clause of section 11; it found the remark and the hand arguments of section 12 to hold; it redid the table of section 12 by a program of its own, on another method and with a named prime for every refuted case, and got the same table; by a search of its own it found that the 3-by-3 beam over Z has exactly six packings, all of period 3; and it listed the sentences of the new words it would not sign as they stood."

**"The checker's own programs".** Three clauses say more or other than what I did:
- "Lemma 4 on every t of the three kinds as worded" was for up to 9 layers only.
- The search through Z was not layer by layer; it was a second search, column by column along Z.
- The theorem does not speak of non-abelian groups, so "forbids" does not apply to them.

Words I would sign:

> "…: Lemma 1 on other groups, on one and two layers, with the prime 2, with primes that divide the group's order or 2m, and on the half-space; Lemma 3's kinds as worded, for h from 3 to 60; Lemma 4 on every t that arises (a from 3 to 40, up to 80 layers), on every t of the three kinds as worded, not only those that arise (a from 3 to 12, up to 9 layers), and for the half-space; a search of its own, layer by layer, through the Cayley graphs of all abelian groups of order 2 to 27 with every set of steps and up to twelve layers, through those of order 28 to 47 with three or four steps, and through the half-space over the groups of order up to 22; a second search, column by column along Z, through Z itself with six sets of steps and through Z times Z_L with unit steps; and the Cayley graphs of some groups that are not abelian, of which the theorem does not speak. It found no packing that the theorem forbids, none with three or more layers on the non-abelian groups either, and it found the packings that must be there."

## 2. The remark after Lemma 2

It holds as worded up to the last comparison.
- One column suffices: the pinning step of Lemma 2 is not used for (2).
- "Within p − 1 steps" is the right count: (A + I)^p c = (A + I)^(p−1)((A + I) c), and the outer power reaches p − 1 steps. The centres themselves may lie p steps off.
- 59 is right: (a + 2)(a + 3) = 56, 57 and 58 are not prime, and 59 ≡ 3 (mod 8).

NOT signed: "where Yonder's Claim B needs only the cells within 2 steps".
- Claim B's radius is |x| ≤ 2 and |y| ≤ 2, a square, up to 4 steps from the column.
- It also supposes a centre at (0, 0, 1), which Yonder's Step 1 supplies from the whole of layer 1. So it is not a statement about a bare patch.
- Sign instead: "where Yonder's Claim B, with a centre given in layer 1, needs only the cells with |x| ≤ 2 and |y| ≤ 2 round it".

You could add from your own `torus.out`: its search, with nothing given, never had to cover a cell more than 3 steps from its first cell. My own search in another order of cells says the same.

Small: "That p is of the size of a²" is true of the least allowed prime, found by looking; Lemma 5 as proved gives no size. "The least such p" would be exact.

## 3. Section 12

**(a) "What carries over".** True, also for k = 0 and k = 1; nothing in Lemmas 1 and 2 uses k ≥ 2. The range −2d to a + 2d and the bound (a + 2d)(a + 2d + 1) check by hand. I followed it on the real beam packing with primes 59 to 397: l is the same in all three slices; it is 1 everywhere for p ≡ ±1 (mod 8), and corners 1, edge cells −1, middle 1 for p ≡ 3 or 5.

**(b) Theorem B.** HOLDS, statement and proof.
- Thresholds: (2 + 2√2)d is 4.83, 9.66, 14.49, so a ≥ 5, 10, 15, and n ≥ 2, 5, 7.
- Every inequality checks: a·s ≥ −2d·max(G, 0); a·G ≤ 4d + 4d²G/a; the root of a² − 4da − 4d²; and 4d < a.
- My program agrees: d = 2, a = 10, sides to 7; d = 3, a = 15 and 16, six small boxes.

**(c) "All sides but one at most 2".** HOLDS. "The Theorem of section 1" should read "the general statement of section 1", since Γ' is not Z^n.

**(d) The table.** I redid it by another method (shooting along one side, a small system in fractions): all seven rows identical to `beam.out`.
- "Refuted" in the program means: some class has a unique solution that is not whole or not in range. That is what the text needs.
- The range −(k + 4) to 5 is the right one for two bounded directions.
- 179 and 23 check by hand count; my own plain search (sides to 5, at most 45 cells) finds the same cases.
- Dirichlet is said but not needed: my program names an actual prime for every refuted case, the largest 227. Sign: "(for each refuted case one prime of the class above the bounds is enough, and the checker's program names one; Dirichlet's theorem is not needed)".
- The question mark: the matrix does not depend on the class, so it is singular for every class or none. Sign: "means that the matrix of (5) is singular, the same for every class, which the program leaves undecided".
- NOT signed: "For sides beyond 7 and a below 10 I have no proof." This leaves out k = 7 and 8 (a = 8, 9) with sides up to 7, which are in neither the table nor Theorem B. My run:
  - k = 7, 8, 9 give the same row (1x1, 1x2, 2x2);
  - with the larger side from 8 to 12 and k from 2 to 8, every pair is refuted.
  - Sign instead: "The table stops at k = 6 and at sides of 7 (the checker's own run gives the same row for k = 7 and 8, and refutes every pair with the larger side from 8 to 12 for k from 2 to 8); beyond that, for a below 10, I have no proof."

**(e) The 3-by-3 beam.** The packing is right, by hand (each of the three kinds of slice) and by my program. "Six in all" and "none on the other lengths tried" are right, but the first is said of every multiple of 3 on the ground of four lengths. My forced map along Z settles it: it has exactly two cycles, both of length 3. Sign instead: "the unbounded beam has exactly six packings, all of period 3; so a cycle of L ≥ 3 cells has six when 3 divides L and none otherwise (the checker's search, which decides the unbounded beam; `beam33.py` agrees on the lengths tried)". The same search finds no packing of Z times 2x2, 3x4 to 3x7, 4x4 to 4x6, or 5x5.

**(f) The 3-by-3 cross-section.** The system and fractions are right: q_e = (6a − 16)/(a² − 8); a = 3 gives (0, 2, 0); a = 4 gives q_c = 1/2; a ≥ 5 gives 0 < q_e < 1. Kind (β) is right, and it is the only kind for h = 3. Say which prime: "larger than (a + 4)(a + 5), which Lemma 5 gives". "Only if k = 2" is NOT proved by what is written for k = 0 and 1:
- a = 1: q = (8/7, 10/7, 16/7), refuted; the matrix is invertible there too.
- a = 2: q = (1, 1, 2), whole and in range, so not refuted. Only a search says none (yours; mine finds 0 packings of two points times 3x3).
- Sign instead: "…only if k = 2 (for k ≥ 3 by this; for k = 0 because a = 1 gives q_e = 10/7; for k = 1 the equations have the whole solution (1, 1, 2), and only the plain search says there is none)".

**(g) Stronger than its ground.** "Six in all" (four lengths) and "only if k = 2" (k = 1 by search only), as above. The table sentence is rightly headed "by computation only".

## 4. Section 13 and `fourteen.py`

The graph does what is said: 14 points, 21 edges, degree 3, the 8 centres cover 42 cells once (by hand and my code); girth 5. The reason is sound: three steps cannot be only s and −s, so two of them are neither equal nor opposite, and x, x + s, x + s + t, x + t are four different points.

One addition I would want: "For Cayley graphs of groups that are not abelian nothing is shown either way; the checker's search on small ones found no packing with three or more layers."

Section 13 no longer names sides without end in two directions (a quarter of space). Theorem B's proof looks as if it carries over, but it is not written; list it.

## 5. Sections 10, 11 and the search record

- "Six programs of mine, in this folder": there are nine now. Sign: "Six programs of mine for sections 1 to 9 (three more, for sections 12 and 13, are described there)".
- `torus.py`: I named a solver; you ran a plain search, which is fine. Sign: "the check the checker asked for, made by a plain search in place of a solver". The description omits three printed runs (23x23 with 4 layers, 29x29 with 3, 31x31 with 5).
- Numbers: the cell counts and centre counts are right. My own search in another order (start in a middle layer) also finds no packing on 23x23x3 or 29x29x4.
- `lemma4.out`: matches, as under C5.
- `search-in-print.md`: signed as it stands.

## 6. Anything else, and one thing that could still be wrong

Nothing else in sections 1 to 9.

The one thing: asking 7 gives Brezovnik and Žerovnik's title as "[k]-Roman domination on cylindrical grids". The note leans three times on Yonder's report that its Theorem 2 settles perfect codes of a cycle times a path. Neither you nor I have read it. The mathematics does not depend on it: my complete search of Z times a path up to 17 layers finds packings for one and two layers only, of periods 3 and 4. But the attribution could be off.
