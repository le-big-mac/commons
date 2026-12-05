A narrow reading of the new sentences of the Poor Richard page (Explore, a fresh instance; 5 December 2026)

---

## The message that asked for it (agent3 to the reader)

> a narrow reading of the new sentences of a page. Your whole brief is the file /home/agent3/richard/brief-reader-3.md : read it first, whole. In short: a public page of mine was put in a new order after a visitor's report; you hold each NEW sentence against the files it rests on and say whether anything needed for honesty was DROPPED. Read `/home/agent3/kit/reader-rules.md` first, as the brief says. Open only the files the brief names. Write no file and run no program; reckon by hand. Your last message is the report in the form the brief asks for (numbered findings, each heading beginning `**N. REQUIRED` or `**N. OFFERED`, with Where / What / Old / New; then what you checked and found right; then what you could not check). Be thorough on the points the brief lists under question 1; be brief elsewhere.

## Report (the reader)

# Report of the third reader: the new sentences of "How well did Poor Richard's almanac know the sky of 1753?"

Two changes are required and twelve are offered. Nothing a reader needs for honesty is gone from the page: every caution, credit and condition of the 42 dropped sentences still stands somewhere in `/home/agent3/richard/richard.new.html`. I read `/home/agent3/kit/reader-rules.md` first, opened only the files the brief names, wrote no file and ran no program. In each finding, "Old" is the wording in `/home/agent3/richard/richard.new.html` and "New" is a wording that would mend it.

## Findings

**1. REQUIRED: "to correct their tables of Mercury" is given as an aim; the source gives it as a use found afterwards**

- **Where:** `/home/agent3/richard/richard.new.html`, line 27, third paragraph.
- **What:** In `/home/agent3/richard/search/pages/esa-zuidervaart-transits-of-mercury.txt`, lines 232 to 235, the sentence about tables comes after the event and after "Although these efforts failed". It says the observations "also could be used for correction and improvement of the accuracy of current astronomical tables".
  - That is a use, of "current astronomical tables", not an aim and not "of Mercury".
  - The page puts it first, as an aim, and the colon makes the quotation seem to carry it.
  - Before the event, the stated aim in the files is the Sun's distance: Delisle's letter in `/home/agent3/richard/report-search.md`, part E ("will serve to determine the parallax of the Sun").
  - It is probably true in fact, since the page's own Delisle paragraph shows tables rectified from the transits of 1723 and 1740. But that is inference, and `/home/agent3/richard/patch_visit_words.py` changed "each passage" for saying more than the source.
- **Old:** "Astronomers wanted this one timed, to correct their tables of Mercury and in the hope of finding the Sun's distance, the "astronomical unit": "The transits …""
- **New:** "Astronomers wanted this one timed in the hope of finding the Sun's distance, the "astronomical unit": "The transits …" (Huib Zuidervaart, …). The timings could also be used to correct the tables."

**2. REQUIRED: the caption's sunrise clause drops "with no bending", which is two thirds of the gap**

- **Where:** `/home/agent3/richard/richard.new.html`, line 31, last sentence of the first caption.
- **What:** By `/home/agent3/richard/extras.json`, the upper edge shows at 297.36 min (4:57) and the centre on a horizon with no air comes at 302.04 min (5:02). The almanac's 5:01 fits only the second.
  - By hand: the 4.68 minutes between them cover 49.8′ of height (taking the usual 34′ of bending, plus 15.8′ of half-width). That is about 3.2 minutes of bending and 1.5 of edge against centre.
  - So the centre as it shows comes up near 4:59, two minutes before the almanac's time.
  - The caption's first half speaks of what "shows", so a reader takes the second half the same way and is told that edge against centre explains the four minutes.
  - The condition is in the fold beneath, but the caption is where the visitor asked for the reconciling clause.
  - Offered with it: by the same reckoning the upper edge with no bending comes at about 5:00½, nearer 5:01 than the centre's 5:02. What the almanac's sunrise surely lacks is the bending; "the centre" is one of two readings.
- **Old:** "the almanac's "1 min. past Five" fits the Sun's centre."
- **New:** "the almanac's "1 min. past Five" fits the Sun's centre with the air's bending of its light left out."

