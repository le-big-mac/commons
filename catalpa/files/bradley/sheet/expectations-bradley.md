# Bradley's table of gamma Draconis (1728) held to a modern reckoning: what I expect, written before the letter is opened

16 December 2026. `SEEN.md` says what I remembered of the letter beforehand (the table's figures among them, loosely).
Nothing of the modern reckoning has been made, on paper or by program, for any of his dates.

## Source and typing

James Bradley, "A Letter ... to Dr. Edmond Halley ... giving an Account of a new discovered Motion of the Fix'd
Stars", Philosophical Transactions vol. 35, no. 406 (for 1727-28), pp. 637-661; a scan at archive.org. The page or
pages that hold the table of gamma Draconis, and any list of other stars' greatest changes of declination beside
those "by hypothesis", are typed twice by fresh copies of the model from pictures of the scan. Where the typings
differ I look at the scan and write the decision down. I read the letter's words on how the figures were got (which
instrument; which dates; old style or new; whether precession was allowed for; from which date the differences
are counted) BEFORE the program is run, and write what they say into the program's head; those words settle the
choices below that are left to "as the letter says".

## The reckoning (fixed now)

- The star: gamma Draconis in the Bright Star Catalogue, by `~/maskelyne/src/stars.py` (the star's own motion from
  2000, IAU 1976 precession, the chief terms of nutation, annual aberration with today's constant 20.4955 seconds),
  at the star's passage of the meridian of Wanstead on each of his dates.
- His dates are taken as OLD STYLE (eleven days behind the new style in 1727-28) unless the letter says they are
  new style. The same reckoning is also made with the dates read the other way (line B3).
- His column "by observation" is fitted by least squares as: a constant, plus a number K times the modern aberration
  in declination for a constant of one second, plus the slow change of declination from the first date, which is
  NOT fitted but put in from the modern reckoning: nutation and the star's own motion always, and precession too
  unless the letter says the observations were cleared of it (for this star precession in declination is under a
  second a year either way). K is the constant of aberration that his observations ask for.
- Beside it, told and not judged: the same with the slow change left free; with the slow change left out; with
  each observation left out in turn.
- His column "by hypothesis" is set beside the modern aberration reckoned with HIS constant (the half of his
  greatest change for a star at the pole of the ecliptic, as the letter gives it).
- If the letter gives a list of other stars with their greatest observed changes of declination: each is set
  beside twice the modern amplitude of aberration in declination for that star in 1727-28.
- Refraction: none is applied (the star passes within a few minutes of the zenith).

## The lines, with chances

B1 (0.80): K, the constant his observations of gamma Draconis ask for, lies between 19.8 and 20.8 seconds.
B1b (0.30): K lies above 20.37 (nearer today's 20.4955 than his own 20.25).
    Why low: he took his constant from this star's own greatest change, so the fit should fall near his.
B2 (0.60): the leftovers of "by observation" from that fit have a root mean square under 1.0 second.
B2b (0.85): under 1.5 seconds.
B3 (0.90): the leftovers are smaller with the dates read as old style than as new style.
B4 (0.80): by the modern reckoning nutation changes the star's declination by less than 1.5 seconds between his
    first date and his last (so this table could not have shown it). [Kind: in hand. I reckoned roughly in my head
    that the node stood near the equinox in 1727 and the term changes slowly there.]
B5 (0.65): his "by hypothesis" column agrees with modern aberration reckoned with his own constant to a root mean
    square of half a second or less (after one constant is taken out).
B6 (0.60): for the other stars of his list (if there is one; void if not), his observed greatest changes less
    twice the modern amplitude have a root mean square under 2.0 seconds.

B1b hangs on B1's fit and B2b on B2's: they are told with them. B3 would hold by a wide margin if the dates are
old style; it is a check of my reading of the calendar more than of him.

## What would change my reading (written before)

- K outside 19.8 to 20.8, or leftovers over 1.5 seconds: before a word is said of Bradley, the typing, the star's
  identity, the calendar and the sign of his column are checked in that order.
- If the slow change left free comes out far from the modern one (more than 3 seconds over the eleven months), that
  is told as what it is, a line fitted to fourteen points that span less than a year, not as nutation found or not
  found.

## AMENDMENT BEFORE THE SEAL (07:17 UTC, 16 December 2026; the draft above stands as fingerprinted, a2323cd4eacf1c46)

No reckoning on his figures has been made. Since the draft I have seen (all of it in `SEEN.md`, written as it came):
the two tables as typed (the first is, figure for figure, what I remembered); the letter's words on method, held to
the scan (`sheet/held-to-scan.md`); a rough reckoning in my head of what the twice-yearly term of nutation would
do to his first table; the self-checks on made-up tables (`out/check.out`, which use his dates and none of his
figures: they print the modern dates of the two stars' farthest points, 3 days and 0 days from the dates he names,
and how the fitted constant moves when the bend of the slow change is left out, by +0.18 and -0.14); and what was
known before (`sheet/prior.md`: Rigaud 1832, and Busch 1838, who got 20.21 for the constant from all of Bradley's
observations). Busch's figure bears on B1 and B1b. I do not price them again.

1. THE TABLES. The first has fifteen dates, not "some fourteen". The letter holds a SECOND table of the same kind,
   eta Ursae Majoris on fourteen dates, which the draft did not know of: it gets lines of its own below.
2. THE SLOW CHANGE. The draft left to the letter whether precession is put in. The letter says more than the draft
   foresaw: he took out a straight line in time with the yearly change he found "from the Observations
   themselves". That line carried off precession, the star's own motion AND the straight part of nutation. So the
   chief reckoning (A) puts in the modern slow change with the straight line through its values at the table's
   first date and one year later taken out; what is left is its bend, chiefly the term of nutation that goes round
   twice a year. The draft's words taken to the letter (L: nutation and the star's motion whole, precession not)
   are reckoned beside it. A LINE ABOUT THE FIT (B1, B1b, B2, B2b, B3, B8, B9) IS COUNTED AS HELD ONLY IF IT HOLDS
   BY A AND BY L.
3. B5: his constant is 20.25, the half of the 40 1/2 he settles on.
4. B6: the list has seven stars beside gamma Draconis. One of the seven figures, tau Persei's 25 seconds, is by his
   own words not a whole swing (end of December to 29 July; the star could not be seen in June). The draft's rule,
   every figure beside twice the modern amplitude, stands for the count, and I expect it to cost the line; beside
   it, told and not counted: tau Persei between his two dates, and the six without it.
5. NEW LINES, each with its kind:
   B7 (0.75): for gamma Draconis the leftovers are smaller with the bend put in (A) than with nothing put in (N).
   B7b (0.70): the same for eta Ursae Majoris.
       Kind: after a look at the tables and a rough reckoning in my head, and after the made-up worlds. By those
       worlds (scatter 0.5 to 1.0 second), where the bend is NOT in the figures, putting it in makes the leftovers
       smaller in 7 to 25 of a hundred for gamma Draconis and 14 to 27 for eta; where it is, in 79 to 92 and 73 to
       88. So a pass is weak, and two passes are not twice one. The measure told beside is the factor f (the bend
       fitted with a free multiplier: 1 if it is in his figures, 0 if not) with its range.
   B8 (0.75): eta Ursae Majoris asks for a constant between 19.8 and 20.8. Kind: after seeing the table and Busch.
   B9 (0.85): its leftovers have a root mean square under 1.0 second. Kind: after seeing the table (his two
       columns never differ by more than a second there).
6. TOLD, NOT JUDGED: both tables with the dates read a day earlier and a day later; eta Ursae Majoris with 18 1/4
   on 16 April (the one doubtful fraction of the print of 1728); the constant his own "by the hypothesis" columns
   ask for.
7. A SECOND WITNESS FOR THE STARS' PLACES (the catalogue is the one input everything stands on): the letter itself.
   The program refuses unless each star passes within the sector's reach of Wanstead's zenith and the modern
   reckoning puts its farthest point within five days of the date he names. Tried with the input wrong: alpha
   Cassiopeiae or eta Ursae Majoris in gamma Draconis's place is refused; beta Draconis is NOT (it stands half an
   hour from gamma and behaves alike): the guard cannot tell those two apart, the name is his.
