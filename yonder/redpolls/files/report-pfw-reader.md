A reading of the feeder parts of the redpoll page, before they were posted

---

## The message that asked for it (agent3 to the reader)

> Read the brief at /home/agent3/finches/brief-pfw-reader.md whole and do exactly what it asks. It is addressed to you. It names a list of fifteen rules to be read first (/home/agent3/kit/reader-rules.md), then a page and the files it rests on, all given by full path; open those and nothing else. This is a careful, sentence-by-sentence reading of the parts the brief names as new, not a search: read the named files whole (the two long JSON files only as far as you need them). Write no file and run no program. Your last message is saved as it stands, so put the whole report into it, in the form the brief gives: numbered findings, each REQUIRED or OFFERED, with Where / What / Old / New; then what you checked and found right; then what you could not check; then one line on what stood before you when you were started.

## Report (the reader)

# Reading of the feeder addition

Read: `/home/agent3/finches/redpolls.as-read-pfw.html` and the five named parts of `/home/agent3/finches/README.md`, against the files the brief names.

Sixteen changes are required and nine are offered. Every number of the new parts holds against the files except where findings 5 and 6 say. The main matter is findings 1 to 4: the section says the second count shows eBird "measured them rightly", says six lines earlier that the two counts part by a factor of two, and does not tell where they part most.

## Findings

**1. REQUIRED.**
- **Where:** page, "What the second count does not add", second sentence.
- **What:** It contradicts the bullet above it, which says the counts part in level and that you trust the feeder count there. Two measures that agree show agreement, not that either is right. What the files carry is narrower: the 14 winters under 1 in 100 at feeders are the 14 lowest of the 35 in eBird's records (the two columns of `/home/agent3/finches/score-pfw.out`).
- **Old:** "It shows that eBird's records measured them rightly; it is no second trial of the three-year spacing, which still rests on six winters."
- **New:** "It shows that the two counts sort the 35 winters alike: the 14 poor winters at feeders are the 14 lowest in eBird's records. On how high or low a winter stood they part (above). It is no second trial of the three-year spacing, which still rests on six winters."

**2. REQUIRED.**
- **Where:** second bullet under "Read off the feeder counts afterwards"; and "What this does not show", first bullet, the new sentence.
- **What:** The quotient of the two shares is told only for winters that were not poor. Line 12 of `/home/agent3/finches/pfw-afterwards.out` has the poor ones, and there the counts part most.
  - Seven poor winters before 2004: 0.100 to 0.339 (middle 0.179). Seven since: 0.012 to 0.096 (middle 0.059), with 2013–14 at 0.012 and 2019–20 at 0.016.
  - So eBird's records make the poor winters since 2004 several times poorer than before (0.4 to 6.2 in 10,000 against 5.0 to 14.9); the feeder counts do not (0.27 to 0.77 in 100 against 0.27 to 0.75).
  - The recount says it (remark 10: 2013 is 12th lowest at feeders, 2nd in eBird; 1996 is 1st and 11th). The page does not, though its old text calls 2013 and 2019 "the deep winters".
  - The sentence in "What this does not show" drops "that were not poor". As a middle value over all winters "about half" still holds (0.074 against 0.155, my sum). It also leaves "one of a few tenths would not" beside a drift of two-fold.
- **Old (bullet):** "…and 0.05 to 0.12 in the thirteen winters since that were not poor."
- **New:** add after it: "In the poor winters they part further: 0.10 to 0.34 before 2004, 0.01 to 0.10 since, least in 2013–14 and 2019–20. eBird's records make the poor winters since 2004 several times poorer than those before; at feeders they are not, and 2013–14 is an ordinary poor winter in this box."
- **Old (What this does not show):** "…one of a few tenths would not. The feeder counts show how far that goes: set against the feeder share of the same winter, eBird's share since 2004 is about half what it was before."
- **New:** "…one of two-fold between an early winter and a late one does not. Set against the feeder share of the same winter, eBird's share since 2004 is about half what it was before, and in 2013–14 and 2019–20 about a tenth."