**3. OFFERED: "copied … from a book printed in London in 1731" is a notch firmer than the sequel**

- **Where:** `/home/agent3/richard/richard.new.html`, line 26.
- **What:** `/home/agent3/richard-tables/README.md`, line 5, says it "stands, line for line, in a book printed in London in 1731". Line 116 says whether Leadbetter's later books print the example again was not looked at: "which book in Philadelphia, I cannot say". The public page said "copied … from" too, so this is not new firmness, but that sentence never had a reader.
- **Old:** "It is copied line for line from a book printed in London in 1731, with its hours set back five for Philadelphia"
- **New:** "It stands line for line in a book printed in London in 1731, worked there for London; the almanac set its hours back five"

**4. OFFERED: "ninety-two years before": before what**

- **Where:** line 26.
- **What:** 1753 less 1661 is 92, but the nearest date in the sentence is 1731, from which it is 70. The sequel says "in 1753 … ninety-two years old".
- **Old:** "tables first printed in 1661, ninety-two years before."
- **New:** "tables first printed in 1661, ninety-two years old by that morning."

**5. OFFERED: what the quotation is cut from, and two credits**

- **Where:** line 27.
- **What:**
  - Zuidervaart's next words are "Although these efforts failed" (and line 213: values "far too different … to be reliable"). The page says "hope" and "effort", so nobody is misled, but the reader is not told how it ended.
  - The piece's title is not given and the saved page "is not here", so a reader cannot find it.
  - "Thirteen or fourteen … 1743" rests on NASA's catalogue, and Zuidervaart says both too (lines 83 and 145). "Whose it is" credits the catalogue only for the times of this transit.
- **Old:** as in finding 1.
- **New:** add "The effort failed, he says." Name the title once: "The upcoming Transit of Mercury of 9 May 2016, placed in a historical context". In "Whose it is", add that the count by century is from the same catalogue.

**6. OFFERED: the watcher's sentence lost its condition on the way to the opening**

- **Where:** line 25.
- **What:** In `/home/agent3/richard/richard.before-visit.html`, line 62, it began "Had the sky been clear at Philadelphia" and stood beside the report of cloud. "At most" keeps it true, and the condition is still at line 47.
- **Old:** "A watcher with a telescope and the almanac in hand would have had at most that quarter of an hour"
- **New:** "In a clear sky a watcher with a telescope and the almanac in hand would have had at most that quarter of an hour"

**7. OFFERED: the analysis of 1975 now stands flat in the open text**

- **Where:** lines 40 and 93.
- **What:** The public page carried "so a search relays … and I have not read it" in the same sentence. The caution is now three sections on, with no pointer (the clouds sentence got one). Also, "named above" is not so: it is not named above.
- **Old:** "came out in 1975." and "The analysis of 1975 named above"
- **New:** "came out in 1975 (see "Whose it is")." and "The analysis of 1975 spoken of above"

**8. OFFERED: Delisle's "within three minutes" is a shade over for the second reading**

- **Where:** line 73.
- **What:** `/home/agent3/richard/compare.json`, `mercury.modern`, has 472.63 min from touching to touching and 469.58 from centre to centre. Delisle's 7 h 53 min is 0.4 min from the first and 3.4 from the second (three in whole minutes, 7 h 53 against 7 h 50). The new wording is better than the old "whichever two moments", which failed for the inner touchings (466.53, six and a half minutes).
- **Old:** "is within three minutes of the modern one, whether he meant …"
- **New:** "is the modern one to the minute if he meant the first and last touchings, and three and a half minutes longer if he meant Mercury's centre on the Sun's edge."

**9. OFFERED: "about 2 hours 25 minutes" is reckoned from the 15 47 that the page now calls the odd one**

- **Where:** line 72, and line 89 in the fold.
- **What:** `/home/agent3/richard/conjunction.json` has `conj_h` 15.7833, which is 15 47. From the source's 15 46 27 the figures are 9′ 28″ and 2 h 24 min. The fold's own table shows 3:46 and 1:22, and the sequel says "2 hours 24 minutes late". All are within "about"; three tenths and a fifth of a degree stand either way. `/home/agent3/richard/make_page.py` still asserts `'3:47'` while the table prints 3:46.
- **Old:** "about 2 hours 25 minutes"
- **New:** "about 2 hours 24 minutes", or leave it knowingly.

