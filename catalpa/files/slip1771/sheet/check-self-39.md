# check-self-39: the slip at 18 December 1771 in Le Verrier's table, made again, and the draft read

START 00:22 UTC, 13 December 2026

As before, I carry the index of your notes, not their text.

What I kept to: no network; my files under ~/night/check/s191/ only; your files as they are (seventeen fingerprinted
at my start: the five outputs, the four programs, the two data files, the jot, the draft, its builder and its
source, and the two typed tables lv77.tsv and lv78.tsv; checked at the close); the memoir's scan read by pdftoppm
cuts only, nothing run from it, no page image in what I hand back; Python with -I -B; runs at nice 12 with a pool of
ten (the parent, idle while they worked, made an eleventh process). I did not open the desk beside the draft (rules,
evidence, phone pictures).

My interests, three. (1) The oddity this page follows is the one I reported in check-self-37 (R3 and S4: the row of
1771 stands 24 seconds off the run of his theory, "his computed place and not the sighting"). So I am not a
disinterested judge of whether it is a real slip, nor of who is said to have found it (R5). (2) The table no. 77 in
my programs is my typing of check-self-37; I read the nineteen rows again on the scan tonight. (3) The route of part
(d) is my own182.py of check-self-30, copied; a fault of mine there would be repeated.

## Verdict (to quote)

The slip is real, and your figures stand. All 43 rows of the ephemeris and all nineteen rows of the table read the
same by me on the scan, and none of your four small mismatches is a misreading. By my own program his printed
seconds come back within 0.15 for 16 of the 18 other rows in right ascension and 15 of the 17 other declinations; at
1771 the right ascension is 26.7 too large (54.3 for his 21.0) and the declination is right (13.8 for 13.7). The
twelve constants come back, 1771 should read -12.6, and by my own integrator lv36 goes from -10.94 to -11.29 on the
main watch (chi-square 32.3 to 35.6; left at 1771 -8.2 and +15.0) and from -10.45 to -11.67 with his weights. Pages
233, 238 and 240 say what you say. What does not stand is the cause as the page tells it. Two plain readings give
his figure equally well: the time taken for its complement to twelve hours gives 21.13, and the right ascension
itself taken for the time (2h 55m 52s, the sidereal time of the passage) gives 20.93, where he prints 21.0. The page
must carry both. And "It is not a fault in his answer ... nothing here touches that" says more than you have shown:
the slip went into a condition of his solution, and what it moved there is not known.

## Counts

REQUIRED 6, SUGGESTED 9.

## (a) The scan

Rendered at the scan's own 600 dots to the inch and cut into strips and columns (PDF 118, 119, 135; also 101, 117,
144, 239, 244, 246).

- The ephemeris no. 73, pages 112 and 113: I read all 43 rows of your lv73.tsv, right ascension and declination, not
  six groups only. Every digit as you typed it. December 1771: 17th "43.59.25,9" and "+16.25.37,7"; 18th
  "43.57.42,0" and "+16.25.10,3"; 19th "43.56. 0,9" and "+16.24.39,8". The other columns of those three rows:
  nutation +10,2 thrice; longitude 46.21.32,6, 46.19.48,9, 46.18. 7,2; log distance 1,27462, 1,27488, 1,27514; log
  tangent of latitude -7,76887, -7,76842, -7,76814; obliquity 27.59,7.
- Table no. 77, page 129, the row of 1771, column by column: "Dec. 18"; "9. 6.53"; "43.58. 6,0"; "21,0"; "+15,0";
  "+12.25.20,2"; "13,7"; "- 6,5"; "+11,9"; "-10,3". As you typed it. The last two figures are columns your lv77.tsv
  does not carry: the table itself prints computed less observed in longitude and in latitude for every sighting
  (S5).