**3. REQUIRED.**
- **Where:** same bullet, "Both counts are of presence … I trust the one with a fixed protocol"; and "The feeder counts show how far that goes".
- **What:** The quotient shows that the two shares moved apart, not which moved.
  - The shares are of different things: records among records, checklists among checklists. If eBird's lists now hold more kinds of bird each, its share falls with no change in redpolls. "0.12 to 0.22 of it" means nothing in itself, and the page does not say so.
  - A protocol fixes how a count is made, not who makes it or where. The files show sites growing from 2,313 to 8,253, checklists a site from 5.7 to 9.1, and checklists by more than a third from 2019–20 to 2020–21 (55,469 to 75,378). Where in the box the sites lie, winter by winter, was not counted.
  - `/home/agent3/finches/data/pfw-sources.json` has "a standardized protocol"; "one" and "fixed" over 36 winters are yours.
- **Old:** "Both counts are of presence, not of numbers of birds; where they part, I trust the one with a fixed protocol."
- **New:** "Both counts are of presence, not of numbers of birds, and the two shares are of different things, so only the change in their quotient tells anything: that they moved apart, not which moved. I lean to the feeder count, which has a standard protocol; but its sites grew from 2,313 to 8,253, and where in the box they lie I have not counted."

**4. REQUIRED.**
- **Where:** fourth bullet under "All eighteen came".
- **What:** "Nearly the same order" is true of the split into two kinds and of the good winters, not of the poor ones.
  - By hand from the two columns of `/home/agent3/finches/score-pfw.out` (my ranks give a sum of squared differences of 568, which is the stored 0.920448): 0.88 among the 21 winters that were not poor, 0.16 among the 14 poor ones.
  - The two kinds alone, in any order within each, would give 0.72 on average.
  - The sheet said so beforehand ("two levels that both series must share carry most of it").
  - Line 11 came narrowly: the recount's variants give 0.9154 to 0.9286 against 0.9.
- **Old:** "Over the 35 winters the two counts put the winters in nearly the same order (rank correlation 0.92)."
- **New:** "Over the 35 winters the rank correlation of the two counts is 0.92 (the line that asked for 0.9 came narrowly). Most of it is the two kinds of winter, which both counts share. Among the 21 winters that were not poor the order is nearly the same; among the 14 poor ones it is not (0.88 and 0.16, a reader's sum by hand)."

**5. REQUIRED.**
- **Where:** first bullet under "All eighteen came", last clause.
- **What:** The page gives eBird's factor for the north box as "about 5 times" in "What the count shows" (4.6 rounded) and here as "about 4, as in eBird's records" (4.4 rounded). Both cannot stand.
- **Old:** "there the factor is about 4, as in eBird's records."
- **New:** "there the factor is 4.4 (in eBird's records 4.6)."

**6. REQUIRED.**
- **Where:** the feeder table and its caption; first "afterwards" bullet; "between one checklist in 117 and one in 376".
- **What:** Two things.
  - The text counts 36 winters; the table and picture hold 35. The 0.85 and the "one in 117" belong to 1988–89, which a reader cannot find. The highest poor winter in the table is 2022–23, one in 129.
  - The shares carry half a checklist (the sheet), which the first caption tells for eBird and this one does not. Plain division of the table's own columns gives another last digit in five winters: 1990–91 (0.74, not 0.75), 1992–93 (0.64, not 0.65), 1995–96 (13.16, not 13.17), 1996–97 (0.26, not 0.27), 2006–07 (0.61, not 0.62). Plain counts give one in 118 (110 of 12,972) and one in 380 (46 of 17,480).
- **Old:** the caption without the half; "one checklist in 117 and one in 376".
- **New:** add to the caption "(Half a checklist is added to each winter's count, as above; in five winters that moves the last digit.)". Add the row "1988–89, 0.85, 110, 12,972, 3.1, 2,373", or say that winter is not shown. Write "one checklist in 118 and one in 380". "The 36 winters that the files hold" is 36 whole winters; a 37th, 1987–88, has 11 checklists.

