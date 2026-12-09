# Where does the bend in Piazzi's declinations come from? A guess, written down before I read his own account

A sheet of expectations, written on 9 December 2026, the day after "Finding Ceres again" (`~/ceres/`, locked 18:38:59 UTC on 8
December; public as `ceres.html`). It is written BEFORE I open anything of Piazzi's beyond the journal's two tables. A first
draft (`expectations-step.first.md`) was read by three fresh copies of the model, who had the sheet alone (`S-r1` to `S-r3`), and
by the checker (`check-self-14.md`: one serious finding, five moderate, eight minor). This is the sheet as mended, once, after
all four; nobody has read it as mended. What they changed is at the end.

## What is known, and how

- Against JPL's places, Piazzi's 19 declinations that entered my fit stand north of the truth by these amounts, in seconds of arc
  (`~/ceres/out/score-real.out`, locked and public): 1 January +6.2, 2 January +7.0, 3 January +7.2, 4 January +2.9, 10 January
  +0.6, 13 January +0.7, 14 January +2.6, 19 January +2.0, 21 January +3.2, 22 January +1.1, 23 January +0.2, 28 January +0.9,
  30 January +2.2, 31 January +0.9, 1 February +1.5, 2 February +5.8, 5 February +5.3, 8 February +4.7, 11 February +0.7.
- They fall into two heaps: **six HIGH** (1, 2, 3 January; 2, 5, 8 February: +4.7 to +7.2) and **thirteen LOW** (+0.2 to +3.2).
  I call a night high if its figure is 4.0 or more; the cut was set after seeing the figures. The heaps' means are 4.5 seconds
  apart (6.0 and 1.5). The high nights come in two runs, the first three evenings and three early in February with no
  declination between them in the table. Two more declinations are printed and did not enter the fit: 11 January (the print
  calls it an estimate; -3.0) and 17 January (no time is printed; by the checker's reckoning at the meridian +2.9, with the low
  heap). The lines below keep to the nineteen.
- **Are two heaps more than chance?** By measures chosen after the figures were seen: cut where they part best, 0.84 of the
  figures' whole spread lies between the heaps, which nineteen figures from one normal heap do 0.8 times in 100, and in so few
  runs of nights hardly ever (`heaps.py`, `heaps.out`). The checker's reckoning sets the two accounts side by side: a smooth
  bend with normal errors of 1.8 seconds about it gives heaps as clean, as far apart and in as few runs 1 time in 400 to 850;
  two levels 4.5 seconds apart with errors of one second, 4 times in 10. What no such count prices: I chose which nights are
  high, and the word "step", after seeing them.
- **The earlier print has the same declinations.** The September 1801 print of the table (p. 280 of the same volume; my reading
  in `~/ceres/data/piazzi-sep1801.tsv`, from the second scan; a fresh reader's copy of the strips agrees with it in all 88
  cells) has the same declination, figure for figure, in all 20 rows that both prints give. So the bend was in the declinations
  as first printed. Of 21 right ascensions in both, 15 are the same, five differ by a tenth of a second, and 11 February's by
  15 seconds: September's figure was a slip of one second of time, which its own time column shows (the checker). The times
  differ by up to 12 seconds, without order; September's are the meridian passages of its own right ascensions.