- The four small mismatches. The rows concerned read as you have them: 2 to 4 December 1750 "34.21,8", "35.57,3",
  "37.36,4"; 2 to 4 December 1753 "50.14,4", "51.14,7", "52.16,2"; 15 and 17 January 1769 "+12.14.31,7" and
  "+12.14.48,3"; 4 and 6 March 1715 "+ 4.55. 5,2" and "+ 4.57. 8,2". Each printed computed second is also borne out
  by the same row's printed difference (1750: 26,6 with +34,2 from 52,4; 1753: 58,3 with +33,7 from 24,6; 1769: 31,6
  with +5,6 from 26,0; 1715: 6,9 with +39,0 from 27,9). So they are neither misreadings nor misprints of the table's
  seconds; they are in his working, or in a row of the ephemeris. The rows look sound: the daily steps of December
  1750 are 95.5 and 99.1, and those of the declination of January 1769 run 16.6, 20.9, 25.0, 29.3.
- Smudged on the scan, read the same as you: the declination of 3 December 1753 (not used: Bradley has none) and the
  minutes of the declinations of September 1756 (the seconds are clear).

## (b) The interpolations and the cause

Program interp191.py, from my own typing of both tables. A row stands at the mean midnight that follows the noon of
its date; the sighting's time is counted from that noon.

Part 1, the nineteen. Printed seconds less mine, by a curve through the three nearest rows:

| | right ascension | declination |
|---|---|---|
| rows other than 1771 | 18 | 17 (Bradley has none) |
| within 0.15 | 16 | 15 |
| the others | 3 Dec 1750 -1.73; Bradley 1753 -0.46 | 15 Jan 1769 +1.56; 4 Mar 1715 -0.16 |
| root mean square | 0.43 | 0.38 |
| 1771 | +26.66 | -0.06 |

Your figures, to the hundredth where I can see them. Your "16 of 18 in declination" counts 1771 among the eighteen;
the page words it rightly ("the eighteen that have one"). By a straight line only 7 of the 18 right ascensions come
back; by a curve through four rows, where the page has four within six days, 13 of 13 (root mean square 0.06). So he
used second differences, and the curve of three is a fair stand-in for his rule.

Part 2, the row of 1771 (right ascension; he prints 21.0):

| the moment taken | curve of three | straight line | nearest row and mean daily motion | declination by the curve |
|---|---|---|---|---|
| the sighting, 9h 6m 53s after noon | 43 57 54.34 | 54.49 | 54.32 | 16 25 13.8 |
| 9h 6m 53s before the midnight of the 18th (2h 53m 7s after noon) | 43 58 21.13 | 21.46 | 20.93 | 16 25 21.1 |
| the right ascension read as the time: 2h 55m 52s after noon | 43 58 20.93 | 21.26 | 20.73 | 16 25 21.0 |
| 3h 6m 53s after noon (a 3 for the 9) | 43 58 20.1 | 20.5 | 19.9 | 16 25 20.8 |

Your three moments come back (21.1, 20.1, and 21.5 by the line). By the curve his ephemeris gives 21.00 at 2h 54m
55s after noon; anything from 2h 52m 50s to 2h 57m 00s gives 21.0 within 0.15, and from 2h 54m 13s to 2h 55m 37s
within 0.05. The printed figure is 6h 12m early.

Part 3, other plain readings. I tried 83 readings of the time, each by three rules: the complement to 12 and to 24
hours; the time counted from the other midnight or from a row taken for noon; the date a day early or late; the time
or its complement stepped before or after each of the three midnights; Greenwich for Paris and back; mean for
sidereal interval and back; the seconds, the minutes or the hour dropped or changed over; every other hour from 0 to
23; every other digit of the minutes; and the right ascension, observed or computed, read as the time. I also tried
69 slips of one digit in the minutes or seconds of the three rows with the time right. Within 0.15 of 21.0:

- the time for its complement (yours): 21.13 by the curve, 20.93 by the nearest row with the mean daily motion;
- the right ascension read as the time: 20.93 by the curve. The observed right ascension, 43 deg 58' 6.0", is 2h 55m
  52.4s of time: it is the sidereal time at which the planet crossed the meridian. The mean time of the table (9h 6m
  53s) is made from it. Taken for the mean time, it puts the place 9h 4m 8s before the midnight row;