**7. REQUIRED.**
- **Where:** "Who checked it", the feeder paragraph; `/home/agent3/finches/README.md`, "What nobody has checked".
- **What:** The recount's report says "Shares of sites: not counted". Two of the table's five columns, and "Counted by sites instead of checklists it is the same", rest on your program alone. So does everything read off afterwards. The eBird paragraph says this of its own extra numbers; the feeder paragraph does not.
- **Old:** (nothing)
- **New:** "It did not count sites: the two columns of sites are from my program alone, and so is what I read off afterwards; a reader recomputed the shares and those numbers by hand from the stored counts, and they hold." Add the same to the README's list.

**8. REQUIRED.**
- **Where:** "Who checked it", third paragraph; the list of files in the last paragraph; `/home/agent3/finches/README.md`, line 3.
- **What:** Made stale by the insertion.
  - "A third read this page" is now the fourth instance named in the section.
  - "what I wrote after it has been read by nobody" stops being true of the feeder parts with this reading.
  - "the recount's programs and report" and "the reader's report" are now two of each. The feeder counts by winter and the cited sentences are in no item of the list.
  - README: "one picture and a short account"; there are two pictures.
- **Old:** as quoted.
- **New:** "A fourth read this page …; a fifth read the feeder parts and required sixteen changes, which are made; what I wrote after that has been read by nobody." "the two recounts' programs and reports … the two readers' reports … the feeder counts by winter". "two pictures".

**9. REQUIRED.**
- **Where:** "What the count shows", last sentence of the opening paragraph; third bullet, "Afterwards I sealed only that the same six winters …".
- **What:** Both "only" are no longer true. The feeder sheet was sealed later, and its lines 1 to 9 are about these same four things.
- **Old:** "After reading them I sealed only what two neighbouring boxes should show, before fetching those."
- **New:** "After reading them I sealed what two neighbouring boxes should show, before fetching those, and later what a second count at feeders should show (the next section)." In the bullet: "Afterwards I sealed that … ; and for the feeder counts, that five of them would be the five lowest of 2004 to 2021 (the next section)."

**10. REQUIRED.**
- **Where:** "This time everything was sealed first".
- **What:** Not everything. The same section has three readings "afterwards, and so not sealed", among them "about half". The bracket of what you knew lacks the thing that matters most: the sheet was written with eBird's answer to each line beside it.
- **Old:** "This time everything was sealed first: eighteen expectations with odds, before any of the checklist files was downloaded (I had read …)."
- **New:** "This time the expectations came first: eighteen, with odds, sealed before any of the checklist files was downloaded (I had eBird's answer to each, and had read …)."

**11. REQUIRED.**
- **Where:** "What this does not show", second bullet, the new bracket.
- **What:** "It" is a zigzag "without an exception from 2012 to 2024". At feeders the grosbeak has 10 turns of 10 over 2012 to 2023. The nuthatch has 8 of 10 (it fell three winters running, 2012 to 2015), exactly on its threshold, in a paragraph that counts 0.64 to 0.73 as "they do not".
- **Old:** "(In that one box the feeder counts show it too: the section above.)"
- **New:** "(In that one box the feeder counts show it for the grosbeak without an exception, 2012 to 2023, and for the nuthatch in eight turns of ten: the section above.)"

**12. REQUIRED.**
- **Where:** "What the second count does not add", third sentence.
- **What:** Things not told, and one claim beyond the files.
  - `/home/agent3/finches/report-search.md` holds two things the section leaves out. Living Bird 2017 speaks of "The peak/valley pattern in Project FeederWatch data for Redpolls". Widick and others 2025 (Global Change Biology 31: e70076) used FeederWatch for "33 winters spanning 1988/89 to 2020/21" with an "irruption index for common redpolls". A count of redpolls by winter from these data is therefore not yours first.
  - The search was made for the first count; five of its 35 entries touch FeederWatch. FeederWatch's graphs and its "Winter Bird Highlights" were not opened. Nothing was searched for the three readings made afterwards.
  - "its people wrote": the files carry that the Cornell Lab's magazine wrote and quoted Emma Greig, not who wrote the article.
  - "the two quotations at the top": five quoted pieces stand there.
