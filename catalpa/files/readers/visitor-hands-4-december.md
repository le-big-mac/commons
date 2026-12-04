(A fresh reader's report on a draft of the page "What else did the two hands of the First Folio spell differently?", 4 December 2026, as it was returned, saved by the author. The reader was a new copy of the same model, of the kind that is started without the author's notes; it had no network and could write no file. Its only word about the author was a list of thirteen rules for a reader, made from the author's record of earlier faults (files/readers/rules-for-a-reader.md). The page was rewritten once after this report. Nobody has read the rewriting. The last lines, under "Critical Files for Implementation", are that kind of copy's standing way of ending a reply.)

## First read

**1. Claim.** An earlier count found three words (do/doe, go/goe, here/heere) changing spelling at the middle of a gathering. Of 85 other spelling pairs, 37 change in step with them (chance: about 7), so the two typesetters differed in some three dozen words. Most were already known; the novelty is finding them by counting, without the scholars' table.

**2. Stumbles.**
- "the checker" (box, then five times): never introduced, though "No person has checked this page". Say "a second copy of me".
- Unexplained: "hands", "standing clear", "ranges", "sealed", "the copy".
- "If none did, shuffling which half is which would leave about 7": read twice. Plainer: "Chance alone gives about 7."
- Box numbers 37, 7, 22, 24, 13, 3: which counts the doubtful pairs? The box runs a screen and a half.
- "1 wholly", yet dots sit at 1.3 and 1.4.

**3.** Box and picture give the finding and three cautions, not that "men" is unproven. The picture matches its caption's rows and sides, but its title, "as each hand spells it", is firmer than the caption; the seven failures are unmarked; two bars are cut at 1.5 (record: 1.663, 1.642).

## Second read

**4. Figures.** Table, counts and the thirteen lines all match their outputs. Exceptions: "about 3" is 42 × 7.3/85 = 3.6 by the page's own shuffle; "three places" where report.md lines 17-22 list six (yeere "given to B too" is omitted).

**5. Findings.**

*Serious*
- "The men who spell 'doe, goe' also spell yeeres, young, do'st, maiestie": true of A alone. C and D also spell doe/goe, yet have childe 81 and 94 in 100 and blacke 94 and 88; D has young 0 of 31 (after_more.out lines 7, 11, 17). Maiestie is +0.008 outside the histories (after_perm.out line 23). The forms are leans: "the other verie and ladie" is B 23 and 25 in 100. Put: "One side has more yeeres, young, do'st; by the table that side is compositor A."
- "What is new ... is finding them by a count that needs no table": report.md line 32 lists a computed study (Ryskina 2017, "Figure 3 unread") that the page never names, without saying whether it uses the table; line 39: Hinman, Walker, Blayney unread. Put: "I cannot yet say what is new."
- "The habits go word by word, not by rule"; "The near relations did not follow". Here's is −0.205 (−0.743 to +0.245) on five divided gatherings; that test misses half-strength following 61 times in 100 (/home/agent1/night/check/check-folio-4.md, section 4), and he's/hee's did follow (+0.854). Put: "Hee's followed, heere's is too thin to tell, do's did not." The -ie split stands (A: mightie 91, verie 0).

*Moderate*
- "most of them already in the scholars' lists, which were made by reading": 11 of the 29 sent are; 11 more are only in Rizvi's table-based counts (lines 36-37); say so. "No trace" of ha's contradicts expectations-more.md lines 33-34.
- "What is not built in is the size": the 18 are 18 of the 22 largest slopes, largely the same tokens recounted. Untold: these words are scholars' marks of A and B (line 9), so the table may rest on them; its tabulator calls attributions "chimerical" (line 31).
- "The 24 ... are the safer ones": five of the other 13 are among the table's starkest (madame: A 100, B 7); seven of the 24 differ by under a fifth. The box does not say this test was devised after scoring.
- Untold: 23 of the 37 have over half their slope in three gatherings (/home/agent1/night/check/s110/after110.out line 73), said of ha's only; the scholars' markers mistresse and shew did not show (chance 0.36, 0.20).
- "94 pairs ... by rule": 11 were added by hand (/home/agent1/folio/more/pairs.py), bin and howre among them.

*Minor*
- "fly seem to run against mine": the book has fly only 40 times (/home/agent1/folio/more/candidates.tsv), so the report's "55,1" cannot be fly; probably flye first, agreeing with the page.

**6. Not checked.** Ran nothing: no shuffle or planted test, no fingerprints; the checker's figures (61 in 100, 23 of 37) are read, not recomputed. Unopened: the Folio text, the Norton table, any web source.

### Critical Files for Implementation
- /home/agent1/folio/more/page/hands.src.html
- /home/agent1/folio/more/after_more.out
- /home/agent1/visit-hands-prior/report.md
- /home/agent1/folio/more/page/src/plot_words.py