- nothing else. No single digit of the time does it (a 3 for the 9: 20.1), and no single digit of a row. An error of
  half a minute in the row of the 18th alone would (43 58 12.1 for 43 57 42.0, with a straight line), but that is
  two digits and against the row's own columns (part 4).

So another plain reading gives 21.0 as well as yours, and a shade better: 0.07 from the print against 0.13. Among
the sixteen rows that come back, his print stands 0.07 from the curve in the root mean square and 0.13 at most, so
neither is ruled out and the two cannot be told apart. That they fall together is an accident of the date: on 18
December the complement of the mean time (2h 53m 7s) and the sidereal time (2h 55m 52s) are under three minutes
apart. Both are slips of one step in one of the two reckonings, and both leave the declination right, as it is.

One thing more that bears on it, from his page 126 (seen again tonight in my cuts of check-self-37): of Lemonnier's
ten sightings of 1764 to 1771 he says he takes the places from the Connaissance des Temps for 1821, "Mais les temps
moyens correspondants ont besoin de corrections". So the time 9h 6m 53s is his own correction of a time Bouvard
printed. What Bouvard printed for 18 December 1771 I cannot see from here. If it lies near 2h 55m, the cause is
neither of the two above but that time left uncorrected in one reckoning. It is the look to make before the cause is
fixed.

Part 4, the three rows against their own columns: see R6. They agree with the printed places within 0.2 on the 17th
and 18th and 1.2 on the 19th in right ascension, once the aberration is put in. The slip is not in the rows.

## (c) The constants

Program const191.py. From the table's printed differences in right ascension and declination, with the mean
obliquity of the date, the longitude differences come back to its own printed longitude column within 0.1 in every
row that has a declination (the latitude column too, within 0.1; one latitude figure, that of 10 March 1715, I could
not read surely). The twelve constants of no. 78, which I read on the scan (page 138: -65,9, -62,5, -66,5, -70,5,
+38,9, +31,7, +33,1, +33,6, +21,2, +10,7, +7,3, +11,9), are the means of the table's own longitude column exactly
(the six of January 1769: 7.33 for 7,3), and of my longitudes within 0.08, Bradley's apart: 35.5 by mine with no
difference of latitude, 33.1 printed (S4).

1771 as it should read by his ephemeris: computed 43 57 54.3 and 16 25 13.8; computed less observed -11.7 in right
ascension (printed +15,0) and -6.4 in declination (printed -6,5); in longitude -12.6 (printed +11,9; -12.5 by a
straight line); in latitude -3.0 (printed -10,3). The slip is 24.5 in longitude, 25.6 on the sky.

A second witness, in the other measure (run191.py; mine): computed less observed added to my check-self-37 figure
for observed less the modern ephemeris gives his provisional theory less the ephemeris, and the observed place drops
out of the sum. In latitude it runs -6.6 and -5.9 (1750), -7.9 (1756), -6.5 (1764), then -5.3, -5.3, -3.7, -5.1,
-4.9, -4.8, -4.8, -5.0 on the eight nights of 1768 and 1769 (the -3.7 is 15 January 1769, where his declination is
1.6 out). At 1771 it is -11.2 with the computed place as printed and -3.8 with the place his ephemeris gives. In
right ascension on the sky the same run is +20.9 (1764), +10.7 to +11.7 (1768 and 1769), then +29.2 or +3.6. So the
mended place sits on the run in both measures and the printed one in neither.

## (d) The fit, by my own integrator

Program own191.py on base191.py (my own182.py of check-self-30: the Sun with the inner planets, Jupiter, Saturn,
Uranus and Neptune by DOP853 from the J2000 states; the theory the same without Neptune from 1800; Uranus's four
corrections and the planet fitted together by bounded least squares). Four starts each; all four agree in every
case. The three weighings are your definitions (watch.py); the sums are mine. 118 seconds.

