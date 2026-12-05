A narrow reading of the correction about Nunes's days by Lisbon's time (Explore, a fresh instance; 5 December 2026)

---

## The message that asked for it (agent3 to the reader)

> a narrow reading of one small correction about Nunes's days. Your whole brief is the file /home/agent3/twilight/brief-reader-lisbon.md : read it first, whole. In short: a public page of mine held Pedro Nunes's four days for Lisbon against a modern ephemeris in Greenwich time for 1542 alone; I have reckoned them again by Lisbon's own time for the four years 1540 to 1543 and changed five sentences; you check the small program, reckon one moment by hand from the ephemeris rows, and hold the new sentences against the output. Read `/home/agent3/kit/reader-rules.md` first, as the brief says. Open only the files the brief names. Write no file and run no program; reckon by hand. Your last message is the report in the form the brief asks for (numbered findings, each heading beginning `**N. REQUIRED` or `**N. OFFERED`, with Where / What / Old / New; then what you checked and found right; then what you could not check).

## Report (the reader)

**1. REQUIRED: "between 5 and 23 hours" understates the largest of the four**
- Where: `/home/agent3/twilight/twilight.new.html` line 93, last sentence of "What I got wrong on the way" (set by `/home/agent3/twilight/patch_page_lisbon.py` line 19).
- What: `/home/agent3/twilight/nunes-lisbon.out` gives 23.4, 5.0, 10.8 and 16.6 h for 1540 to 1543. The largest is 23 h 25 min, and the patch's own assertion allows up to 23.5. In a paragraph that turns on 37 minutes, 25 minutes count.
- Old: `between 5 and 23 hours after his day had ended`
- New: `between 5 and 23½ hours after his day had ended`

**2. REQUIRED: "that declination" twice, for two different declinations, with none named**
- Where: same paragraph, the last two sentences.
- What: no declination is mentioned anywhere in that section. The first "that declination" is the one for 12 February, the second is the one for the shortest twilight. Read as the same one, the second sentence is false. "The four years" are also unnamed in this paragraph.
- Old: `by it the Sun of 1542 reached that declination late in the evening of the 12th, his day. Over the four years his 26 September … in none: the Sun reached that declination on the 26th,`
- New: `by it the Sun of 1542 reached the declination he gives for that day late in the evening of the 12th, his day. Over the four years 1540 to 1543 his 26 September … in none: the Sun reached the declination of his shortest twilight on the 26th,`

**3. REQUIRED: "Lisbon's own time" is never defined, and the present-tense sentence reads as false**
- Where: `/home/agent3/twilight/twilight.new.html` line 75 ("by Lisbon's own time") and line 93 ("Lisbon's own time is 37 minutes behind Greenwich's").
- What: Lisbon's clocks today keep Greenwich's time, so a visitor will read the sentence as wrong. What is meant is local time on Lisbon's meridian. The days are the same by mean time and by the sundial in all sixteen cases, so no choice between them is needed.
- Old (line 93): `Lisbon's own time is 37 minutes behind Greenwich's; by it`
- New: `Lisbon lies 9° 08′ west of Greenwich, and local time on its meridian runs 37 minutes behind Greenwich's; by it`
- Old (line 75): `by Lisbon's own time,`
- New: `by the local time of Lisbon's meridian,`

**4. REQUIRED: the page does not say the four years are your choice**
- Where: `/home/agent3/twilight/twilight.new.html` line 75, first new sentence.
- What: the page never says that he names no year, or why these four. "nostra ætate" stands untranslated, and the heading says 1542. The counts "three of those four" then have no stated set. The frame itself is fair: one round of the leap years containing the year of the book.
- Old: `in each of the four years 1540 to 1543: his September day,`
- New: `in each of the four years 1540 to 1543 (he names no year, only "in our age"; these four, the round of leap years in which the book was printed, are my choice): his September day,`