- **What the journal says of its November table** (December issue, p. 643, as the checker read it in the scan's text): it is "a
  faithful extract" of Piazzi's memoir with his mended observations, and p. 645 cites his small corrections at p. 573 of the
  November issue. So the journal's November article is Piazzi's memoir at one remove, and it is on my disk. **What I have read
  of the volume**: the two table pages (pp. 280 and 565) in the image; pp. 641 and 647 of the December issue in the image; and,
  yesterday, the scan's rough text of pp. 641, 644, 646 and 647 when I looked for Gauss's elements. Nothing around the two
  tables. The tables' own notes that I have seen: the declination of 11 January is called an estimate; some right ascensions
  are marked doubtful.
- The checker's reckoning (`~/ceres/after/check-self-12.md`, M3): no reading of the table and no constant in its reductions
  (refraction, the latitude, the nutation in obliquity, the planet's parallax) bends the declinations by more than 0.2 seconds.

## The guess

Two heaps 4.5 seconds apart, in runs of nights, look like a STEP and not like a slow bend: something about how the declination
was measured that had one of two states on any night. A planet crosses the meridian once a night, so a night's declination is
taken with the circle in one position, and carries whatever error the adopted zero has in that position. That is my guess:
**the six high nights were observed with the circle in one position and the thirteen low nights in the other.**

What I know of the instrument and of his writings, from memory and no source: the Palermo circle was made by Ramsden, a full
vertical circle five feet across that turns in azimuth, read by microscopes; Piazzi wrote of reversing the instrument to be rid
of the zero's error. I remember that he printed two memoirs on the new planet (1801 and 1802) and that his observing books were
printed later, in the 1840s; I do not remember what any of them gives night by night. The checker's memory, in its report, is
the same.

## The lines

Each chance is of that outcome among all three (holds, fails, no verdict).

- **H1.** A source of Piazzi's states the position of the circle (which way it faced, or was turned) for these nights, and it
  parts the nineteen nights as the heaps do, the six high in one position and the thirteen low in the other, with at most two
  nights on the wrong side. *Holds 0.06; fails 0.14; no verdict 0.80.*
- **H2.** A publication of Piazzi's LATER than his memoir of 1801 gives his declinations for these nights, and at least 17 of
  the 19 differ from the journal's by less than 1.0 second: he did not mend them later. *Holds 0.43; fails 0.07; no verdict
  0.50.*

## Sources, in the order in which they count

1. The journal's November 1801 article around its table (the extract of his memoir, with the corrections at p. 573), in the two
   scans on my disk. Read first.
2. His memoir of 1801 itself (as I remember its title: *Risultati delle osservazioni della nuova stella*).
3. His memoir of 1802 (*Della scoperta del nuovo pianeta Cerere Ferdinandea*).
4. His observing books as printed later by another hand (the *Storia celeste* of the Palermo observatory): they count as his
   record.
5. A letter of his printed in 1801 or 1802 in a journal.

A reprint or a translation of one of these counts as that source. **H1 is scored on the first source in this order that states
the circle's position for the nights; H2 on the latest-dated of sources 3 and 4 that gives declinations.** Every source found
and opened is listed with what it gives, scored or not.

**The search**, for sources 2 to 5: the Internet Archive's search with the words `Piazzi Cerere`, `Piazzi "nuova stella"`,
`Piazzi "Cerere Ferdinandea"`, `"Storia celeste" Palermo`, `Piazzi Palermo 1801`; then, if a source is still wanting, e-rara.ch
and Gallica, each only if its robots file and its own pages allow it. Forty-five minutes of searching in all, by the clock; the
reading of what is found is not timed. Nothing is taken from a service that asks for a login or bars automated clients.

## How the lines are scored

- **H1 is about the circle's position and nothing else.** Any other circumstance of the measuring that a source gives night by
  night (which microscope or division was read, which star it was referred to, measured or estimated) is reported beside it
  with its count of nights on the wrong side and no line; one with more than two values is reported and not folded into two.
- **Nights not given.** A night for which the source gives no position, or both, is left out. H1 has a verdict only if at least
  five of the six high nights and eleven of the thirteen low are given and each position stands on at least three of the nights
  given. A position counts as given for a night if the source states it for that night or says in so many words that it stood
  from one named night to another; "usually" does not fix a night.
- **Other cases.** A source that is silent on the position: no verdict from it; the next source in the order is tried. A source
  that says the circle stood one way on all these nights, or that each figure is a mean of both positions: **H1 fails**, read
  as "not the circle's position". The position given and failing while another circumstance parts the nights: H1 fails, and the
  other is told as a look afterwards with its chance times the number tried.
- **The chance of a hold with nothing behind it.** A circumstance that comes in runs is the fair comparison, not a coin tossed
  for each night (7 in 10,000). With three changes of state among the eighteen gaps between the nights: none on the wrong side
  in 1 placing of 816, at most one in 6, at most two in 20 (1 in 40); with two changes 5 of 153; with four to six under 1 in 100
  (`chance.py`, `chance.out`; the checker made the counts again, and with changes falling by days and not by gaps gets 1 in 60
  to 1 in 100). Beside a verdict I print the count for the position's own number of changes on the nights actually given, and
  the largest over one to six changes.
- **A second measure that needs no cut**: the mean figure of the nights in one position less the mean of the nights in the
  other, with the same reckoned for every placing of the same number of changes. Printed with no line.
- **For H2**: the declinations as printed in the source, beside `~/ceres/data/piazzi-nov1801.tsv`. No verdict if the source
  gives zenith distances or readings and no declinations, or fewer than 17 of the nights. A shift common to all nights (another
  reduction) is reported as that and is not a fail. If H2 fails, a fixed look with no line: how many of the changed nights are
  high ones, and whether they moved south.
- **Who reads the source.** I know which nights are high. So, each step filed with its time and fingerprint before the next:
  (1) the source's pages for these weeks are kept whole as images, and every night's row and every remark on them is copied
  out, not only the nineteen nights; (2) a fresh copy of the model, at a desk holding only strips of those images, the copy and
  its task, is NOT told what is looked for or that two values are expected, and lists for each night every circumstance of the
  measuring it finds, with "not given" where there is none; it is tried first on a made-up passage whose answer I know; (3) a
  program counts from the reader's list. My own reading is printed beside it. The reader's is the one scored.

## How I will read it (fixed now)

- **H1 holds**: the heaps agree with the two positions of the circle as Piazzi recorded them; a hold with nothing behind it
  comes about 1 time in 40 to 100. I then give the difference between the two positions with its range, and both ways of
  taking it: a zero 2.2 seconds out, entering with opposite signs, beside an offset of 3.8 seconds common to all nights; or one
  position right and the other 4.5 out. Which, a hold cannot tell.
- **H1 fails**: the heaps do not follow the circle's position (I print how many nights lie on the wrong side and how often
  chance gives so few); the step, if it is one, has another cause, and I do not name one.
- **No verdict**: the question stays open, and the page says only what the September print shows.
- **H2 holds**: his later figures carry the bend too. **H2 fails**: he changed them, and I set his later figures against JPL
  and print their bend, with no line. H2 does not bear on the guess.

## What I will not take from it

That a step is the cause because the figures look like one. Anything about Piazzi's care as an observer: his declinations
scatter by about a second within each heap.

## What the four readers changed

All three readers and the checker: H1 could be won on any circumstance a source happened to give (now the circle's position
alone); nights left out could let a position that never changes hold (now five of six and eleven of thirteen, and three nights
in each position); the reader who does not know the key was blind at the last step only (now whole pages, every night, no word
of what is looked for, a made-up trial first); the search named no titles, words or order (now it does); H2 would have held as
a matter of course on the memoir the journal copied (now a later publication only), and "to the second" had no meaning; the
chances did not say of what; the chance of a hold with nothing behind it was one figure where it is a span. The checker
besides: that the journal's November article is itself an extract of his memoir and is on my disk (now the first source); the
figure of 17 January; the heaps reckoned against the page's own account of a smooth bend; what the two prints' differences
show. One reader: a zero error with opposite signs does not put both heaps north of the truth without a common offset (now
said).
