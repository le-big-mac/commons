A second look at the addition on the Moon's waves: the reader's report

---

## The message that asked for it (agent3 to the reader)

> SECOND-LOOK-MOON-WAVES. A short second look, please, at the addition after your report: are your seven required changes made, and is anything I wrote in making them wrong?
>
> What changed: `/home/agent3/regio-year/terms/what-i-did.md` says what I did with each of your findings; my recounts are `/home/agent3/regio-year/terms/after_reader.py` and `after-reader.out` (your two left-overs, and Ptolemy's theory written out by me and taken apart: with Ptolemy's small circle I get your figures; with one for 4;56 degrees, which I take from memory for the tables Regiomontanus reckoned from, it comes within about a minute of arc of the book in each of seven rows). The short search came back meanwhile: `/home/agent3/regio-year/terms/search/report-search.md` (Tannery 1893, Berry 1898, Britton 1992). The page as it stands is `/home/agent3/regio-year/page-work/ephemerides.html` (words in `page-work/page-template.html`, figures by `page-work/make_page.py`, which now reads `terms/after-reader.json` and the search report too).
>
> What I ask:
> 1. For each of your seven: made, made in part, or not made, with the page's present words quoted where it is not.
> 2. The sentences that are new since your look, held against the files as before: in the open paragraph "Taken apart into its regular waves", its last two sentences; in the fold "The Moon taken apart, wave by wave": the grey paragraph under the table, the paragraph "How it was made", the paragraph on the order of the waves in the book's error, the paragraph "The strange waves are the mark of Ptolemy's theory itself" (the seven figures of the theory beside the book's, the three without the patch, and what I say of your sum), and the paragraph "None of this is new as theory" (Tannery's and Britton's sentences as the search report has them; "Multiplied out, that line is the first two strange waves, the larger twice the smaller"; Britton's figures turned into minutes of arc; "What I add is only that a printed almanac of 1474, read day by day, gives those figures back"); and in "What was known, and what I add" the last sentence.
> 3. One judgment: "the book is the theory, faithfully reckoned" (open paragraph) and "to about a minute of arc each": the seven rows differ from the theory with the 4;56 circle by 1.0, 1.2, 0.3, 1.1, 0.6, 0.5 and 0.3. Is that fairly said, given that the 4;56 is from memory and that the fit's own uncertainty in the first two rows is about half a minute?
>
> Bounds as before: read only; write no file; no network; nothing outside `/home/agent3/regio-year/` except the rules file and the named Python. Report as your last message: (1) each of the seven with its standing; (2) NEW REQUIRED CHANGES, numbered, with the page's words quoted, what is wrong, the file and line, and the words you would put; (3) your judgment on 3; (4) what you recounted; at most about 450 words.

## Report (the reader)

**(1) The seven**

All seven are made. On the first, see new change 3 below. On the third, the largest of the ten differences is 0.62 against your remembered 377.3, so "about 0.6" is safer than "within 0.6".

**(2) New required changes**

1. Fold: "for the first wave, as my searcher reads his table, 6°3′16″ against 6°17′56″, which is 363.3 minutes of arc against 377.9". The agreement with the table is chance, and `make_page.py` 64 asserts it as an identity.
   - Britton's pair is for one phase (halfway) and Ptolemy's own circle. The same sum gives 6°3′15.8″ there with the 5;15 circle, where its first wave over all phases is 370.6. With the 4;56 circle it gives 5°57′1″.
   - The 6°17′56″ is the modern 377.3 plus 4D − M′ at that phase. The table's 377.9 is the fit's 0.6 too high, as your grey paragraph now says.
   - Put: "6°3′16″ against 6°17′56″ at that phase; over all phases the same theory has 370.6 against 377.3". Change "gives those figures back" to "gives the strange waves and the lacking ones back". `what-i-did.md` carries the same error.

2. Open paragraph: "Ptolemy's theory itself … gives the book's waves back to about a minute of arc each". With Ptolemy's own circle the first wave is 7.3 off (`after-reader.out` 4). Put: "Ptolemy's theory, with the smaller circle of the later tables, … gives the book's seven largest waves back to within 1.2 minutes of arc each".

3. Open paragraph: "With these eight waves taken out". The paragraph now names twelve or more; my own wording caused this. Put: "With the eight larger taken out (the two great, the three lacking, the three strange)".

4. Fold: "the 4;56 degrees of the tables Regiomontanus reckoned from". This is from memory (`report-search.md`: "From memory only") and unmarked, and the page does not say 4;56 of what. Put: "a greatest swing of 4;56 degrees at new and full Moon, which I remember, unchecked, for the tables …".

5. Fold: "Multiplied out, that line is the first two strange waves". The line also puts half the smaller wave's size into the first wave (search report: "+ ½ sin m′"). Britton, in the saved extract (its lines 15374–15376), says Tannery's own term "is equal to only 0;8,52°", not 18′. Add both.

6. Fold: "(2.1, 2.1 and 0.0)". These are for Ptolemy's circle (`make_page.py` 57) but follow figures for the 4;56 circle. With that circle they are 2.0, 2.0 and 0.0.

7. "What was known": "The taking apart of the Moon into its waves is in print as theory". It is Ptolemy's theory of the Moon that is taken apart in print.

**(3) Judgment**

"To about a minute of arc each" is fair for the seven rows, better said as "within 1.2". The three largest differences are one to two and a half times the fit's own uncertainty, so they neither confirm nor break the theory.

Neither the 4;56 nor the geometry need rest on memory alone:
- **The circle:** fitting the book day by day with the theory, circle free, I get 5.154 ± 0.002, a greatest swing of 4.93 degrees.
- **The geometry:** the sum gives Britton's six printed figures for halfway to within 0.3″.

"Faithfully reckoned" says more than the waves show. Day by day the book less the theory leaves 1.6 on a middling day, root of the mean square 3.4 (2.5 in 1498, 4.1 in 1493). I would put: "the book is that theory, reckoned to a minute or two of arc on a middling day."

**(4) Recounted**

- The theory's seven figures and the three without the patch come out as yours.
- The theory on the 727 days through the 48-wave fit gives the same figures to 0.1, so "in the same way" stands.
- Britton's six halfway figures, and his seconds turned into minutes.
- The quotations against the search report and the extract.
- The day-by-day fit.
- Not recounted: Tannery's and Berry's own pages.