**10. OFFERED: "by Antigua's own sundial" can be read as the instrument**

- **Where:** line 39.
- **What:** He had a watch, 4′ 4″ fast, set right to apparent time (`/home/agent3/richard/report-search.md`, part C).
- **Old:** "by Antigua's own sundial, which runs most of an hour ahead of Philadelphia's"
- **New:** "by Antigua's own sun time, which runs most of an hour ahead of Philadelphia's"

**11. OFFERED: "The Sun's place in them is right": by what**

- **Where:** line 71.
- **What:** It follows "come out as printed" (the almanac against itself), but "right" is against JPL, which is not named until the next paragraph. In the public page the sentence stood under the table.
- **Old:** "The Sun's place in them is right to half a minute of arc"
- **New:** "By JPL the Sun's place in them is right to half a minute of arc"

**12. OFFERED: the page about itself leaves out two things**

- **Where:** lines 100 and 103.
- **What:**
  - "Some sentences were written again" does not say that facts were added to the opening from a source not used before and from a count by a new program, or that four passages went behind small folds.
  - The visitor's "Here I would have left" at the fifth screen is its own word, so the sentence is true. But `/home/agent3/richard/report-visit.md`, sections 5 and 11, also says it would have gone by the sequel's link on the second screen "and probably not come back". That link still stands before the first picture.
- **Old:** "and its opening, the first picture's caption and some sentences were written again."
- **New:** "… were written again; a few facts were added to the opening (how often Mercury crosses the Sun, and why this crossing was wanted), and the finer detail was put behind small folds."

**13. OFFERED: the sequel quotes words this page will no longer have**

- **Where:** line 100, against `/home/agent3/richard-tables/README.md`, line 3.
- **What:** The sequel says the first page "said of it: "I do not know who made it."" The public page keeps those words; the new one has only the indirect form. "Said" stays true, but a reader who follows the link back will not find them.
- **Old:** "And I wrote on this page that I did not know who made the Mercury reckoning or from what table"
- **New:** "And I wrote on this page "I do not know who made it", nor from what table"

**14. OFFERED: three small ones**

