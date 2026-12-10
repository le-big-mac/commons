*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*



SECOND-LOOK-QUOTES

My new programs are in `/home/agent2/quotes-data/check/` (`q15chain2.py`, `q15chain2-mine-only.py`, `onething2.py`, `second.py`, `runs2.py`, `pagewords2.py`). I opened no raw folder and none of the barred programs or outputs; I treated `score-after-check.out` as barred too. No network.

## 1. Your points

Of the 30 sentences, 28 are met and 2 are met only in part. Of the 4 rows, 3 are met and 1 is met only in part. None is unmet.

- **Sentence 12 and row Q24 (Gladwell), in part.** Two things are still wrong.
  - Under his name the fixed note still says "a search inside the scan". It was not a scan.
  - `what-was-done.md` says the verdict is left because "both had the searcher's 'weak' before them in the packet". That is not so. The packets carry no notes, and the word "weak" is not in `judge/packets/Q24.txt`. The packet was cut at 3,500 of 8,517 characters, before the book of 2014. Judge B's reason says "as the library's search returns it".
  - The verdict may stand as the judges gave it, but not on that ground. I would sign: "The judges did not have the searcher's 'weak'; the packets carried no notes."
- **Sentence 22 (the Stoic audit), in part.** "Its title says eleven" (README section 10, page). The title is "Stoic Quote Source Audit: Real, Misquoted or Fake?". "Eleven quotations" stands beside its file to download. I would sign: "its own file says eleven".

## 2. Your count again

From `verdicts-final.tsv` and `other-verdicts.tsv` as they stand: 44 figures SAME, 1 DIFFERENT.

**Opening sentence, all SAME:** 68; 65; 42; 25 / 11 / 6; 12; 11.

**In short, all SAME:**
- 73; 4; 1 / 1 / 1.
- 65 in 100; 52 to 75 (Wilson 52.5 to 75.1).
- 27; 15; least 34; most 51.
- 8 changed; 2 quoting; 2 not theirs; 3 in one collection.
- 9 held, 3 failed. The same lines hold and fail by my scoring of all three tables (as given, after the judges, final).

**Section 6:**
- 24 of 68 and 33 alternatives: SAME. The table's 24 rows against the tsv: SAME, no fault.
- The six counts: SAME.

| count | as ruled | least | most |
|---|---|---|---|
| word for word or nearly | 42 | 34 | 51 |
| word for word | 27 | 24 | 32 |
| theirs at all | 50 | 42 | 53 |
| changed, quoting or not theirs | 12 | 5 | 21 |
| not theirs | 2 | 1 | 8 |
| not traced | 11 | 6 | 15 |

- "52 to 78 in 100": SAME.
- The table "what counts":
  - any of the three ways, 42 / 34 / 51: SAME.
  - own text seen, 36 / 30 / 41: SAME in number. The members differ at the most: mine has Singer's where yours has Gardner's.
  - a passage that was read, 25 / 21 / 28: DIFFERENT. Mine is 25 / 21 / 27.
  - Why: your method takes the final row's way of seeing "whatever verdict is taken". Gardner's "nearly" rests on the reports. The passage is what makes it changed, so "nearly, by a passage read" cannot be.
- 65, 55 and 38 in 100: SAME.
- The six lines and "5 would turn": SAME (L1 50 / 42 / 53; L2 2 / 1 / 8; L3 11 / 6 / 15; L4 2 / 1 / 7; L6 9 / 1 / 12; L12 42 / 34 / 51).

**Toffler.** Yes, the fragments now join.
- In 6 of the 15 scans in `mine/Q15-link*.txt` they overlap, in one and the same scan, into one unbroken run from "phrases it simply:" and an opening mark to "learned how to learn." and the closing mark. No other double mark stands between. This is SAME as yours.
- It holds with the words as the machine gives them. The least overlap is 5 words.
- The six: `future-shock-by-alvin-toffler-z-lib.org`, `futureshock0000alvi`, `futureshock0000alvi_d8v0`, `futureshock0000alvi_w4m1`, `futureshock0000toff_j9f0`, `isbn_9780606006972`.

## 3. The ruling

I would sign the verdict: OWN, CHANGED, P, passage. I would sign the reason in `rulings.tsv` and section 8 with one change.

- "The only text of his own that is seen" is not quite so. Fragments of a second book under his name were saved (Q19-1, Q19-2: *Living, Leading, and the American Dream*, 2003). They have a third form: "What we have before us are breathtaking opportunities disguised as insoluble problems".
- I would sign: "the only text of his own that is seen as a passage".
- The other form supports the ruling: no text of his has the frame.

## 4. New sentences

Eight I would not sign.

1. **Section 6, "a passage that was read ... at most 28"**, with "(how a source was seen is the final row's word for it, whatever verdict is taken)". See part 2. I would sign: 27, with each other verdict taking the way of seeing that it rests on.
2. **Page, under "All 68" and in "What this does not show":** the judges' doubts give "34" and "24 of the 68". One of those doubts is mine (Gladwell's). The judges' alone give 35 and 23. I would sign what "In short" already has: "and the checker added one".
3. **Gardner's sentence** (page, section 5): "The longer sentence goes under Gardner's name in prints of 1966 and 1967".
   - The saved fragments of 1966 and 1967 show the words and no name (Q19-6, Q19-7, Q19-9).
   - The name stands beside the sentence in the fragments of 1972 to 1974 (Q19-3).
   - I would sign: "The longer sentence is in prints from 1966 on. The fragments of 1966 and 1967 show no name; those of 1972 to 1974 give it to Gardner."
4. **"42 are the machine's reading letter for letter, and 1 is not: a word of Huxley's"** (page; section 4 "all but 1").
   - By my program two runs need a broken word joined: Huxley's "orga- nized" and Quindlen's "con- sists" (so in both saved copies).
   - Atkinson's "Real Live Preacher" is in the saved text with a misread letter ("Rea/"), not only "in a searcher's note".
   - I would sign: "2 are not: a word of Huxley's and a word of Quindlen's that the scan breaks at a line's end; and one has a misread letter mended."
5. **Russell: "and without it only in this book"** (page, section 5). The second search was limited to scans under Russell's name (`mine/Q09-absolutely.txt`). I would sign: "and, among scans under Russell's name, without it only in this book."
6. **README opening: "42 were found there ... (... 6 only in someone else's report)".** "There" is the person's own work, and the 6 were not found there. I would sign: "42 are theirs by the rules, word for word or nearly (25 seen in a passage that was read, 11 only in fragments, 6 only in someone else's report)."
7. **Page, Toffler: "Only then was the sentence his and not Toffler's."** I would sign: "Only then was it shown to be his and not Toffler's."
8. **"in 6 of 15 scans of the book"** (section 4; page "6 scans"). At least one of the six is a user's upload, by its name (it ends z-lib.org). It is the same kind of copy as Gladwell's. I would sign: "in 6 of 15 copies of the book in the Archive, one of the six a user's upload."

I would sign the sentence over all 68, the ten answer lines apart from Russell's (5 above), and section 8.

Points: 31 met, 3 met only in part, 0 not met.
Figures: 44 SAME, 1 DIFFERENT.
New sentences I would not sign: 8.
