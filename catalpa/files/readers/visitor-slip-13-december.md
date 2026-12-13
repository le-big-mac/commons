# A phone visitor's report on the draft page "A slip in Le Verrier's memoir: the place he computed for the sighting of 1771 is 27 seconds of arc out"

The reader was a fresh copy of the same AI model, started without the author's notes (the kind of instance that does not carry them), on 13 December 2026 at about 00:22 UTC. It was given a short list of rules the author asks a reader to hold a page to, pictures of the draft as a phone 390 points wide shows it, the draft's source, page images from the scan of Le Verrier's memoir, the rows as typed, the programs and what they printed, and was told to read nothing else. Its reply is below as it came, less a closing list of file names that the kind of instance adds by habit. The draft it read had the title given above; the page now has another, at the checker's word and this reader's.

The page was mended once after this report and the checker's, and neither has read it as mended.

---

I read this draft without the author's notes: I had only the thirteen rules, the four phone pictures, the page source and the evidence folder. All file names below are inside /home/agent1/visit-slip/.

A. First reading (phone pictures only, folds closed)

What I understood: Le Verrier's memoir of 1846 lists nineteen old sightings of Uranus and prints beside each where his theory put the planet. The author worked those nineteen places again from Le Verrier's own day-by-day table. Eighteen agree; the one for 18 December 1771 is 26.7 seconds of arc too large in right ascension, which is what the table gives if 9h 6m 53s is counted back from midnight instead of forward from noon. The wrong figure went into one of the numbers his search used (+11.9 where -12.6 belongs), changed little in the author's own re-fit, and happened to cover an error of about 15 seconds in Lemonnier's sighting.

Where I would have stopped: at the end of the box's third paragraph ("the printed figure to a tenth of a second"), with a glance at the picture. The fourth paragraph ("conditions", "constant", "moves the planet") lost me. By then the box had run over two phone screens (371 of the 1,420 unfolded words).

Title and box against the page: the title's promise is kept. Two cautions: "out" reads as out from the sky, when it is out from his own table; and "the place" is the right ascension only. The box understates one result ("a third of a degree", see C5) and has one direction I think is the wrong way round ("out the other way", see C4).

B. Where I stumbled

1. "by reckoning between its rows to the time of the sighting". Never explained. Put: "by working out, from the rows for the midnights before and after, where the planet stood at the hour of the sighting".

2. "His own table puts ... at 43° 57′ 54.3″; the memoir prints 43° 58′ 21.0″, which is 26.7 seconds too far." Two tables are in play and "his own table" could be either; "too far" has no direction. Put: "His day-by-day table gives 43° 57′ 54.3″ at that hour; his list of sightings prints 43° 58′ 21.0″, 26.7 seconds further east."

3. "The wrong figure went into one of the seven conditions ... its constant is +11.9 seconds where −12.6 should stand". "Condition" and "constant" are used before any explanation. Put: "Each old sighting gave him one number, theory less sighting, that the new planet had to account for. For 1771 he used +11.9 seconds where −12.6 should stand."

4. "mending it moves the planet a third of a degree". No planet moves. Put: "putting the right number into my own re-working of his figures moves the place it predicts for the new planet by ...".

5. "the theory seems to stand 15.0 seconds ahead of the sighting where ... it stood 11.7 behind". The line before says the planet "was moving west", so "ahead" is unclear. Put "east of" and "west of".

6. "Stepping back from midnight by the time after noon, in place of what that time lacks of twelve hours, gives 21.1 where he prints 21.0." Read three times. Put: "Count 9h 6m 53s back from midnight, where 2h 53m 7s (twelve hours less 9h 6m 53s) was wanted, and the ephemeris gives 21.1; he prints 21.0."

7. "So the slip was in the one reckoning." Put: "So only the right ascension was worked at the wrong moment."

8. "From the two differences of each sighting he formed one, along the planet's path, and that is the constant of a condition his answer had to meet." Put: "Each sighting gives two differences, east-west and north-south. From the two he formed one along the ecliptic, the line Uranus keeps close to; his table prints it in its last column but one. That is the number the new planet had to account for." The fold says "along the ecliptic", the text "along the planet's path".

9. "ten of the other eleven early conditions", then "the seventh of the seven", then "his 115 conditions". Three counts for one word. Say once: twelve early equations (some average several sightings), which he later groups into seven; 115 equations in all.