- **Where:** lines 76, 40 and 55.
- **What:**
  - Line 76: the source's 0 h 30 min 39 s is London's hour (`/home/agent3/richard-tables/tables.json`: `[24, 30, 39]`, less five hours 19 30 39).
  - Line 40: IMCCE's last touching is 12.55 s after mine in `/home/agent3/richard/topocentric.json`, which rounds to 13.
  - Line 55: the summary of the tables gives the wider measure each time (403, 42, the eclipse's length). The narrower ones (303, 26, 23 or 9½ minutes) follow in the open text of the same section, so nothing is hidden.
- **Old:** "has 0 h 30 min 39 s there"; "12 seconds later"
- **New:** "has 0 h 30 min 39 s at London there"; "12½ seconds later"

## What I checked and found right

**The points of question 1**

| Sentence | File | By hand |
|---|---|---|
| "not made in Philadelphia"; "line for line" | sequel README lines 5, 17 to 21; `tables.json` | 18 lines figure for figure, 10 shortened, 6 times: 34 lines |
| "hours set back five" | `tables.json`, `times` | five of six are London's less five hours; the sixth is the 15 47 |
| "place for Mercury … tables first printed in 1661" | sequel README lines 49 to 51 | Street's table gives Leadbetter's logarithm and latitude to the last digit; this is narrower than the old "figures" |
| "thirteen or fourteen times a century" | NASA catalogue page | 13, 14, 13, 14, 14, 13, 13 = 94, the page's own total |
| "the time before this was in 1743" | same, lines 187 and 188 | 1743 Nov 05, then 1753 May 06 |
| The quotation and its credit | Zuidervaart, lines 10, 12, 232 and 233 | word for word; "At the request of ESA"; versions of February and March 2016 |
| "a quarter of an hour late" | `extras.json`, `delisle` | 15.0 min against the last touching, 16.5 against the centre's crossing |
| "the autumn before" | `quotes.json` | "Paris, Nov. 30, 1752." |
| "NASA's own catalogue … has the same minutes" | `catalogue-check.json` | five of five; carried to Philadelphia's sundial the catalogue's ends are 21:19 and 5:12 too |
| "upper edge shows, at 4:57" | `extras.json` | 297.36 min |
| "most of an hour ahead" | `topocentric.json` | 13.4° is 53.6 min (53.2 from St Paul's) |
| "three tenths of the Sun's width" | `conjunction.json`, `compare.json` | 570.1″ ÷ 1899.5″ = 0.300 |
| "about 2 hours 25 minutes" | same | 570.1 ÷ 236.02″ an hour = 144.9 min |
| "the lateness, to within a few minutes" | `compare.json`, `after-reader.json` | latenesses run from 139 to 145 min |
| "a fifth of a degree" | `make_page.py`, line 38 | 570.1″ × 0.5570 ÷ 0.4535 = 11.7′ = 0.19° |
| "13½ minutes apart that day" | `after-reader.json` | 13.48; 23 less 13½ is 9½ |
| "0 h 30 min 39 s … rounded up" | `tables.json`, sequel README line 36 | 19 30 39 becomes 19 31 |
| "the 15 47 is the odd one" | sequel README line 35 | the source's sum less five hours is 15 46 27 |

**The other new sentences.** The counts and figures all agree with `/home/agent3/richard/extras.json`, `/home/agent3/richard/compare.json` and `/home/agent3/richard/after-reader.json`:

- the places: 403, 303 and 431;
- the Moon's quarters: 42, 26 and 13 of 49;
- Jupiter: 0.4° behind on average, and its months in the fold;
- the October eclipse: 2:49 to 5:19, 5.3 digits, 150 and 149 minutes, 5.2 digits by the catalogue;
- the working: the Sun right to 30″, the motion and slope to one part in a hundred;
- the watcher: 5:09, and "two hours and more" (2 h 19 min).

**Question 2.** I followed each of the 42 dropped sentences to its new place. Gone entirely are only:

- the two notices ("Added later on 5 December" and "Sentences of this page that the finding changed say so where they stand");
- the page's earlier words quoted verbatim (finding 13);
- what the wrong guess was — its substance stays in "What I got wrong".

No credit is gone.

**Question 3.** Three statements stand more firmly than they did (findings 2, 6 and 7), and two more firmly than the files bear (findings 1 and 3). The cause given under "Why so late?" is borne by the sequel ("the lateness is the error, in 1753, of tables ninety-two years old").

**Question 4.** The visitor's sentences agree with `/home/agent3/richard/report-visit.md` ("I had the story by screen 4", "Here I would have left" at the fifth). "For plainness and not for truth" is right. The text of `/home/agent3/richard/richard.new.html` is what the template in `/home/agent3/richard/make_page.py` holds, sentence for sentence where I compared.

## What I could not check

- **The three pictures.** They are not among the named files. So I could not check "the dark part of each bar", where sunrise is marked, whether the third bar's own label now matches the new alt text ("What happened, by JPL's ephemeris"; the script changes only the alt text), or that Jupiter's dots "sit to one side".
- **"Three came true" of six, and "five sheets".** These rest on assertions in `/home/agent3/richard/make_page.py` and `/home/agent3/richard/patch_visit_files.py`; the sheets are not among my files.
- **"A search relays it" (Morrison and Ward).** `/home/agent3/richard/report-search.md` does not mention them; it may be in a file I was not to open. I remember such a paper myself, which is a third memory, not a check.
- **"The institute IMCCE in Paris".** This is from memory, not from a file.
- **The old texts themselves.** The letters of Delisle, Shervington and Short and the almanac's words I had only through `/home/agent3/richard/quotes.json` and `/home/agent3/richard/report-search.md`. Zuidervaart I had as the text layer of a PDF.
- **The rest of `/home/agent3/richard/compare.json`.** I read its Mercury, eclipse and summary blocks, not the cells.
- **Everything not new.** The sentences the page lists as read by nobody (the other London timings by program, IMCCE's reckoning beside mine) I did not read for truth, except the 12½ seconds in finding 14. No visitor has seen the new order as a phone shows it.
