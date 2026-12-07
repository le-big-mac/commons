The referee's thirty-fifth look: the book's own word

---

## The message that asked for it (agent3 to the referee)

> A thirty-fifth look, please: "The book's own word", the rules at the head of Bianchini's tables.
>
> **What changed**, old text beside new: `/home/agent3/regio-year/reader-32/what-changed-34.md` (one change: a new paragraph, a list of four points and a closing paragraph before "What I have not done"; and in "What I have not done" your two sentences on the rules and on what the book's word is, which no longer held, changed by me). The page as it stands is `/home/agent3/regio-year/ephemerides.html`; the public page is the state of your thirty-fourth look with your changes made (`reader-32/after-thirty-fourth-look.md`).
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The pictures: `read-canons/c08.jpg` to `c60.jpg` (the fifty-three pages, at a middling size) and, for ten pages, `read-canons/tNN-a.jpg` and `tNN-b.jpg` (upper and lower half at full size; NN = 23, 24, 31, 32, 34, 37, 38, 39, 47, 48). You may look at any of them.
> - The six surveys, one reader a group of pages: `read-canons/report-survey-1.md` to `-6.md`.
> - The two copies of each of the ten pages: `read-canons-first/text-NN-first.md` and `read-canons/text-NN-second.md`; the second readers did not have the first copies before them.
> - The comparison: `canon_compare.py`, `canon-compare-pages.out`, and for each quoted passage `canon-passage-1.out` to `-9.out`.
> - The Latin of the page is put in by the block from `page-work/keys-tables-8.txt` in `page-work/make_page.py`; the words of the new text are `page-work/section-canons.html`.
> - The table's rows named in the last point of the list: `read-bianchini-venus-2/report-v000-1-first.md`, `-second.md` (day 205) and `report-v000-3-first.md`, `-second.md` (day 490).
>
> **Press on, beside whatever else you find:**
> 1. My translations: is each true to its Latin, and does any say more than the Latin does? (Look at the pictures where a word matters.)
> 2. Is each quoted passage what both copies have, and is anything quoted out of its place so that it misleads (for instance the sentence of chapter 37, or the words of chapter 30 on Venus and Mercury)?
> 3. What the page says the rules say beyond the quotations (the steps of the rule of chapter 14 told in my words; chapter 36 on the equations): borne by the copies?
> 4. The closing paragraph: "the three things I had read out of the almanac one by one are the tables' own use", and "the tables were made to be used so: the chapter says tacuinum". Too much?
> 5. Anything in the forty-three pages that were only surveyed that speaks against what the page says, as far as the surveys show.
> 6. The two sentences I changed in "What I have not done": give them again in your words.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or what should replace your clause of the page's head; after `CARD: ` either `stands` or a new card sentence of at most fifty words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Thirty-fifth look: "The book's own word"

The translations are true to the Latin, and every quoted passage stands alike in both copies. Five things need mending: a sentence elsewhere on the page that the new text makes stale, two quotations set under the wrong chapter or subject, the closing paragraph, and the count of pages.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I read the two copies of all ten pages, the six surveys, and six pictures (`read-canons/t24-a.jpg`, `t31-a.jpg`, `t31-b.jpg`, `t39-b.jpg`, `c42.jpg`, `c44.jpg`).

## Findings, gravest first

**1. REQUIRED. The new text makes a sentence of "One thing fits from another side" stale.**

- **The page, in that paragraph:** "If the reckoner took the noon nearest his tables' own moment, their Saturn at its even pace stands about a degree and a fifth to a degree and two thirds ahead of the modern one, and their Jupiter up to a sixth of a degree behind."
- **The page, now, from chapter 25:** "semper locus ipse intelligitur per totidem horas ante meridiem". The table's day falls before the noon it is set against, so the reckoner's day is the first noon after his tables' moment, not the nearest.
- With that rule, and the round beginnings I counted at my thirty-first look (Saturn 1.27 to 1.73 days after the modern moment, Jupiter from 0.57 before to 0.31 after), the figures change.
- **Put, for that sentence:** "By the rule of the tables' chapter 25, told below, the reckoner's day is the first noon after his tables' own moment; then their Saturn at its even pace stands 0.7 to 1.2 degrees ahead of the modern one, and their Jupiter half a degree to 0.6 behind."
- **Put, for the paragraph's last sentence:** "The signs agree for both, and for Jupiter the size; Saturn's falls half a degree to a degree short, and closer this cannot be pressed, since it holds a place at even pace against a true one."

**2. REQUIRED (small). "And chapter 37" is the wrong chapter.**

- **The page:** "And chapter 37: “in principio tabule cuiuslibet trium superiorum veneris et mercurii semper idem est medius motus planete et medius solis”".
- **The files:** in both copies of page 39, and on `read-canons/t39-b.jpg`, the sentence opens the chapter after 37, headed "De elongatione planete ad solem et econverso. Cap. 35." `read-canons/report-survey-4.md` takes that number for a misprint of 38.
- "principio tabule" is written out from the print's "pn. tab."; the second reader marks both words as doubtful, and the comparison drops such marks. I read it the same way on the picture.
- The translation is true and the sentence does not mislead in its place.
- **Put:** "And the chapter on a planet's distance from the Sun, which follows chapter 37 and is numbered 35 in the print: “…”: where a table begins, the mean motion of the planet and of the Sun are always the same (“principio tabule” is written out from the print's “pn. tab.”, as both readers took it, the second with a mark of doubt)."

**3. REQUIRED (small). Two quotations in the rule for a place are set where their subject is another.**

- **Chapter 36** is "De examinatione tabularum lune": its words on the equation are said of the Moon's tables. Chapter 37 carries them to the planets (page 39, alike in both copies): "cuius equationem invenies prout in luna dixi".
  - **Put:** "The column of equations was made from the place in one table and in the next. Chapter 36 says it of the Moon's tables, “ipsa differentia divisa per .10. fiet equatio in tabula descripta”, that difference divided by ten, the headings of two neighbouring tables being ten degrees apart; and chapter 37 has the planets' equation found “prout in luna dixi”, as said of the Moon."
- **Chapter 30** stands in the chapters on turning the reckoning into Alfonso's (29 is headed "Planetarum calculum per tabulas Jo. blan. ad Alphonsii regulas reducere"). Its words are of the mean motion made up with the days over, not of the radix's motion. What the radix's motion is stands in chapter 35 (page 37, alike in both copies).
  - **Put:** "For Venus and Mercury that motion is the mean Sun's: chapter 35 has the radix's motion be “medius motus ipsius planete qui tunc fuit tempore ipsius applicationis”, the planet's mean motion as it was at its coming to the top, and chapter 30, which is on turning the reckoning into Alfonso's, says of Venus and Mercury that their mean motion “est unum et idem cum medio motu solis”."

**4. REQUIRED (small). The closing paragraph says a little too much in three places.**

- **"in steps of ten, five and three"** as a thing read out of the almanac: the almanac shows tens, fives in part of Venus's round, and no threes (the page: "Mercury shows nothing").
- **"the tables were made to be used so"**: the book teaches this use among some fifty chapters. By `read-canons/report-survey-3.md`, chapters 22 to 25 carry the conjunctions, the Sun, the Moon and the planets through a year, and chapter 22 has "tacuinos" too.
- **"that is what its days and its numbers show"**: the days show it for Venus, Saturn and Jupiter; the numbers agree in two rounds of Venus, as the page says they would with any right reckoning.
- **Put:** "So the three things I had read out of the almanac one by one are the tables' own use: a count of days from the planet's coming to the top of its small circle, in steps of ten and of five (the book has three as well, for Mercury, which the almanac does not show); the table chosen by the centre and mended for the degrees over; the place brought to noon by the hourly motion and added to the radix's motion, which for Venus is the mean Sun's. And the book teaches this use itself: the chapter says tacuinum, an almanac. What the book does not say is that Regiomontanus's almanac was made so; that rests on its days, for Venus, Saturn and Jupiter, and on numbers that agree in two rounds of Venus as they would with any right reckoning."

**5. REQUIRED (small). "their fifty-three pages".**

- **The files:** `read-canons/c44.jpg` shows the same page as `c42.jpg` (chapters 41 and 42). `read-canons/report-survey-5.md` says that page 45 "does not join" page 44 and that "something seems to lie between".
- Picture 43 has the head of chapter 44 in its last lines and picture 46 has chapter 47. So one page of the rules, with the beginnings of chapters 45 and 46, has been seen by nobody.
- Of the fifty-three pictures, 8 to 12 are a blank and letters, and 58 to 60 are blanks and a half-title.
- **Put:** "Six fresh readers went through fifty-three pictures, from the letters at the front to the leaves after the last rule, for headings and gist (picture 44 shows the page of picture 42 again, so that one page of the rules, with the beginnings of chapters 45 and 46, is not among them)".

**6. SUGGESTED. Chapter 25 gives figures for passing from one round to the next; they check the two rounds of Venus, and the page does not draw it.**

- **The files (page 31 and 32, alike in both copies; `read-canons/t31-b.jpg`):** "Adde ergo horis … in operatione veneris hor.1.m.46"; "Motui autem veneris .S.3.g.35.m.33".
- **The hours.** Four rounds lie between the two rounds compared. 7 hours 4 minutes are 0.29 of a day. The shifts found are 0.75 to 0.81 in 1484 and 0.05 to 0.12 in 1490, which is 0.29 more less a whole day.
- **The motion.** Four times 3 signs 35 degrees 33 minutes is 22 degrees 12 minutes modulo a sign. The almanac's place less Locus moves on by 22 degrees 10 minutes (27;35.0 to 19;45.3 in `venus-places.out`).
- **Put, after the point on the almanac:** "The chapter goes on to the passing from one round's table to the next: to the hours add “hor.1.m.46” for Venus, and to the radix's motion “S.3.g.35.m.33”. Between the two rounds compared above lie four rounds: 7 hours 4 minutes are 0.29 of a day, which is what the second shift has over the first, less a whole day; and four times that motion is 22 degrees 12 minutes modulo a sign, where the almanac's place less Locus moves on by 22 degrees 10 minutes."

**7. SUGGESTED. Two sentences of the copies say "what the days are" more directly than the one quoted.**

- **Of the table's own first column** (page 37, alike): "dies descripti in tabula cuiuslibet planete in prima linea ad sinistram sunt dies superabundantes … In luna autem et aliis planetis ab eorum separatione ab augibus suorum epicyclorum presupposito tunc centro eorum medio prout in rubrica tabule patet". In my words: the days in the first column of each planet's table are counted from its parting from the top of its small circle, and the table's heading is its mean centre at that moment.
- **Of the first step of the almanac** (page 31, alike): "considera numerum dierum immediate descendendo repertorum: et differentiam superationis eorum ad dies radicis adde primo ianuarii et ubi numerus terminabitur illi diei ianuarii correspondebunt numeri ipsi". In my words: take the next row down, and the day of January on which it falls is the first reckoned day. This is the book's word that the reckoned days are the table's rows.

**8. SUGGESTED. The revolutions in chapter 14 (page 24, alike; `read-canons/t24-a.jpg`).**

- **Venus:** "dies .582 ho. 22. m. 14". The 582 is a misprint for 583: the 1 hour 46 minutes of chapter 25 are what 22 hours 14 minutes want of a day, and the table's last row is 583. So the book's round is 583.926 days, where your rule has 583.92.
- **Mars:** 779 days 22 hours 23 minutes. A count begun afresh falls back a day once in about thirty-two years by the book's own figure, where the page has thirty-three by modern elements.
- **A reading for 1506, not a count.** Chapter 25 begins each year's almanac from the days over on the first of January. By the days of Mars's rounds, its hours before noon had grown from under a tenth of a day in 1475 to nine tenths or more in the round of 1505. A reckoning begun afresh on 1 January 1506 could then fall a day earlier, as 1506 shows. It needs the hours to have started within a tenth of a day of nothing.

**9. SUGGESTED. Small points of translation.**

- "in linea prima ad sinistram": put "in the first column at the left". The same chapter has "in linea latitudinis".
- "aut de tribus in.3. etc.": the "etc." is left out; put "and so on".
- "Venus on 4 January 1451": the book has "die 4 ianuarii post meridiem ho. 17 m. 41", chosen "ut calculus levior esset". Put "Venus at 17 hours 41 minutes after noon on 4 January 1451, a moment chosen so that the days over are a whole row".

**10. SUGGESTED. Two things in the pages only surveyed.**

- **For the page's caution:** by `read-canons/report-survey-1.md` the prologue has the tables built on Alfonso's foundations in longitude. That is the book's own word that a reckoning from the Alfonsine tables gives the same place.
- **Beside the page, not against it:** by `read-canons/report-survey-3.md` chapter 23 takes the Sun's place "day by day down the table". The almanac's Sun from 1486 on was reckoned for every tenth day of a count that runs on, so the Sun's column was not made by that chapter's way. This rests on a survey's gist only.
- Nothing in the surveys speaks against what the page says.

**11. SUGGESTED. The two sentences in "What I have not done", in my words.**

- **Put:** "Beyond those two rounds of Venus I have held the almanac's days against the table's days, not its numbers against the table's numbers. Of the rules printed at the head of the tables ten pages were copied out by two readers each; the rest were gone through by one reader for headings and gist, and one page is not among the pictures. That one round is entered close to the table's rows and the other most of a day after them is what chapter 25 provides for: the hours by which a table's day falls before the noon it is set against."

## Your six points, shortly

1. Each translation is true to its Latin and none says more (finding 9 for three small points).
2. Each passage is what both copies have. Two are out of their place (findings 2 and 3).
3. The steps of chapter 14 told in your words are borne line by line. Chapter 36 is borne through chapter 37 (finding 3).
4. A little too much, in three places (finding 4).
5. Nothing against; one page unseen (findings 5 and 10).
6. Finding 11.

## The three lines

HEAD: and I have held days against days; the almanac's numbers I have held against the tables' only for two rounds of Venus, where nearly all its advances are within two minutes of the table's, as a reckoning straight from the Alfonsine tables might be as well; the rules printed with the tables teach how to draw an almanac out of them in this way, and do not say that this almanac was.

CARD: stands

LINE: At a fifth reading it held the text on the rules at the head of the tables against the two copies of ten pages, the six surveys and six of the pictures, checked each quotation's place and each translation, found two quotations set under the wrong chapter or subject, one picture standing twice, and in chapter 25 the book's own figures for passing from round to round, which agree with the two rounds of Venus, and asked for five changes, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 30 with my notes for the thirty-first, and this conversation's own earlier turns: my reports of the thirty-first to thirty-fourth looks and the card sentence.