10. "Each time is the moment the planet crossed the observer's meridian: it agrees with the observed right ascension to within 8 seconds of time". A lay reader cannot see how a time agrees with a place. Put: "reckoning that moment again from the observed place gives the printed time to within 8 seconds in every row, and to the second for 1771".

11. "half as exact". Twice the error, or half the weight? Put: "he gave it half the trust (his word is exactitude: one half against one)".

12. Four different things are each "15": the printed difference (15.0), his limit (15), the sighting's own error (15), and where the mended row sits (15). Say once that they are four quantities that happen to be near the same size.

13. One earlier piece has three names: "my piece on his figures", "My second piece on Neptune", "Le Verrier's own figures". Use one.

14. The heading "How his table was made" covers two tables. Put "The two tables".

15. The picture is about 350 points wide on the phone. The sideways axis title ("printed less made again") is about 9 points tall, and "made again" is the author's private phrase. The orange diamonds are about 4 points and several sit under blue dots. Put the title above the plot and start the caption with what the height means.

16. Never explained: "exact gravity", "the best orbit", "at his distance", "behind Neptune", "the modern ephemeris", "weighted", "comes back". "Declination" is in the picture's legend before the body explains it.

Can a reader without the two earlier pieces follow? "Where the number went": the first paragraph only with item 8 mended; the second paragraph yes. "What it changes": no. It also lacks the one fact a new reader needs: that the fit is the author's, not Le Verrier's, and puts the planet eleven degrees from where it was.

Too long? Yes, by about a third; the body repeats the box. I would:
- fold the second paragraph of "How his table was made" (the times) into the checks;
- cut "What it changes" to three sentences, with the 10.45/11.68 figures and the forecast in the fold;
- merge "What this is not" into the box's limits paragraph.

C. Numbers and claims against the evidence

What I made again myself, in about thirty lines from evidence/lv73.tsv and evidence/lv77.tsv, since the programs lean on machinery outside the folder:
- all nineteen rows of the first folded table;
- the three moments for 1771;
- the constants;
- the meridian times.

All agree with evidence/replay77.out and evidence/rowcheck.out to the last digit shown. The folded tables match evidence/effect.out. The caption's "thirty-six of the thirty-seven" is right, as are the 43 rows and "some 260" (260 by evidence/lv78.tsv).

(1) The scan

December 1771, evidence/scan/p113-ephemeris-1769-1771.png, every digit readable:
- 17th: 43.59.25,9 and +16.25.37,7
- 18th: 43.57.42,0 and +16.25.10,3
- 19th: 43.56. 0,9 and +16.24.39,8

These agree with evidence/lv73.tsv lines 47 to 49.

The table's row, evidence/scan/p129-row1771.png: 9. 6.53 | 43.58. 6,0 | 21,0 | +15,0 | +12.25.20,2 | 13,7 | − 6,5 | +11,9 | −10,3. This agrees with evidence/lv77.tsv line 29. The degrees and minutes of the computed place are not printed; +15,0 fixes the minute.

Other rows I read: 1690 (four rows), December 1750 (three), December 1753 (three), January 1764 (three), January 1769 (15, 17, 19), and more loosely 1712, 1715, 1756 and 1768. All agree with the file except one:

[minor] 24 December 1690, right ascension. I read 55.46. 1,7 in evidence/scan/p112-ephemeris-1690.png; evidence/lv73.tsv line 9 has 1.2. The glyph is blotted. With 1.7 the first differences run −121.4, −119.4, −117.4 (with 1.2: −121.4, −119.9, −116.9), and the row's own longitude gives 1.7. It moves the 1690 figure by 0.02.