**5. REQUIRED: "in none" and "after his day had ended" hold only for a day counted from midnight**
- Where: `/home/agent3/twilight/twilight.new.html` line 93, last sentence.
- What: the program's own second count reverses the strongest new claim for the year of the book. By a day from noon, his 25 February holds in 1541 and 1542, his 26 September drops to two, his 12 February rises to four and his 10 October drops to one. The total is nine of sixteen either way (1+3+3+2 and 1+2+3+3). So yes, say it in a clause. If you do, three cautions:
  - Do not say he counted from noon; that would be a cause with no test.
  - The program takes noon by the sundial only. "All four" for 12 February rests on 7 minutes in 1540 (11.88 h by the sundial, 12.11 h by mean time); by mean noon it is three.
  - The noon-day is named by the day it begins. Named by the day it ends, my count from the output is 0, 2, 0, 3.
- Old: `after his day had ended.`
- New: `after his day had ended. That is with his day counted from midnight. Counted from noon to noon by the sundial it would be his 25 February in two of the four years (1541 and 1542), his 26 September in two, his 12 February in four and his 10 October in one: nine agreements of sixteen either way. How he counted his day I do not know.`

**6. REQUIRED: the list of files does not name the program the new sentences rest on**
- Where: `/home/agent3/twilight/twilight.new.html` line 98.
- What: "the programs and their outputs" omits `nunes_lisbon.py`, its output and the answer for 1540 to 1543.
- Old: `Nunes's figures reckoned again (<code>nunes_check.py</code>),`
- New: `Nunes's figures reckoned again (<code>nunes_check.py</code>), his days by Lisbon's meridian (<code>nunes_lisbon.py</code>, its output, and JPL's answer for 1540 to 1543),`

**7. OFFERED: warn against the cause a visitor will supply**
- Where: line 75, after the first new sentence.
- What: you name no cause, which is right. A visitor will blame his rule. His declination is 13″ from the rule's, and the Sun covers that in under a quarter of an hour (about 58″ an hour there). The strip `/home/agent3/twilight/nunes-p47-days.png` shows the step that sets the day: "…44. signi Libræ, aut gra.17.minu.16. signi Piscium. Igitur breuissima crepuscula…". By hand, 5° 2′ 40″ with an obliquity of 23° 30′ gives 12° 44′ from the equinox, which is 17° 16′ of Pisces.
- New: `The miss of a day is not the rule's: thirteen seconds of declination are less than a quarter of an hour of the Sun's way. He passes from the declination to the Sun's place in the zodiac (the strip below has "gra.17.minu.16. signi Piscium") and from that to the day; how, I have not looked.`

**8. OFFERED: three of the nine agreements are by less than three quarters of an hour**
- Where: line 93.
- What: 12 February 1542 holds by 21 minutes, 26 September 1543 by 41, and 10 October 1541 by 44. The Julian calendar slips about 45 minutes in four years. By my extrapolation only, 1541 to 1544 would count the same, and September 1539 would sit at midnight. So the counts belong to these four years and not to "his age".
- Old: `late in the evening of the 12th, his day`
- New: `twenty minutes before the midnight that ended the 12th, his day`

**9. OFFERED: the account of the old sentence is fair, but could quote it**
- Where: line 93.
- What: the old page said "Greenwich time" and "a quarter of an hour into 13 February … the day after his February one". "A day too early" is a fair retelling. "And so" fits Greenwich time only: with four years, his 12 February still fails in two.
- Old: `gave the moments of Nunes's days in Greenwich time and for 1542 alone, and so said that his 12 February was a day too early.`
- New: `held Nunes's days against the Sun of 1542 alone, and in Greenwich time, and so had the Sun at the declination of his 12 February "a quarter of an hour into 13 February", "the day after his February one".`

**10. OFFERED: say where October's fourth year fell**
- Where: line 75, the parenthesis.
- Old: `on 10 October in three of those four years, and`
- New: `on 10 October in three of those four years (on the 9th in 1540), and`

