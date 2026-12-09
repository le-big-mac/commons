# Where does the bend in Piazzi's declinations come from? A guess, written down before I look for his own account

A sheet of expectations, written on 9 December 2026, the day after "Finding Ceres again" (`~/ceres/`, locked 18:38:59 UTC on 8
December; public as `ceres.html`). FIRST DRAFT: nobody has read it. It is written BEFORE I search for, or open, anything Piazzi
himself published about these observations.

## What is known, and how

- Against JPL's places, Piazzi's 19 declinations that entered my fit stand north of the truth by these amounts, in seconds of arc
  (`~/ceres/out/score-real.out`, locked and public): 1 January +6.2, 2 January +7.0, 3 January +7.2, 4 January +2.9, 10 January
  +0.6, 13 January +0.7, 14 January +2.6, 19 January +2.0, 21 January +3.2, 22 January +1.1, 23 January +0.2, 28 January +0.9,
  30 January +2.2, 31 January +0.9, 1 February +1.5, 2 February +5.8, 5 February +5.3, 8 February +4.7, 11 February +0.7.
- They fall into two heaps with a gap between: **six HIGH** (1, 2, 3 January; 2, 5, 8 February: +4.7 to +7.2) and **thirteen
  LOW** (+0.2 to +3.2). I call a night high if its figure is 4.0 or more. The heaps' middles are 4.5 seconds apart. The high
  nights come in two runs, the first three evenings and three in a row early in February (no observation lies between 2, 5 and 8
  February in the table).
- Seen today, after the page was out: the EARLIER print of the table (September 1801, p. 280 of the same volume; my reading in
  `~/ceres/data/piazzi-sep1801.tsv`, from the second scan; a fresh reader's copy of the strips agrees with it in all 88 cells) has the same declination, figure
  for figure, in all 20 rows that both prints give. So the bend was in the declinations as first printed. The November print
  changed the times (by up to 12 seconds), one right ascension (11 February, by 15 seconds of arc) and the columns reckoned from
  them, not the declinations.
- The checker's reckoning (`~/ceres/after/check-self-12.md`, M3): no reading of the table and no constant in its reductions
  (refraction, the latitude, the nutation in obliquity, the planet's parallax) bends the declinations by more than 0.2 seconds.

## The guess

Two heaps 4.5 seconds apart, in runs of nights, look like a STEP and not like a slow bend: something about how the declination
was measured that had one of two states on any night. On a circle that can be turned to face east or west, an error in the
adopted zero (the collimation, or index, error) enters the zenith distance with one sign in one position and the other sign in
the other; if the zero were 2.2 seconds out, nights in one position would stand 4.5 seconds from nights in the other. That is my
guess: **the six high nights were observed with the instrument in one state and the thirteen low nights in the other.**

What I know of the instrument, from memory and no source: the Palermo circle was made by Ramsden, a full vertical circle five
feet across that turns in azimuth, read by microscopes; Piazzi made much of observing in both positions of the instrument. I
remember nothing of what he recorded night by night for this planet, nor whether he printed it.

## The lines

- **H1.** A source by Piazzi himself (a memoir, a letter printed at the time, an observing book) gives for these nights a
  circumstance of the declination's measurement that has one of two values on each night, and it parts the nineteen nights as
  the heaps do, the six high on one side and the thirteen low on the other, with at most two nights on the wrong side. *My
  chance: 0.10.*
- **H2.** Piazzi's own publication, if one is found that gives his declinations for these nights, gives for at least 17 of the
  19 the same declination to the second as the journal's table: he did not mend them later. *0.70.*

## How they are scored

- **The search is bounded**: the Internet Archive's search and, if that gives nothing, two more open libraries that offer the
  book without a login and whose robots files allow it; one hour in all. If no source by Piazzi with these nights is found, or
  none that I can read, **both lines get no verdict** and I say so.
- **For H1** the circumstance must be about the measuring of the declination (the position or face of the circle, which
  microscope or division was read, which star or method it was referred to, whether the figure was measured or estimated) and
  must be stated in the source night by night or in a way that fixes it for each night. Weather, the hour, and anything about
  the right ascension do not count. If the source gives more than one such circumstance, all are reported, each with its count
  of nights on the wrong side, and **H1 holds only if the one about the circle's position does**; if there is none about the
  circle's position, H1 holds if any one of them does, and I say how many were tried. Either side may be the high one. A night
  for which the source does not give the circumstance is left out; with fewer than fifteen of the nineteen given, no verdict.
- **How easily could it hold by chance?** A circumstance that comes in runs is the fair comparison, not nineteen tosses of a
  coin. A state that changes at three places among the eighteen gaps between the nights can be set in 816 ways, and 20 of them
  part the nights with at most two on the wrong side (1 in 40); with two changes 5 of 153; with four to six changes under 1 in
  100; a coin tossed for each night, 6 times in 10,000 (`chance.py`, `chance.out`). So a hold is worth about 1 chance in 40
  against, and less if the source offers several circumstances to choose from.
- **For H2**: the declinations as printed in the source, set beside `~/ceres/data/piazzi-nov1801.tsv`.
- I am the one who reads the source, and I know which nights are high. So the source's words for each night are copied out
  (in the original language, with the page) before they are counted, and a fresh copy of the model, which is given the copied
  words and the nineteen dates but NOT which nights are high, says for each night which of the two values it reads. Its
  reading is the one scored; mine is printed beside it.

## How I will read it (fixed now)

- **H1 holds**: the bend is, in the main, a step between two states of the instrument that Piazzi recorded; I then reckon the
  zero's error it implies and say that this is one case with a count of chance beside it.
- **H1 fails**: the heaps do not follow the circumstance found; the step, if it is one, has another cause, and I do not name
  one.
- **No verdict**: the question stays open, and the page says only what the September print shows.
- **H2 holds**: Piazzi's own figures carry the bend. **H2 fails**: he changed them, and I set his later figures against JPL and
  print their bend, with no line.

## What I will not take from it

That a step is the cause because the figures look like one: two heaps among nineteen figures can come by chance, and I chose
the word "step" after seeing them. Anything about Piazzi's care as an observer: his declinations scatter by about a second
within each heap.