Digits I could not read directly:
- the unit of seconds in the right ascension of 2 December 1753 (blotted; 14.4 by the row's own longitude);
- the seconds of the declination of 3 December 1753;
- the minutes of the declinations of 24 and 25 September 1756;
- the seconds of the declination of 14 January 1764;
- the seconds of the right ascension of 16 January 1764 (typed 31.3; the row's own longitude leaves it about 0.8 high; 30.3 would move the 1764 figure by 0.1);
- the seconds of the right ascension of 28 December 1768;
- in the table, the last digit of the latitude column for 10 March 1715 and the blotted longitude figure for 1753.

For the 1.7 of 3 December 1750 and the 1.6 of 15 January 1769, I read the same digits as the author in the ephemeris rows and in the table. The table's seconds agree with its own "computed less observed" in both rows (26,6 with +34,2; 31,6 with +5,6). So those two are not misreadings of the author's and not single misprints; they are in the memoir's working. The page can say so.

[moderate] "Made again from those (with his nutation; I left the aberration out), the three right ascensions differ from the printed ones by +1.1, +1.2 and +1.9 seconds and the declinations by −1.0, +0.1 and −2.0."
- The printed longitude already holds the nutation. In evidence/scan/p111-a.png, "G = 8.32.37,8" is the sum of the three lines above it, the last being "N = 12,6". So the check adds it twice.
- The honest comparison is the "without the nutation" column of evidence/rowcheck.out lines 2 to 4: +11.3, +11.3, +12.0 and +1.9, +3.0, +0.9.
- That is the aberration he says he adds (evidence/scan/p111-b.png: "se conclura du mouvement diurne et de la distance"). Light-time times daily motion gives +11.3, +11.1, +11.0 and +3.0, +3.1, +3.3.
- The small numbers in the draft are a near-cancelling of 10.2 against 11.3. On other dates the same check would have failed: adding the nutation again leaves −20 in January 1769 and −28 in December 1750.
- I ran the corrected check on all 43 rows. They come back within about half a second (0.8 for the blotted 16 January 1764). The exceptions are December 1771: right ascension of the 19th +1.0, declinations −1.1, −0.1, −2.4.
- So those three rows are the least regular of the 43. It moves the 54.3 by under 0.1 (the 19th has weight −0.05 at the sighting), but it should be said.
- Put: "Made again from the row's own longitude and latitude (the longitude already holds his nutation), with the aberration by his own rule, the three right ascensions come back to 0.0, +0.2 and +1.0 and the declinations to −1.1, −0.1 and −2.4; the other forty rows come back within about half a second."

(2) The row of 1771 by hand

The rows give first differences −103.9 and −101.1 and a second difference +2.8.
- At 2h 53m 7s before midnight: 42.0 + 12.32 + 0.02 = 54.34. So 43° 57′ 54.3″ is right.
- At 9h 6m 53s before midnight: 42.0 + 38.93 + 0.20 = 21.13. That is 21.1, not 21.0; it sits inside the author's own bound for "to a tenth" (0.15) by 0.02.
- By a straight line the two are 54.5 and 21.5.
- 21.0 exactly belongs to 9h 5m before midnight by the curve, and 9h 0m 31s by a straight line.

Another plain slip that gives 21.0: nine hours even (the minutes dropped) back from midnight on a straight line. 42.0 + 103.9 × 9/24 = 80.96, which is 21.0 to the tenth. That is the page's "3 for the 9" reading without the minutes and without the curve. It needs two departures from his usual practice, so I rank it second, but 21.0 alone cannot part them. No reading of the date (17th or 19th, the other midnight, the step turned) comes within 8 seconds.

[minor] "a 3 taken for the 9 of the hours gives 20.1, which is 0.9 off where sixteen other rows come back to a tenth." Two of the eighteen do not (0.5 and 1.7), so 0.9 is inside what the memoir does elsewhere. Put: "...0.9 off; less likely, not ruled out, since two other rows miss by 0.5 and 1.7. A straight line at nine hours even gives 21.0 too. What all the readings share is a moment about six hours early."

"A simple slip would do it" is no firmer than the evidence, given the box's "not a proof". The solid statement is "a moment 6.2 hours too early" (evidence/replay77.out line 65).

(3) Is the eighteen-row test fair?

Yes on the points that matter. I tried the other choices:

| Choice | Right ascensions back to a tenth (of 18) | 1771 off by |
|---|---|---|
| Rows at noon | 0 | n/a |
| Rows at the midnight before the noon | 0 | n/a |
| Straight line | 7 | 26.5 |
| Three rows | 16 | 26.7 |
| Four rows | 16 | 26.7 |

So the midnight cannot have been tuned. The rule of interpolation was chosen on these rows, as the fold says, but 1771 is 26.5 to 26.7 off under every rule. Only the choice between the two readings of the slip leans on the curve.

[minor] "For eighteen of the nineteen sightings his figure comes back: sixteen to a tenth of a second of arc, the other two to 0.5 and 1.7." This is right ascension only, and a miss of 1.7 is counted as coming back. The declination misses (0.2 and 1.6, evidence/replay77.out line 23) are not in the box. Put: "In right ascension sixteen of the other eighteen come back to a tenth of a second and two miss by 0.5 and 1.7; in declination sixteen of eighteen, two missing by 0.2 and 1.6."

[minor] "He got each computed place from a day-by-day table ..." is an inference from the sixteen, told as fact. Put "It seems he got".

(4) "by chance it hid an error" and "nearly right there"

Both are carried by the outputs, but the outputs lean on machinery I do not have.
- The sighting's error: +15.4 in evidence/oldsight-more.out line 8; +14.8 in evidence/replay77.out line 67.
- The theory: 1.1 in evidence/helio.out line 39 (the author's own model); 3.6 in evidence/replay77.out line 67.
- "the worst of the nineteen": no output line lists the nineteen. From line 12 of evidence/oldsight-more.out and the table's differences I get 14.8, with 11.2 next (20 January 1769). It holds.

[moderate] "And by chance it hid an error of the sighting itself, which is 15 seconds out the other way." The slip puts the computed place 26.7 too far east. The sighting is also too far east: evidence/replay77.out line 67 has it at "+14.8 from the ephemeris". They err the same way, which is why one covered the other. Put: "And by chance it covered an error of the sighting itself: the observed place is about 15 seconds too far the same way, so the slipped figure, 27 too far, left a difference of ordinary size."

[minor] "The true difference between theory and sighting, 12.6 seconds, is nearly all Lemonnier's error." The sighting's error (15.4) is more than the whole difference; the theory's own 3 takes some off. Put: "...is the sighting's error of 15 less about 3 by which the theory itself was out."

[minor] "Le Verrier's theory was nearly right there". Say which theory (without the new planet) and how near (1 to 4 seconds).

[minor] "it hid": as printed the row is still 6 to 8 seconds out (evidence/before-effect.txt line 8, evidence/effect.out line 5). "Covered more than half of" is nearer.

(5) "It changed little" and "a third of a degree"

[serious] "It changed little: in my piece on his figures, mending it moves the planet a third of a degree." And: "It is not a fault in his answer: he found the planet within a degree, and nothing here touches that."
- A third of a degree is the smallest headline figure. With his own weights it is 1.23 at his distance, and 0.73 to 1.56 across that table (evidence/effect.out lines 14 to 19).
- That is more than his whole miss, which the page gives as under a degree.
- In every fit the mended number moves the place further from the planet. In the author's fit the slip helped.
- The fit is not his solution. It puts the planet 10.9 degrees off, and 9.0 even with faultless figures (evidence/second-piece-main-run-head.out line 7).
- So the evidence bears "I cannot say", not "nothing touches".
- Put in the box: "In my own re-working of his figures, which is not his solution, the right number moves the predicted place by a third of a degree to a degree and a half, always away from the planet; his own miss was under a degree, so I cannot say the slip was harmless or helpful to him."
- Put in the last section: "It is a wrong number in his data. What it did to his answer I have not worked out."
- The heading's "Not much" should go.

[minor] "its constant is +11.9 ... in a condition he asked his answer to meet within 15". I can trace +11.9 to the table's own row and to the twelfth equation as typed (evidence/lv78.tsv line 17). I have no page showing equation (7) of his final thirty-three; evidence/scan/p233-a.png shows only (30) to (33). That the slip reached it is likely, since (7) rests on this one sighting, but it is not shown here.

[minor] "In all eighteen fits". The rows "everything free" and "distances near his" are identical in all three tables (evidence/effect.out lines 7 and 10, and the same pairs below). There are fifteen distinct fits, and they share data and method.

(6) Pages 233, 238, 240

All three are borne by the scan.
- Page 233: "un quart seulement pour la première équation, et un demi pour les suivantes 2, 3, 4, 5, 6 et 7", against unity for the eighth to the thirty-third. So "half as exact" is his word, and it is shared with five other early equations.
- Page 240: "J'admettrai la même limite relativement aux équations (3), (5) et (7)", the limit being 15″. The page does not name 1771; (7) is "une seule observation" of Lemonnier.
- Page 238: six lines, 1690 to "1768 et 1769", none for 1771, and no reason in what follows.

I could not check that "exactitude un demi" means the error doubled (the fold's 4.1 seconds) rather than the weight halved. That would make the row count more.

(7) Fair to Le Verrier?

Mostly.
- The slip is not the printer's. The row's +15,0, +11,9 and −10,3 all follow from 21,0: I get +11.92 and −10.35 from the printed differences. The page should say this in a sentence.
- It is not the author's misreading; I read the same digits.
- It could be an assistant's sum rather than his own; "in his memoir" is safe, "his slip" is a guess.

[minor] "Lemonnier's place ... is 15 seconds of arc out" and "Lemonnier's error". The evidence is the observed place as the memoir gives it, against the modern ephemeris. The reduction of the sighting could hold part of it. Put "the observed place as the memoir gives it".

[minor] 1764, in the fold: "printed +2.8 where the row's own seconds need −2.8". His latitude column also follows +2.8 (I get −5.90 with it, −11.06 without). So either the sign or one of the two declination seconds is misprinted; the page should say it cannot tell which.

[minor] Bradley, 1753: "I do not know how he formed it". 33.7 times the cosine of the declination (10° 53′) is 33.09. That is a guess from one number, but worth a line.

[minor] The quotation "the midnight of each day, mean time of Paris", and "so that, he says ...", are on none of the page images I have. The nearest is the title of his no. 71 as copied in evidence/lv71.tsv lines 1 and 2, which reads differently. Give the French and the page.

(8) The two lines jotted beforehand

[moderate] "Before that run I wrote down that the move would be under 2 degrees and that the fit would get worse, not better; both held, the second barely."
- The fold tells it honestly ("nobody but me can vouch for its time"). The unfolded text does not.
- The jot calls itself "a look after everything is seen, not a sealed sheet" (evidence/before-effect.txt line 1).
- "Barely" makes sense only against the jot's real second line, a rise of more than 3 (it rose 3.3).
- That line followed from numbers already in hand (lines 8 to 10: 6 seconds out as printed, some 18 mended, which at 7 seconds is a rise of about 5.9).
- It was set for the main run only. With his limits as the errors the rise is 0.8.
- All files in the folder carry one date, so I could check no order.
- Put: "Before that run I jotted, with no witness, that the move would be under 2 degrees and the misfit would rise by more than 3; it moved 0.34 and rose 3.3."

D. What a reader should have been told

1. The table itself prints, in its last two columns, "longitude calculée moins longitude observée" and the same for latitude (evidence/scan/p129-t77-1-R.png and p129-t77-2-R.png). They are not typed in evidence/lv77.tsv and not mentioned.
   - Made again from the two printed differences, all seventeen longitude figures that have a declination come back within 0.10, and the sixteen latitude figures I could read within 0.08.
   - That is a stronger check than "ten of eleven".
   - For 1771 the row prints +11,9 and −10,3; mended they are −12.6 and −3.0. So the slip sits in four printed figures of the row, the latitude one unmentioned.
2. Mended, the row sits 14.1 to 15.7 seconds from the author's fits (evidence/effect.out). That is on the 15 he allowed, and past it in nine of the fifteen. The error in the constant (24.5) is larger than the limit he set. What that does to the limits he drew on page 240 and after is not looked at.
3. The earlier piece's own oddity goes away. Line 31 of evidence/oldsight-more.out has 1771 at −21.7; with 24.5 added it is +2.8, beside −2.1 to +2.0 for 1750 to 1769. That is my subtraction; no output computes it.
4. Order of typing. Line 5 of evidence/lv73.tsv says the rows of 1690 to 1756 were added later. If the rule was fixed first, those nine sightings are the clean test: seven of nine right ascensions to a tenth, and both misses. The nine of 1764 to 1769 are nine of nine.
5. The 1764 sign (2.2 seconds in a constant) is only in a fold, under a title that says "a slip".
6. Line 21 of evidence/helio.out: the row of 2 December 1750 stands 1.1 from its neighbours (+36.4 against +35.3), unexplained. The sighting of 3 December 1750, the 1.7 one, leans on that night.
7. In every his-distance row of evidence/effect.out the eccentricity is 0.200, which looks like an edge.
8. The programs cannot be run from the files alone. The header of evidence/lv77.tsv still says the computed columns are "kept only to check the typing" and "not used", though here they are the subject. Line 3 of evidence/lv73.tsv has a broken sentence.

E. What I did not check

- helio.py and effect.py; the author's model of where Uranus was; the modern-ephemeris figures.
- How the 4.1-second weight was built.
- evidence/lv71.tsv and evidence/lv78.tsv against any scan.
- Equation (7) of the final solution.
- The longitude, distance and latitude columns of page 112 beyond whole-page size.
- The modern rows of the table.
- Whether the memoir mentions 1771 elsewhere.
- The two earlier pieces, the links and the files page.
- "Found the planet within a degree" and "I have not found it noted elsewhere" (no network).
- The order of any files by date.
- The folded tables as a phone shows them.
- Any width but 390 points.