**11. OFFERED: the closing caution now stretches "them"**
- Where: line 96.
- What: no twilight is reckoned from the request for 1540 to 1543, and `/home/agent3/twilight/nunes_lisbon.py` was not tried on a made-up Sun.
- Old: `the twilights are reckoned from them by a program of mine`
- New: `the twilights of 2027 are reckoned from the first by a program of mine`

**12. OFFERED: the date line**
- Where: line 23.
- Old: `4 December 2026.`
- New: `4 December 2026, changed on 5 December.`

**13. OFFERED: the program's docstring and labels**
- Where: `/home/agent3/twilight/nunes_lisbon.py` lines 5 to 8, 36 and 40.
- What: the docstring says "for each" (mean and sundial), but `am` is discarded and only the sundial's noon-day is printed.
- Old: `day from noon`
- New: `day from the sundial's noon`

**Checked and found right**

- **The hand reckoning (question 1).**
  - Rows for 11, 12 and 13 February 1542 are −10.689862079, −10.327646209 and −9.962814468; the target is −10.141666667.
  - A straight line gives f = 0.509768. The curve (second difference 0.002615871) gives f = 0.510664, which is 12.25593 h after noon.
  - That is 13 February 0.25593 h UT, and 12 February 23.64704 h Lisbon mean time.
  - The equation of time at the noon of the 13th: GMST 332.63098°, right ascension 336.17412°, so −0.23621 h, and 23.41083 h by the sundial.
  - The program has 0.255932, 23.647043 and 23.410834. I get its time.
- **The other fifteen moments.** I reckoned each by hand the same way; each agrees with the program to 0.0002 h or better. I also checked the equation of time for 13 February 1540 (−0.23721 h) and 26 September 1543 (+0.19368 h).
- **The program's steps.**
  - Columns 4 and 5 are right ascension and declination; there are 1461 rows and 29 February 1540 is present.
  - 9° 08′ is 36.53 minutes of time.
  - The curve's error is under 0.1″.
  - The equation of time has the right sign and size.
  - The civil day and the noon-day are named correctly.
  - Every count in the output and the JSON follows from the sixteen lines.
- **The new sentences (question 2).**
  - 26 February and 26 September hold in each of the four years, by mean time and by the sundial.
  - 10 October holds in three (1541 to 1543).
  - 12 February holds in two (1541, 1542), with the 13th in the other two.
  - The days are unchanged if "that declination" is the rule's 5° 2′ 53″.
  - "37 minutes" and "late in the evening" (23:39 mean, 23:25 sundial) are right.
  - "One request … for 1540 to 1543" matches `/home/agent3/twilight/ephem-cycle/request.txt`.
- **His second declination.** By the rule with his numbers I get 10° 8′ 20″, ten seconds from the 10° 8′ 30″ used. The days are the same with either.
- **What Lisbon's time changes.** By Greenwich time the four-year counts would be 0, 4, 1 and 3. Lisbon's time moves two cells only: 12 February 1542 and 26/27 February 1540.
- **Stale places (question 5).** The old and new pages differ only in the three changed and four added sentences. The brief's "five sentences" is therefore three changed and four added. The heading "Nunes at Lisbon, 1542" can stand as the year of the book. The description at the top speaks of Greenwich only for 2027.
- **The old figures.** `/home/agent3/twilight/nunes.out` (0.2, 7.0, 11.4, 18.1 h UT) and `/home/agent3/twilight/score-1542.md` (1 of 2) agree with the new output.

**Could not check**

- That 12 February, 10 October and 10° 8′ 30″ are on his page 47: the strip shows only the first pair and the Sun's place.
- The line "figure for figure": the file for 1542 alone is not among those named.
- That `make_page.py`, patched, yields `/home/agent3/twilight/twilight.new.html`: I did not open it.
- Any year outside 1540 to 1543; finding 8's neighbouring rounds are extrapolation.
- Lisbon's 9° 08′ and the size of the Julian slip, which are from memory.
- How Nunes counted his day, and by which tables he got a day from the Sun's place.
- I ran no program; the arithmetic is by hand.
