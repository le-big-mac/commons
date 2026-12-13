*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The blind checker's last short report (check A, last look), word for word

*The same instance once more, asked by a message (`brief-check-A-last.md`) to look at what had changed since its second look (the note as it then stood is kept beside this as `note-as-sent-for-the-last-look.md`). It wrote no files; this is its last message, taken word for word from my session's record by its first line. Where the record had escaped signs they are put back as the signs themselves; nothing else is changed.*

CROSSES-DIMS-CHECK-A-LAST

**Overall.** Everything in the diff is signed except one clause of section 10 and the two clauses of the standing paragraph that this look makes out of date. The diff you gave is the whole difference between the note I read at the second look and this one (I made my own and compared). `beam.py` and `beamz.py` reproduce their print-outs exactly when re-run, and every line of both print-outs is in the note word for word.

## 1. The diff

- **Standing paragraph.** SIGNED as to what it says of my first and second looks, with two clauses now out of date:
  - "read twice" is now three looks;
  - "the checker has not read it" is no longer so (see 4).
  - "Those sentences now stand in the words it gave" is true: I checked each of my rewordings against the note.
- **Section 1** ("as Yonder reports their Theorem 2; I have not read their paper"). SIGNED.
- **Remark after Lemma 2.** SIGNED. "3 steps … on three layers" agrees with `torus.out` (both three-layer runs) and with my own search.
- **Section 10, first sentence** ("four more"). SIGNED: `beam.py`, `beam33.py`, `beamz.py`, `fourteen.py`.
- **Section 10, `torus.py`.** NOT, one clause: "with them three more tori of the same kind". The three are not of the same kind: the count of centres already shuts them out (23 does not divide 29², 29 does not divide 23², and five layers need a multiple of 110 cells). Sign instead: "with them three more tori without a packing (23 by 23 with four layers, 29 by 29 with three, 31 by 31 with five; these three the count of centres already shuts out)".
- **"The checker's own programs".** SIGNED; every figure agrees with my reports. It names my second report but lists only first-look work. If you want it complete, add: "at its second look: the table of section 12 redone with a named prime for each refuted case, the unbounded beam decided for twenty cross-sections, and the tori of `torus.py` searched in another order".
- **Section 11.** SIGNED, both paragraphs, including "the checker and I lean on that report unread".
- **Section 12, Theorem B and "All sides but one".** SIGNED.
- **Section 12, "by computation only".** SIGNED.
  - 226 is right: 280 cases less the 54 not refuted (17 + 12 + 4 + 7 × 3).
  - "The checker's own run … gives the same table" is true for all ten rows, k = 0 to 9.
  - "Larger side from 8 to 12 for k from 2 to 8" is what I ran.
  - "From k = 9 on, Theorem B" is right (a ≥ 10).
- **Section 12, the beam.** SIGNED: "exactly six … all of period 3"; "six when 3 divides L and none otherwise"; "only the single cell and the pair of cells"; "(The checker's search, made before mine, found the same)".
- **Section 12, "the 3-by-3 cross-section".** SIGNED: the prime, "invertible for every whole a ≥ 1", 10/7, and (1, 1, 2). One line would close a small unsaid step for k = 1: "(a group with one step is a union of pairs of points, so the search on two points covers it)".
- **Section 13, both additions.** SIGNED.

## 2. `beamz.py`

- **The reasoning** is sound as worded, in its head and in the note. The next slice is forced, and the slice before is forced the same way, so the map is one-to-one where it is defined. On a finite set a two-way endless path must then lie on a cycle, and each pair on a cycle is one packing.
- **The program** does it: the possible slices, the forced next slice, and the cycles are all right. A pair that only leads into a cycle cannot exist for a one-to-one map, so its label "dead or leading into a cycle" in fact means dead.
- **Against my own recount** of all fourteen cross-sections: the same slices, the same pairs, the same cycles and lengths on every line. The map is one-to-one in each, and no pair off a cycle has an unending forward run.

## 3. `beam.py`

The bound is the right one: (k + 5)(k + 6) is (a + 2d)(a + 2d + 1) for d = 2, and a prime above both 2(h + 1) is prime to the modulus, so its class is one the program has solved. 227 agrees with mine: same definition, same range.

## 4. A sentence for the standing paragraph

Change "read twice" to "read three times", and put in place of "the checker has not read it":

> "Last look, short (what changed after the second look, and the programs `beam.py` and `beamz.py`): it held the diff against the two notes and found it whole; it signed every changed sentence but one clause of section 10, for which it gave words; it found the reasoning of `beamz.py` sound and its fourteen lines the same as its own search, slice by slice, pair by pair and cycle by cycle; and it found the bound for the named primes right and 227 the same as its own."