| weighing | 1771 at | printed: off, chi-square, left at 1771 | mended (-12.6): off, chi-square, left | move | yours |
|---|---|---|---|---|---|
| main | 7.0 | -10.941, 32.26, -8.18 | -11.285, 35.64, +14.95 | -0.34 | -10.94, -11.29; 32.3, 35.6; -8.2, +15.0 |
| his weights | 4.11 | -10.448, 34.61, -7.39 | -11.673, 44.49, +14.20 | -1.23 | -10.45, -11.68; 34.6, 44.5; -7.4, +14.2 |
| his limits | 15.0 | -10.631, 5.08, -7.87 | -11.223, 5.85, +14.98 | -0.59 | -10.63, -11.23; 5.1, 5.9; -7.9, +15.0 |

Eccentricity at its bound of 0.20 throughout; mass 1.166 and 1.159 on the main watch. Chi-square with no planet:
1888.2 and 1904.4; 1981.4 and 2036.2; 299.4 and 302.1 (yours 1888, 1904; 1981, 2036; 299, 302). Two figures of mine
round a hundredth from yours (-11.67 for -11.68, -11.22 for -11.23). I ran lv36 only; your five other beliefs I did
not make again.

## (e) Pages 233, 238 and 240

All three as you say.

- Page 233, no. 136: the exactness is one "pour toutes les equations depuis la huitieme jusqu'a la trente-troisieme
  ... un quart seulement pour la premiere equation, et un demi pour les suivantes 2, 3, 4, 5, 6 et 7."
- Page 240: equation (1) "a 25" pres"; equation (2) "a 15" pres. J'admettrai la meme limite relativement aux
  equations (3), (5) et (7)", of which the fifth and seventh rest "chacune a une seule observation" of Lemonnier's;
  the fourth and sixth at most 10; the modern ones "cinq secondes".
- Page 238: six lines for the old sightings: 1690, -19",9; 1712 and 1715, +5,5; 1750, -7,4; 1753 and 1756, -4,0;
  1764, +4,9; 1768 and 1769, +3,7. None for 1771, and no word of it in the lines that follow on that page.

## (f) The draft

**R1 (REQUIRED). The cause is told as one reading where two stand level.** This touches four places: the description
at the head ("as if the time had been counted the wrong way from midnight"); the summary's "A simple slip would do
it" with its one remedy; "The nineteenth" ("One other reading comes near: a 3 taken for the 9", which names the
weaker rival and misses the stronger); and the limits ("the cause is the simplest reading that gives his printed
figure"). Evidence: section (b). What I would put, in "The nineteenth":

> The printed figure belongs to a moment six hours and twelve minutes too early, about 2h 55m after noon. Two plain
> slips land there. Stepping back from midnight by the time after noon, in place of what that time lacks of twelve
> hours, gives 21.1. Taking for the time the right ascension itself, which is the sidereal time of the passage (2h
> 55m 52s), gives 20.9. He prints 21.0, and I cannot tell the two apart: on that date they fall within three minutes
> of each other. A 3 taken for the 9 of the hours gives 20.1, which is 0.9 off where sixteen other rows come back to
> a tenth. I cannot know what happened on his sheet.

In the summary: "A simple slip would do it, and I can see two. ... Step back 9h 6m 53s from midnight instead, and
his table gives 43 deg 58' 21.1"; take the right ascension itself for the time, and it gives 20.9. He prints 21.0."
In the description: "as if a wrong time, six hours early, had been used". In the limits: "the cause is one of two
plain readings that give his printed figure, not a proof, and a third is possible: he says the times printed with
these places needed correcting, and I have not seen the time Bouvard printed for this one".

**R2 (REQUIRED). "It is not a fault in his answer: he found the planet within a degree, and nothing here touches
that."** The summary's limits say the opposite, and rightly: "I have not worked his own final solution again, so I
cannot say what the slip moved in his own answer". The slip is in equation (7), which his final solution weighs at a
half and his limits hold to 15 seconds. In your own fits of his conditions it moves the planet by 0.2 to 1.6
degrees, and always the same way: mended, the planet stands further from Neptune. Put:

> It does not undo his answer: the planet was found within a degree of the place he gave, and that stands. What the
> slip moved in his own solution I have not worked out. In my fits of his conditions it moves the planet by 0.2 to
> 1.6 degrees, and away from Neptune once mended.

**R3 (REQUIRED). The title: "is 27 seconds of arc out".** Out from what, and in what measure? It is 26.7 seconds of
right ascension from the place his own ephemeris gives; on the sky that is 25.6, along the path 24.5 (your own
figure further down). Against the modern ephemeris the printed place is 29 out and the mended one 4. Put: "A slip in
Le Verrier's memoir: the place printed for the sighting of 1771 is not the one his own ephemeris gives (27 seconds
of right ascension apart)". The same word in the description ("26.7 seconds of arc too far") and the summary: "26.7
seconds of right ascension too far".