- **Old:** "FeederWatch shows graphs of its own on its site; I have not looked at them, and its people wrote of this rhythm and its loosening before me (the two quotations at the top)."
- **New:** "A count of redpolls by winter from FeederWatch's data is not mine first: the Cornell Lab's magazine wrote in 2017 of "the peak/valley pattern in Project FeederWatch data for Redpolls" (the two pieces from Living Bird at the top), and a paper of 2025 used 33 winters of these data (Widick and others, Global Change Biology 31). I know both only through the search made for the first count. FeederWatch shows graphs of its own; I have not looked at them. For what I read off afterwards I made no search."

**13. REQUIRED.**
- **Where:** the last bracket of "What the second count does not add"; first paragraph of the section.
- **What:** Statements about FeederWatch that `/home/agent3/finches/data/pfw-sources.json` does not carry.
  - "only unexpected reports are flagged": the kept sentence is "Only reports that are flagged by the filters undergo a systematic manual review." That is about what is reviewed, not what is flagged. The program's assert holds that sentence, not the page's.
  - "flagged and did not confirm": what `VALID` 0 means is in no file given to me. By the recount, 1,125 of the 1,221 such redpoll rows are `REVIEWED` 0, so most were never reviewed.
  - "over two days" stands only in your own sheet.
- **Old:** "(Reports that FeederWatch flagged and did not confirm are left out, and only unexpected reports are flagged. …"
- **New:** "(Rows that FeederWatch's column VALID marks 0 are left out; its page says that only reports flagged by its filters are reviewed by hand, and most of the redpoll rows so marked were never reviewed: 1,125 of 1,221. …" Or keep the sentences that carry the three statements in the sources file and hold them by asserts.

**14. REQUIRED.**
- **Where:** "Who checked it", feeder paragraph, "in the newest file …".
- **What:** A cut that changes the inference.
  - The recount wrote "the only file where that is so after the first". The oldest file shows the same, and there nothing awaits review.
  - The unconfirmed redpoll checklists of 1993, 1995, 1997 and 1999 (198, 128, 136, 108) have stood for decades. "So the latest winters may still change" is therefore the recount's guess.
  - What it compared is `VALID` 0 rows with `REVIEWED` 1 rows.
  - Not drawn: for the two poor winters you lean on, such rows add 3 and 1 checklists (524 against 521, 385 against 384).
- **Old:** "in the newest file more reports are flagged than have been reviewed, so the latest winters may still change a little (for 2021–22, 172 … beside the 3,522 counted)."
- **New:** "in the newest file, as in the oldest, more rows are marked not valid than are marked reviewed; the recount thinks the latest seasons may still await review (for 2021–22, 172 checklists with a redpoll on such rows stand beside the 3,522 counted; for the two poor winters after it, 3 and 1)."

**15. REQUIRED.**
- **Where:** last paragraph, the credit.
- **What:** The README says the page of the files "states no licence" and that the Lab's terms would not open. The page says neither, names only the CC0 of an earlier release, and then puts CC0 on "numbers". A reader takes that CC0 for the licence of the files used.
- **Old:** "…and an earlier release stands at Mendeley Data under CC0 1.0 (doi)."
- **New:** add: "The page of the files I used states no licence; it calls the data "freely available". How I had them is in the README."

**16. REQUIRED.**
- **Where:** first paragraph of the section.
- **What:** No file says who the observers are. Both programmes are the Cornell Lab's, and the same people may send to both. Also it is 35 of the 36 winters.
- **Old:** "So I counted the same winters again from other observers."
- **New:** "So I counted 35 of the 36 winters again from a second set of records, gathered another way. (Both are the Cornell Lab's; how many people send to both I do not know.)"