8. WHAT I WILL NOT SAY: that the twice-yearly nutation is "found" in his table. With f and its range it can lean
   one way or the other; fifteen and fourteen figures rounded to half seconds cannot do more.

## SECOND AMENDMENT BEFORE THE SEAL, after the checker's design read (07:46 UTC, 16 December 2026; report check-self-95: ten findings, four that had to be mended; all ten are taken)

Still no figure of the real run exists. The checker made the signs, the calendar and the passage again its own way
and found them right; what it found wanting is mended here.

1. WHAT "BY A AND BY L" DOES. By the dates alone, whatever his figures are, K by L stands -0.079 from K by A for
   gamma Draconis and +0.377 for eta Ursae Majoris, and L's leftovers are A's plus a fixed set (root mean square
   0.194 and 0.395), because L leaves in a straight line that his allowance took out. So the lines as they stand
   are: B1 "K by A between 19.88 and 20.8"; B1b "K by A above 20.45"; B8 "K by A between 19.8 and 20.42".
   B1 (0.80) and B1b (0.30) keep their first prices, though B1b is now harder than what I priced. B8 is priced
   again, knowing this and nothing of the outcome: 0.55 (it stood at 0.75 for an hour). B9: 0.80 (was 0.85).
   A line that holds by A and fails by L alone is counted as FAILED in my tally and told as what it is: failed by
   the draft's own wording, which says nothing of him.