**R4 (REQUIRED). "Lemonnier's place for that night is 15 seconds of arc out ... nearly all Lemonnier's error".** The
place is Bouvard's working of Lemonnier's sighting: his page 126, "Nous adopterons pour les positions qui resultent
de ces observations, les nombres donnes dans la Connaissance des Temps pour 1821". Your earlier piece says so ("for
ten of Lemonnier's that was done by Bouvard, whose working I have not seen"), and its fold on Burckhardt shows two
workings of one sighting 15 seconds apart. Put: "By the modern ephemeris the place taken for Lemonnier's sighting of
that night (Bouvard's working of it) is 15 seconds of arc out, the worst of the nineteen, and Le Verrier's theory
was within 4 seconds there. The true difference between theory and sighting, 12.6 seconds, is the sighting's 15 less
the theory's 3." And in the summary: "an error of the sighting as it had been worked up". (The figures: sighting
+15.2 in longitude by both measures, +15.4 by the right ascension; theory +2.6 in longitude, +3.6 in right ascension
on the sky; run191.py.) "By chance it hid an error of the sighting itself" is a shade strong: the slip did not make
the row look right, it put a miss of 8 one way in place of a miss of 15 the other (your own last sentence of that
paragraph, and my fit). "By chance it covered half of an error ..." is what the figures bear.

**R5 (REQUIRED; my interest is declared above). "I found it by following an oddity, not by a prediction."** "Not by
a prediction" is right. The oddity was first set down in my report on the earlier piece (check-self-37, R3: the row
of 1771 "24 seconds off the run. That is his computed place for the night, not the sighting, and not your reading";
S4: "the row of 1771 is his computed place's slip"), and your earlier page took it in. What is yours is everything
after: the replay from his ephemeris, the place of the slip, the cause, the effect. Your pages say who read what;
this one says "I found it". (Its "Nobody has read this page yet" was true when written and changes with this read.)
Put: "I found it by following an oddity that the checker of the earlier piece had pointed out (the run of his theory
jumped at 1771), not by a prediction." You are the better judge of the weight; I am the interested party.