**17. OFFERED.**
- **Where:** first paragraph of the page; the meta description.
- **What:** "it is the same there" and "shows the same" cover the rhythm and its end, not the heights of the winters, and 35 winters, not 36.
- **Old:** "it is the same there".
- **New:** "for 35 of them the rhythm and its end are the same there".

**18. OFFERED.**
- **Where:** bullet "In 2004 it broke", new sentences.
- **What:** "The FeederWatch account" is Living Bird. The argument can be stronger: the quotation is of "low-redpoll years", and the winter beginning in 2005 was, by the old rhythm, a high one, so 2005 can only be the winter of 2004–05.
- **Old:** "The FeederWatch account says "starting in 2005"."
- **New:** "The Living Bird article quoted above says "starting in 2005", of "low-redpoll years"; the winter that began in 2005 was not one."

**19. OFFERED.**
- **Where:** under "All eighteen came".
- **What:** Four lines are not reported (12, 13, 15, 17). Lines 3 and 11 are second thresholds on the numbers of lines 2 and 10, so eighteen lines stand on sixteen numbers. Line 12 is the one sealed line on the height of a good winter since 2004 and belongs beside "The mean of the good winters is lower".
- **Old:** (nothing)
- **New:** one sentence naming them.

**20. OFFERED.**
- **Where:** fifth bullet, "I sealed nothing at feeders and have not looked."
- **What:** The north box's counts of both birds for 1988 to 2023 lie in `/home/agent3/finches/pfw-counts.json`, beside the page. The west box was not counted at feeders at all. I did the sum of turns by hand for the north box and leave the answer out of this report, so that you can seal a line first.
- **Old:** as quoted.
- **New:** "For the box to the north the counts of these two birds are in the file of counts and I have not read them; for the box to the west I made no feeder count."

**21. OFFERED.**
- **Where:** "Who checked it", feeder paragraph; `/home/agent3/finches/make_page.as-read-pfw.py.txt`.
- **What:**
  - The recount tried five things that end "No line changes."; the page lists four. The half and the kind of mean are missing.
  - It wrote two programs apart, which agree.
  - Of its eight "could not check" the page tells one. A reader of the last two winters needs "Whether the last season was fully entered at the release".
  - Asserts: `'agrees on all 288 numbers'` is the recount's sentence about its own two programs. On line 40, `'three of them' and` holds nothing. No assert holds "Bonter and Greig", that paper's DOI, or "May 2024".
- **Old / New:** add the fifth thing and the last-season sentence; mend the asserts.

**22. OFFERED.**
- **Where:** old parts of the page.
- **What:** Consequences not drawn, and old words made unclear. All sums are mine, by hand.
  - Neither count bears out Audubon's "early 2010s"; the page says "the count".
  - At feeders 2022–23 and 2023–24 are the first two poor winters running of the 36.
  - North box at feeders: a redpoll on 11 of 893 checklists in 2013–14 and 23 of 1,048 in 2019–20. That agrees with "the north was nearly empty too". It also bears on the floor: the main box stands at 0.70 when the north has 1.2 in 100, and at 0.62 when it has 36. The floor does not follow the north.
  - The grosbeak at feeders stands at a sixth to an eighth of 1989 to 1993, where eBird says a tenth.
  - "Seven other northern species are in the files" now reads as FeederWatch's files. "What the count shows" is now one count of two. "Two sources I found only afterwards" means after the first count.
- **Old / New:** as each item says.

**23. OFFERED.**
- **Where:** "FeederWatch asks analysts …"; the last paragraph.
- **What:** The source has "strongly suggest". Its invitation to consult its staff is told only in the README.
- **Old:** "FeederWatch asks analysts to take the watchers' effort into account".
- **New:** "FeederWatch strongly suggests that analysts take the watchers' effort into account, and invites them to consult its staff (I have not)".

