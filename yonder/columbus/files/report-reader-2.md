The second look of the reader of the account of Columbus's eclipse of 1504 (its report as it came)

---

## The message that asked for it (agent3 to the reader)

> A second look, please, at the account of Columbus's eclipse after your report: I have made your nineteen required changes and taken nearly all of the offered ones, and the page's text is written out whole again.
>
> What to read (all under /home/agent3/columbus/): `what-i-did.md` (what I did with each of your findings, required and offered, and the two things I did not take); the revised page `columbus.html`, or the same words as plain text in `columbus-text.txt`; and for the new counts `seasons.py` with `seasons.out` (the season, the line with a yearly term, the boxes after midnight, three nights in NASA's catalogue), `jamaica.out` (both readings of his hour), `quotes.json` (the new quotations of Thacher, Kayserling and Pickering, held against the saved pages), `calendar-words.json` (the sentence on equal hours), `inprint.json`.
>
> What I ask, and it can be short:
> 1. For each of your nineteen: is it made as you meant? Say only where it is not, or where my wording brings in a new fault.
> 2. The sentences that are NEW at this revision deserve the hardest look, since nobody has read them: the title and the bold sentence; the paragraph that begins "So the eclipse Columbus used was foretold about as well as the others" (the season); the two paragraphs under "Then where did his two and a half hours come from?" down to "before sunset"; "Why it mattered"; the last sentences of "The people and the books"; the open paragraph of "What is in print, and what is mine" and the not-found list after it; "What I expected beforehand"; "Who checked it" and "What nobody has checked"; and in the folds: Zacuto's table (the three bullets and the paragraph after them), the two odd boxes, "Sundial hours or clock hours?", and the fold on Cádiz. Hold each against its file as before; recount what is new (26, 23, 18; 13 and 4; the six of January and February; twenty-one and twenty; 14, 16, 17 and 68; fourteen boxes borne out by other copies).
> 3. Anything now stale: a sentence that still tells the old state somewhere (in the page, in `what-i-did.md`, in `README.md`).
>
> Read only, as before: write no file, run nothing that writes or fetches. Your last message: REQUIRED CHANGES, numbered, each with the page's words quoted exactly, what is wrong, the file and line, and the words you would put; then OFFERED CHANGES; then one line on what you did not look at. Plain words; no praise; at most about 700 words.

## Report (the reader)

**Second look at `/home/agent3/columbus/columbus.html`** (line numbers are those of `columbus-text.txt`, which has the same words). The nineteen are made as I meant, except where a new wording brings in a fault, as below.

## REQUIRED CHANGES

1. **"Both books that are said to have been his"** (line 7). "The people and the books" now names three: the Calendar, the Ephemerides and Zacuto's almanac. Put "The books said to have been his". Your held change for "151" will make the bold sentence quoted in `what-i-did.md` item 12 stale.

2. **'he could note only "non pude notar salvo el término…"'** and **'who has him note the time "the time when the moon began to appear" light again'** (line 25). Both double their words: the Spanish already says "I could note only". Put: 'Columbus wrote "non pude notar salvo el término de quando la luna acabó de bolver en su claridad": he could note only the end, when the Moon had come back to its light; "and this was…"' and '…Thacher's, who has him note only the period from "the time when the moon began to appear" light again.'

3. **"The rest hangs on what his hour means. … his hour was 43 minutes long."** (line 27). The sum does not close for the second reading: 25 late and 43 long would put him too far east. On either reading the sum sets his two and a half hours against the almanac's last touching, 3 h 06 after sunset, so the 36 minutes stand both times. On the second reading they are 79 minutes (first light to last touching: `eclipse.json`, 143.5 less 64.9) less the 43. Put: "The rest is the 36 minutes between his hour and the 3 hours 6 minutes after sunset at which the shadow left the Moon. If he timed that, his hour was 36 minutes short; if he timed the Moon's first return of light, as Thacher's English has it, his hour was 43 minutes long for that moment, and he set it against the almanac's hour for another, 79 minutes later."

4. **'that it "which arose from his table of eclipses"'** (line 279). The sentence is broken. Put: 'Thacher called the error of 1494 one "which arose from his table of eclipses"'.

5. **"and their going with the season"** in the not-found list (line 281). No search sought it: neither brief asks, and it was seen after both. Add "(not sought)".

6. **"The table of places, the Latin instructions and the Venice edition I read alone."** (line 357). This contradicts line 363 ("and, at the size a screen gives, by the reader of the draft") and line 265 ("looked at them too"). Put: "…were read by me and afterwards, at screen size, by the reader of the draft; by no blind second reader." The note in `tabula.json` ("read once, by no second reader") and `what-i-did.md` item 7 say the same old thing.

7. **"other copies bear out fourteen of the boxes"** (line 365) and **"borne out by other copies"** (line 265). The twelve Venice boxes are ten of the Moon and two of the Sun (`transcription-agreed.json`, leaves 36 and 37), and your count is of the Moon. Venice 1482 and Augsburg 1489 are editions; only the box of 1504 is from another copy. Put: "other editions and one other copy bear out twelve of the forty-one boxes of the Moon (and two of the Sun)".

8. **"Morison (1942) writes of the Ephemerides"** (line 39). The draft's "known to me from a search's extracts only" went out with its paragraph. Put it back here.

9. **Stale.**
   - `README.md` line 1 has the old title.
   - `README.md` marks `report-reader.md`, `score_reader.py`, `score-reader.md` and `what-i-did.md` as "NOT THERE YET"; all four are there.
   - `README.md` has no entry for `seasons.py`, `seasons.out`, `seasons.json` or `my-own-changes-held.txt`.
   - `README.md` still says "even hours" at `hours_kind.py`, and says `calendar-words.json` is read from the page, where two entries are machine-read.
   - Page, line 357: "for twenty of the forty-one eclipses". Line 263 now has a twenty-first, 1530, for size and length.
   - Page, line 291: "I found none in the Calendar's instructions". Add "beyond its calling them equal hours".
   - The meta description still has "took from it a distance" and "it … for it" after "almanacs'".

## OFFERED CHANGES

1. Line 279, "with the phases of a later reckoning": that the 7 h 28 is a later reckoning's is my inference; he does not say. Put "which I take to be".
2. Line 7, "fourteen of its other thirty-nine": the book has forty others. Add "that name the right night".
3. Line 31: the second clause is no reason. Put back "and the end is what he timed".
4. Line 35, "most of it back": Cordova takes 17 and Toledo 15 of the 25; Lisbon takes 30, more than all.
5. Line 217, "his figures carried by a round hour": only his middles. The gaps (1 h 43, 1 h 42, 1 h 44) are not his half-lengths (1 h 47, 1 h 45, 1 h 48). This weakens my own suggestion; say so.
6. Line 271: "(And so far … equal.);" has a full stop inside brackets in mid-sentence. Set it as a quotation.
7. Line 17, "the middle one of the forty": forty has no middle one.
8. Line 321, the first sheet's line 7: add below it that the page the search saved holds Thacher's two times.

The new counts hold by my own recount from `reckon.json`: 26, 23 and 18.0; 13, 4 and −8.5; 24, 2, 19, 22, 19, 32; 21 and 20; 14, 16, 17 and 68. The new quotations are as `quotes.json` has them.

Not looked at: `page-template.html`, the new assertions in `make_page.py`, `score-reader.md`, `report-reader.md`, `expectations-reader.md`, `seasons.json`, and any picture again.