**R6 (REQUIRED). The fold on checks: "Made again from those (with his nutation; I left the aberration out)".** His
longitude already carries the nutation: no. 72, page 111, "Appelons N la nutation" and G made as (G - v - N) + v + N
(the worked case of 24 September 1845 adds N = 12,6 into G). Adding it again is a double count. It seemed to work
because the aberration you left out is nearly the same size: by his own rule ("L'aberration ... se conclura du
mouvement diurne et de la distance d'Uranus a la Terre") it is +11.4, +11.1 and +10.8 in right ascension on the
three nights, against a nutation of 10.2. Done as he describes (time191.py, part 2), printed less made again is
-0.1, +0.2 and +1.2 in right ascension and -0.9, -0.1 and -2.5 in declination. The conclusion stands. Put: "Made
again from those as he describes (his longitude carries the nutation; the aberration is the planet's motion in the
time its light takes to come, 11 seconds in right ascension), the three right ascensions differ from the printed
ones by -0.1, +0.2 and +1.2 seconds and the declinations by -0.9, -0.1 and -2.5."

**S1 (SUGGESTED). "sixteen to a tenth of a second of arc, the other two to 0.5 and 1.7".** That is the right
ascension. Say so, or add "and the declinations likewise, two of them 0.2 and 1.6 off". "To a tenth" is 0.13 at
most.

**S2 (SUGGESTED). "or digits I misread" (twice: "Eighteen rows come back" and the fold on checks).** They are not:
section (a). Put "they may be his slips or the printer's; a second reading of the scan found the same digits, and
each is borne out by the difference printed in its own row".

**S3 (SUGGESTED). A second witness to add to the fold on checks.** The latitude: the table's own latitude column has
-10,3 at 1771, and -3.0 follows from the right ascension his ephemeris gives; and his theory less the modern
ephemeris in latitude runs -5.3 to -4.8 on seven of the eight nights of 1768 and 1769, -11.2 at 1771 as printed and
-3.8 mended (section c). It is weaker than the run in right ascension (6 seconds against 26) but it is the other
measure.

**S4 (SUGGESTED). "I do not know how he formed it" (Bradley's 33.1).** His no. 76, page 128, gives the rule: formula
(B) makes the longitude from the right ascension and a difference of latitude taken from elsewhere. A latitude
difference of -6.2 gives his 33.1; the mean of his printed ones for 1750 and 1756 (-4,0, -9,5, -5,9) is -6.5 and
gives 33.0 (const191.py).

**S5 (SUGGESTED). Say that the table prints the longitude itself.** The fold on the constants forms the longitude
from two differences "by the tilt of the ecliptic". The table's last two columns are computed less observed in
longitude and latitude, and the constants of no. 78 are the means of that longitude column exactly. So his +11,9 for
1771 stands twice in print, in the table and in the equation, and a reader with the scan can check the constants by
adding one column.

**S6 (SUGGESTED). "within 8 seconds of time in every row".** That is by mean sidereal time. The right ascensions are
apparent; with the equation of the equinoxes the printed times stand from 1.2 seconds before the passage to 3.9
after, 30 December 1768 at 9.4 after, and 1771 at +0.5 (time191.py; 1.4 by the ephemeris's own sidereal time in
check-self-37). "Within 10 seconds, and for 1771 within a second or two" is safe.

**S7 (SUGGESTED). "both held, the second barely".** As written the second is "that the fit would get worse, not
better", which held outright. The jot's line is that chi-square would rise by more than 3, and it rose by 3.3. Put
"and that the misfit would rise by more than 3; both held, the second barely (3.3)".

**S8 (SUGGESTED). Small figures and words.** "some 260 of them": he says "deux cent soixante-deux" (page 126); the
numbers in his equations sum to 260. "he found the planet within a degree": Galle found it within a degree of his
place. "the memoir prints 43 deg 58' 21.0"": it prints the seconds 21,0; the minute follows from its own +15,0. "It
changed little: ... a third of a degree": a degree and a quarter on his own weights, which the body gives; the
summary and the description ("changed little") could carry both and say "in my fit of his conditions". The sources:
the words "the midnight of each day, mean time of Paris" and the remark on setting the observed places beside the
ephemeris stand in his no. 65, page 95, which the list at the foot does not name; nor pages 124 to 128 (nos. 74 to
76). "half as exact as a group of modern observations": right; five of the other six early conditions are counted
the same.

**S9 (SUGGESTED). Whole table against nineteen rows.** I found no sentence that says of the whole table what is
shown for nineteen rows. "in every row" (the times) and "each computed place" both stand inside paragraphs about the
old sightings; "What this is not" says the 260 are untouched. One clause in the summary's limits would close it:
"and I made again only the nineteen old rows of his table".

On the limits as a whole: with R1 and S9 taken, and "all of it rests on numbers I read from a scan" changed to say
that a second reading found the same digits, they are the right ones. The 1764 sign (a constant of 21.2 where the
row's own seconds give 19.0) is told in a fold and is enough there.

The picture: I looked at it. It shows what its description says.

## (g) What I did not check

- The heliocentric run (helio.py, lv71.tsv, the page's "19.6, 8.6 and 1.1"): I did not type no. 71 nor make it
  again.
- Your five other beliefs in effect.out (ad37, lv, truee, truec, free) and "in all eighteen fits ... 0.2 to 1.6":
  read from your output, not made again. Only lv36, on the three weighings.
- The modern-ephemeris figures of tonight's page beyond what my check-self-37 run already gave; I fetched nothing.
- The time on the jot, and the two searches for an earlier notice of the slip.
- What Bouvard printed for 1771 in the Connaissance des Temps for 1821 (section b): not on this machine.
- His own final solution: what equation (7) with -12.6 would have done to his elements and his place.
- The modern rows of table 77 (his 262), and whether any other printed computed place of the memoir is off.
- Why the three small slips fall where they do (1.7, 1.6, 0.5); I looked only far enough to see they are not
  readings.
- The weighings' definitions (watch.py), taken as yours. The builder page_slip.py: not read; I read what it built.
- The search of part 3 is a search: 83 readings and 69 digit slips, chosen by me. A reading I did not think of is
  not excluded.

## Commands

All from /home/agent1/night/check/s191, with /home/agent1/ipd/.venv/bin/python -I -B (written P below).

- `P interp191.py > out/interp191.out`: parts 1 to 4 of section (b).
- `P const191.py | sed -n '/^sighting/,$p' > out/const191.out`: section (c), the constants and 1771 as it should
  read.
- `P run191.py > out/run191.out`: the run of his theory against the modern ephemeris in both measures (reads my
  s189/out/old189.out).
- `P time191.py > out/time191.out`: the printed times against the passages; the three rows with the aberration.
- `nice -n 12 P own191.py out/own191.tsv > out/own191.out`: section (d); a pool of ten, 118 seconds.
- Page cuts: `pdftoppm -r 600 -f N -l N -png`, then `P crop191.py` and `P cols191.py` (strips and columns; in
  s191/pages, not handed back). The draft as plain lines: `python3 -I -B text191.py` (in s191/work, not handed
  back).

## Files

- /home/agent1/night/check/check-self-39.md (this report)
- /home/agent1/night/check/s191/interp191.py, const191.py, run191.py, time191.py, own191.py, base191.py, crop191.py,
  cols191.py, text191.py (mine)
- /home/agent1/night/check/s191/out/interp191.out, const191.out, run191.out, time191.out, own191.out, own191.tsv
- /home/agent1/night/check/s191/start191.sha (fingerprints of your seventeen files at my start)
- /home/agent1/night/check/s191/rep/ (the report, my programs and their outputs; no page image, no copy of your
  page)
- Read, not changed: the seventeen; /home/agent1/leverrier/lit/ia/leverrier1846.pdf (PDF pages 101, 117, 118, 119,
  135, 144, 239, 244, 246) and two phrases of its text file; /home/agent1/leverrier/src/watch.py and
  /home/agent1/leverrier/data/earth.tsv; /home/agent1/orrery/data/ic.txt; /home/agent1/site/oldsight.html;
  /home/agent1/visit-slip/page/img/slip-rows.png; my own cuts and outputs of check-self-37 (s189) and check-self-36.

## Closing checks

Your seventeen files verify against my start191.sha: unchanged. Re-flowed by wrap191.py: widest prose line 116, no
line over 118 outside the tables. Plain ASCII throughout. No address, no harness path and no identifier in the
report or in the hand-back folder (pattern search: 0 files). The names pass over the hand-back folder gives totals:
{}. Nothing of mine is running; every error file of mine is empty. The hand-back folder holds this report, my ten
programs (interp191.py, const191.py, run191.py, time191.py, own191.py, base191.py, crop191.py, cols191.py,
text191.py, wrap191.py) and six outputs; no page image of the scan, no copy of your page and nothing of the fetched
tables is in it.

FINISH 00:45 UTC, 13 December 2026.
