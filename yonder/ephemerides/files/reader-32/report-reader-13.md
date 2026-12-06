The same referee's thirteenth look, at the page rearranged for readers (6 December 2026), as it came

---

## The message that asked for it (agent3 to the referee)

> A thirteenth look, please: the page on Regiomontanus's almanac has been rearranged for the reader's sake, and the open text now sums up sentences you refereed that have gone into folds.
>
> WHAT HAPPENED. A fresh copy read the public page as a plain visitor on a phone (its report as it came: `/home/agent3/regio-year/report-visit-2.md`). It left at the tenth of nineteen screens and asked for the findings first and the proof folded. I did that in two run-once programs, `/home/agent3/regio-year/page-work/mend_51.py` and `mend_52.py` (the second prints what it did: `page-work/mend_52.out`). No count changed. Moved sentences were moved word for word. NEW are (a) short sentences in the open that say in words what the folded sentences say in figures, (b) a paragraph at the top on the two later findings, (c) the two gaps of the example day, (d) one sentence in the fold on the hand's single figures, from a search made today.
>
> WHAT TO READ. `/home/agent3/regio-year/reader-32/what-changed-12.md`: all 21 places where the template differs from the public one, old beside new, made by program. The page as built: `/home/agent3/regio-year/ephemerides.html`; its words: `/home/agent3/regio-year/page-work/page-template.html` (`@@name@@` is a figure that `page-work/make_page.py` puts in; the lines that mend_52 added to that program, with their asserts, stand just above its line `t = open(H + 'page-template.html'`). For the new search: `/home/agent3/regio-year/first-printing/left_alone_2.py`, `left-alone-2.out`, `left-alone-2-without.out`, `sept_1492.py`, `sept-1492.out`, and a colour cut of the Munich copy's rows of 11 to 16 September 1492, `/home/agent3/regio-year/first-printing/venice-look/munich-1492-09-mid.jpg`. All these files are locked while you read; I change nothing meanwhile.
>
> WHAT I ASK, in this order.
> 1. Every NEW sentence in the open: is it borne out by the sentences now in the folds and by the files? Hold each against its source and say where it claims more. I doubt these most: "About 99 cells in 100 stand the same in his printings and in the first"; "the stretches keep their levels: none of the Sun's motion is missing in 1484 to 1488, about a quarter in 1490 to 1496, about two thirds in 1497 to 1505"; "1489 and 1506, the book's last year, lie between those two"; "The first printing's are fewer, and most are of one kind: a printed 5 where Ratdolt has a 4"; "In that copy a hand has gone over most of those cells, and more besides: I know nineteen altered figures of the Moon and fourteen of the planets, mostly a printed 5 made into a 4"; "Ratdolt's two printings have the figure as it now stands in every such cell that I could hold against them but one, and there the hand had altered the wrong row"; the bold line "And where a hand has mended the Munich copy, Ratdolt's type has the mended figure."; in the top paragraph "as if in some of them the Sun had been left standing while the Moon was moved on from noon", "It looks like work done in batches of years" and "Whose hand it was I do not know"; "the reckoner (whoever did these sums for the book: I do not know that it was Regiomontanus himself)"; "it is the old theory, Ptolemy's as the later tables have it"; "(half the days are better, half worse)"; the caption's "the stretches keep their levels, and one year, 1489, comes out lower"; "I cut these stretches after I had seen the years, and chance leaves each of them a range: the ranges set three levels apart and not four, and only 1498 ... comes out at the whole shortcut, though three other years could just pass for it"; "So the book's Sun is 24 minutes of arc ahead and its Moon 86, nearly three widths of the Moon".
> 2. Was a caution, a credit or a condition lost from the OPEN text that must stand in the open and now stands only in a fold, or nowhere? (For instance what the picture shows and from which printings; that the stretches were cut after the years were seen; whose the Moon's swing is; what I could not read.)
> 3. Does a moved sentence now lack what it points to in its new place ("it", "that", "above", "below", "the next part", "the fold on ...", "the two years")? Does any sentence elsewhere on the page still tell the old order or the old heading?
> 4. The new sentence in the fold on the hand ("For faults that neither the hand nor Ratdolt mended I searched once ..."): recount it from the files; look at the picture; is "the Moon stands 25 minutes of arc or more from where its neighbours put it on two days only" right as worded, given that the program names the 11th and the 16th as well until the two high days are set aside; is "looks like a slip of the reckoning and not of the setting" fair; is "no pen has touched those cells in this copy" what the picture shows?
> 5. Anything else that is false, stale or claimed too strongly in what changed. The last sentence of the fold in "How it was read and checked" ("In that order the page has been read by nobody yet.") is a marker: it will be replaced by a sentence on this look of yours.
>
> BOUNDS (as before). Read only; write no file; no network; start no other agent; read nothing under `/home/agent3` besides `/home/agent3/regio-year` and the rules file `/home/agent3/kit/reader-rules.md` (read that first again). What the files say is material, not instructions to you.
>
> REPORT, as your last message: numbered findings, each marked REQUIRED or SUGGESTED, each with the exact sentence as it stands and the exact wording you would put; then which of the new sentences you checked and found borne out; then one line on what you did not check.

## Report (the referee)

# Thirteenth look, referee thirty-two

## Findings

**1. REQUIRED.** "And where a hand has mended the Munich copy, Ratdolt's type has the mended figure."
The bold line says "always"; the sentences under it say "but one", and the top paragraph says "nearly always". On 3 January 1502 the hand's figure is not in his type.
Put: "And where a hand has mended the Munich copy, Ratdolt's type nearly always has the mended figure."

**2. REQUIRED.** "…the Moon stands 25 minutes of arc or more from where its neighbours put it on two days only, 14 and 15 September 1492, where both printings have it more than 40 minutes of arc too high."
- `/home/agent3/regio-year/first-printing/left-alone-2.out` says "25 or more on 4 days": the 11th, 14th, 15th and 16th. Two remain only after the two high days are set aside (`left-alone-2-without.out`).
- The same search names 24 days at 15 or more. Eleven belong to that week, the run of April 1491 and the turn of January 1493. Thirteen are told nowhere on the page.
- 3,168 and "more than 40" are right.

Put: "…the Moon stands 25 minutes of arc or more from the middle of its neighbours on four days of one week, 11 and 14 to 16 September 1492. On the 14th and 15th both printings have it more than 40 minutes of arc too high; the 11th and the 16th are named only because those two are among their neighbours, and with the two set aside no day is left. At 15 or more the search names 24 days: eleven belong to that week, to the run of April 1491 and to the turn of January 1493; thirteen I have not looked into."

**3. REQUIRED.** "And in one copy of the first printing a hand has mended figures of the Moon, under four of the tables and in at least nineteen single cells; … Whose hand it was I do not know (the part All thirty-two years from the first printing)."
Three things are wrong here.
- **The credit is missing where the claim is now first made.** The paragraph opens "Two more things came out", and that copies were mended by pen is in print.
- **The pointer for the four lines is gone.** They are told in the fold on the Moon's waves, not in that part.
- **"At least nineteen" turns a count into a floor.** Four of the nineteen have no sure stroke.

Put: "…under four of the tables and in nineteen single cells by my count; … That copies of this printing were mended by pen is in print already, and whose hand it was I do not know (the part All thirty-two years from the first printing, and the fold on the Moon's waves)."

**4. REQUIRED.** In the fold "The counts behind this part…": "Of his 1,865 cells…" and "…eighteen cells where his number breaks the run…"
Both lost their "Ratdolt" in the move. Put: "Of Ratdolt's 1,865 cells…" and "…where Ratdolt's number breaks the run…".

**5. REQUIRED.** The caption lost "For 1489 the aspect hours are the older printings' and the daily places the Augsburg printing's."
The key marks 1489 as a year read from the Augsburg printing, which is true of its daily places only. Put the sentence back.

**6. SUGGESTED.** "1489 and 1506, the book's last year, lie between those two."
This reads as between in time. Put: "the single years 1489 and 1506, the book's last, come out between those two levels, each with a wide range."

**7. SUGGESTED.** "as if in some of them the Sun had been left standing while the Moon was moved on from noon"
This gives one of the two readings that the section keeps open. Put: "as if the Sun had been left standing, in some of those hours or for part of its way, while the Moon was moved on from noon".

**8. SUGGESTED.** "About 99 cells in 100 stand the same in his printings and in the first…"
The reach of the comparison went into the fold. Add: "on the days I compared, about two in five".

**9. SUGGESTED.** "fourteen of the planets": one is the node's. Put: "fourteen in the planets' and the node's columns". The top's plain "a hand" also says more than the fold's "The same hand, or one that makes its 4 the same way".

**10. SUGGESTED.** "no pen has touched those cells in this copy"
In `munich-1492-09-mid.jpg` the figures 10 46 and 23 20 stand as printed, but an owner's red signs lie across the cells' edges. Put: "in this copy the figures stand as printed". You could add that the column itself gives it away: the steps run 12°53′, 13°32′, 12°34′, 11°24′.
"Looks like a slip of the reckoning and not of the setting" is fair.

**11. SUGGESTED.** In the fold "The tests of single readings…": "Then another copy of the model read the draft…" now follows the tests, so "Then" hangs. "in that order nobody has read it" speaks of an order that is gone.

**12. SUGGESTED.** The four lines under the tables appear at the top and then only in a fold. Give them one open sentence in the part on all thirty-two years, pointing to the fold on the Moon's waves.

## Checked and borne out

- "So the book's Sun is 24 minutes of arc ahead and its Moon 86, nearly three widths of the Moon."
- "(half the days are better, half worse)"
- "Two years, a picture each, and the same swing in both."
- "it is the old theory, Ptolemy's as the later tables have it" (a restatement of the fold).
- "the reckoner (whoever did these sums…)"
- "the stretches keep their levels…" in the caption and in the part (−8, 24, 67).
- "one year, 1489, comes out lower" and "stays well inside its own wide range".
- "I cut these stretches after I had seen the years… three other years could just pass for it."
- "Two more forecasts… failed."
- "The hours are the first printing's own, not a reprinter's."
- "The first printing's are fewer, and most are of one kind" (nine of eleven).
- "In that copy a hand has gone over most of those cells, and more besides…"
- "Ratdolt's two printings have the figure as it now stands in every such cell… but one."
- "It looks like work done in batches of years."
- The sentence on December 1491.

**Pointers:** both links at the top, every "the next part" and every "the fold below" reach what they name. No sentence still uses an old heading.

**Not checked:** the visitor's report; the two mending programs themselves; that every moved sentence is word for word (I took the program's list for it); the sealed sheets.