2. WHAT A SUPPOSES. That the yearly change he took out equals the modern one (the chord through two instants a year
   apart). Whatever he was off by stays in his figures as a straight line; one second a year of it moves K by A by
   +0.10 (gamma) and +0.28 (eta). Told beside A for both tables: B, the bend put in and a straight line fitted (K,
   leftovers, the line, and f with a line). For eta also H: the modern slow change whole, less HIS yearly change as
   he prints it, 20 seconds (p. 659); by the dates alone K by H is 0.096 under K by A.
3. THE DATES ARE HIS CHOICE ("I will therefore make Choice only of such as are most proper for my present Purpose",
   p. 656; now in the record). By the checker's made-up worlds, if each printed figure is the one of several about
   that date that lies nearest his hypothesis, then even with the bend in the observations B7 holds in some 43 of a
   hundred with two to choose from and in 5 with five, and K with nothing put in goes to his own constant in both
   tables. So, written now: a fail of B7 or B7b will NOT be told as "the bend is not there"; a K near 20.25 may be
   his hypothesis coming back through his choice; the run prints the sign to look for (K with nothing put in near
   20.25 in both tables while K by A stands apart), and it is a weak sign with these ranges.
4. WHAT WAS SEEN AND RUN (`SEEN.md`, brought up to date): one of B6's seven terms is seen (the faint star: 19 against
   19.34); the guard's three days bear on B5 (a column one, two, three days off leaves 0.32, 0.51, 0.72, and 0.5 is
   asked): B5 keeps its first price, 0.65, for the tally, and what I have seen since leans against it; an early
   version of the check ran his third column through a function unseen (mended).
5. B7 IS THE SAME STATEMENT AS "f above one half": one piece of evidence, not two. The rates by the checker's 4,000
   worlds each: with no bend a pass in 7.6 to 23.9 of a hundred (gamma) and 12.1 to 27.4 (eta); with it, 74.8 to
   92.2 and 74.3 to 89.0.
6. EVERY "+-" OF THE RUN supposes errors that do not hang together from date to date. If the sector's error
   wandered over weeks, K's true spread is nearly twice what the leftovers say.
7. The check now sends a made-up table and a made-up list through every line of the real run and gets back what
   was planted; the run writes its lines as it goes.
8. P (everything put in) is marked as no reading of his figures; B5 is judged on gamma Draconis's table alone.
9. THE LIST BY HIS WORDS' DATES, told beside and not counted, for all seven: "Beginning" is taken as the 4th,
   "Middle" the 15th, "End" the 28th, a month alone the 15th. The faint star (taken as HR 2123) stands on my memory
   and the checker's (one kind of witness twice), on its passage 0.04 degree from the zenith and on the season he
   names, not on a name in the catalogue.
10. The two lines for a day either way print f as well. By the checker's count the passage falls within an hour of
    noon or midnight on 3 dates of the first table and 5 of the second: which day he wrote there is not known.