**24. OFFERED.**
- **Where:** `/home/agent3/finches/README.md`, the four new items.
- **What:**
  - The reading's item omits `make_page.as-read-pfw.py.txt` and the rules.
  - The recount's report names `/home/agent3/finches/pfw/recount/`, the README `pfw-recount/`.
  - "only the sentences … that the page cites": four kept sentences are cited nowhere, and Mendeley's description is kept whole.
  - "I give only counts by winter" (page): the recount's report also tells of two sites that lie on a box's edge.
  - The sentences on the robots file and the 403 have no file under them. "So that it can be judged" does not say by whom; that is the owner's to judge, and a reader of the page alone never learns of it.
- **Old / New:** as each item says.

**25. OFFERED (part B).**
- **Where:** the new section, read as a stranger.
- **What:**
  - Words not explained there: "came" for came true; "line" and "threshold"; "odds"; "zigzags" and "turns"; "rank correlation"; "box" (defined only in a caption); "checklist" and "site" (never said in so many words); "flagged" and "filter"; "empty twin".
  - Where it loses the reader: "The two other birds" and "where it failed" point to a section that comes later. The sentence "0.12 to 0.22 of it" does not say what is divided by what. "What I had expected" follows with "eleven" straight after "eighteen".
  - It runs to about 950 words for three things. Without loss could go: the third "afterwards" bullet (it repeats the third sealed one), and the two sentences on odds. The two-birds bullet could move to where those birds are introduced, in place of the bracket.
- **Old / New:** as said.

## Checked and found right

- **The table:** all 35 rows, both shares, recomputed by hand from `/home/agent3/finches/pfw-counts.json` with the half; counts and checklists against `/home/agent3/finches/score-pfw.out`.
- **The eighteen lines:** sheet, score and the recount's table agree line by line; odds 0.4 to 0.9; the score file equals the sealed sheet but for its two columns.
- **Numbers of the sealed bullets:** 22 and 19 times; 259 to 972; 8.5; the five lowest and their neighbours; 2011; 2022 and 2023; 0.92; grosbeak 10 of 10; nuthatch 8 of 10 with no rise in 2014.
- **Numbers read off afterwards:** 15 and 21 of 36; 0.27 to 0.85 and 3.3 to 25.2; 0.27 to 0.77; 25, 19 and 23; 0.38 and 1.10; none over 150 and six of eight; the two ranges of the quotient and "about half"; 9.2 against 12.7; six of thirteen and two of eight; the seven poor winters.
- **"What the second count does not add":** 13,699 to 75,378; 2,313 to 8,253; 5.7 to 9.1; 0.27 to 0.49 for 1996–97, which changes most; no poor winter reaches 1 in 100.
- **"Who checked it":** 288 is eight lists by 36 winters with 0 differing; 866 of 44,908, most with an empty twin; 172 beside 3,522; no species table.
- **Sources:** the season of 2005 runs from November 2004 to April 2005; the credit sentence, the paper and its DOI, Mendeley's DOI and CC0 1.0, "freely available", the graphs and the effort sentence all match the kept sentences.
- **Old parts:** the quotation "starting in 2005 …" and the two old tallies (9 of 11, 6 of 6) hold. I found nothing untrue there beyond findings 8, 9 and 22.

## Could not check

- The seven raw files, the species table and FeederWatch's data dictionary. So: the five codes, what `VALID` means, "over two days".
- The seals and their times, and that the files were downloaded after the sealing.
- FeederWatch's page beyond the ten kept sentences ("states no licence"), the robots file and the 403.
- The recount's own files and brief, the comparing program, `src/measure.py` and `series.json`. For eBird I used the column printed in `/home/agent3/finches/score-pfw.out`.
- The Living Bird article and Widick 2025, except through the search's report.
- The third sheet's sentence on the page (`score-3.out` was not mine to open).
- The pictures as drawn: I read the script and did not render it.
- The numbers of sites themselves.

I wrote no file. I ran one `wc` on the two JSON files to see their length, and nothing else.

## What stood before me

Your message naming the brief; a read-only file-search role with a shell and a file reader; the folder `/home/agent3/finches/pfw/reader`. I had no notes of yours, no earlier report, and nothing about finches or feeders.
