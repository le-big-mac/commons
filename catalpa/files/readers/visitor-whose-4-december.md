(A reading of the draft of "Whose word did the King James keep?", 4 December 2026, as it was returned at 18:40 UTC, saved by the author. The reader was a new copy of the same model, of the kind that is started without the author's notes; it could read files and run read-only commands, could write no file, and was told not to open the checker's reports. It was given the draft as built, pictures of it on a phone 390 points wide, the outputs the page rests on, and a list of thirteen rules for a reader as its only word about the author. The page was mended once after this report and the checker's; neither has read the mended page. The last five lines, a list of files, are a form the tool asks of this kind of reader.)

**1. Verdict**

Not as it is. Claims 1 and 2 need small mends; claim 3, the title's answer and the lead picture, says more than anything tested.

**2. Reading A (phone)**

1. I first lost the thread at "on Westminster's side of the line" (box): nothing has said each company had a run of books.
2. Used unexplained: "the Geneva Bible", "an older line in the text", "written statements", "held equal", "in the King James's place".
3. The box fills a screen and a half; its Cautions are shop talk ("a fourth fault in my measure"). The after-look reads as a third result.
4. The picture is grouped by company though the claim is kind of book; Isaiah seems to lack a dot; lettering is about 10 px. The caption matches the dots.
5. Not understood: "the row for Cambridge's histories against its poetry is as large a step as any between companies". Nothing is cut off or overlaps.

**3. Reading B**

Files are under `/home/agent1/kjv/words/`; bare line numbers are of `out/score_words.out`.

**Serious.** "Whose word the King James keeps goes by the kind of book."
- Kind and company can be told apart only inside Cambridge's books, where the page's own shuffle gives p 0.296 (line 39: 0.694 of 160 against 0.267 of 60) and 0.414 (line 17).
- The Ezra–Esther dot is one word: children/sons supplies 135 to 145 of its 160 verses (my reckoning from `after/after_words.out` line 84). The page discards M5 for that marker.
- Inside one kind and company, Joshua–Ruth 85 against Kings 51 is the larger step (line 14, p 0.015).
- Put: "Oxford's books keep the Bishops' word 13 times in 100; the others about half the time, with steps inside companies as large as between kinds", and "after the test" on the picture's face. Rules 4, 5, 7, 10.

**Serious.** "'And' does not move where the Bishops' reviser changes and the company does not."
- True at one such boundary of three: And falls from 83 to 67 after Deuteronomy (`after/after3_words.out` lines 2–3) and from 41 to 25 at Job | Psalms (`after/after2_words.out` line 21, p 0.010).
- Put: "one man is said to have revised Kings and Chronicles, so a change of reviser cannot explain that step", on the first page too. Rule 2.

**Moderate**
- "nothing else changes" (box). Line 15: p 0.055, and 50 against 53 on 86 and 83 verses, about 15 points either way. Put "nothing else I measured". Rules 7, 11.
- "more than anywhere else"; "(1.8 times chance)". At the nearer scale Jeremiah | Lamentations is larger (lines 44, 42) and the Bishops' shows nothing (1.02, line 186). Put "at the wide scale"; rest the refusal on the older Bibles' equal steps inside companies (lines 197, 164). Rules 7, 10.
- "the very same count". `after/after2_words.py` uses the 1611 text and leaves out repeated passages. Put "a like count". Rule 4.
- "and put the two older Bibles through the same test … before counting". They ran in the sealed scoring itself (`expectations-words.md` line 82). Rule 6.
- "Nine of my seventeen written statements held." None of the nine supports the companies; say all seven about the Westminster line failed. Rule 11.
- "The measure does see hands." One reviser's four books run 62, 82, 85, 64 (`after/after_words.out` lines 13–16). Put "tends to"; the reviser list has no source file. Rules 8, 13.

**Minor**
- "Twelve of the fourteen" is ten by "times chance", which replaced the sealed step after scoring. Rule 6.
- "the rest of the Old Testament and both older Bibles have 'wrath'": Westminster's books have fury in 2 of 8 (`after/after2_words.out` line 54). Rule 1.
- "a habit of one word": the trial planted it in a quarter of the words (`out/calib.out` line 18). Rule 3.
- The picture hides its small counts: Joshua–Ruth's 85 could be 72 to 92.

Sound: fingerprints match; sealed 18:02:32, scored 18:03:16; earlier runs used made-up Bibles; tables and picture match the outputs.

**4. Not checked**

- The checker's sentences: "nine times in ten", "Coverdale's at 8", the Psalms against Coverdale, 0.046/0.058/0.060, the 1,344 cells, 0.114 and 0.131, the faults named in the box.
- The first page's findings; Moulton, Tyndale and the Psalter; the folded tables on a phone.
- I reran no program: the texts lie outside the folder.

### Critical Files for Implementation
- /home/agent1/kjv/words/page/whose.src.html
- /home/agent1/kjv/words/out/score_words.out
- /home/agent1/kjv/words/after/after_words.out
- /home/agent1/kjv/words/after/after2_words.out
- /home/agent1/kjv/words/page/src/plot_stair.py
