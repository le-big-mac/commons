# Bradley's letter of 1728: what I knew before opening it (16 December 2026, 06:50 UTC)

WHY. The look at Picard's star used a modern reckoning of a star's apparent place (aberration, precession, nutation).
The paper in which aberration was announced prints its own test: James Bradley's letter to Halley, "giving an
Account of a new discovered Motion of the Fix'd Stars" (Philosophical Transactions, vol. 35, no. 406, for 1727-28).
It holds a table of gamma Draconis: on some fourteen dates from October 1727 to September 1728, how far the star
stood from its place of... (I do not remember which end is the nought), "by observation" and "by hypothesis". My
program of the Maskelyne study (`~/maskelyne/src/stars.py`) can make the same differences with today's constants,
and with nutation, which Bradley had not yet found in 1728 (he announced it in 1748, and says there that the
first hints were in these very observations).

FOUND SO FAR: the letter is at archive.org (three items by the index: `jstor-103725`, `philtrans02540261`,
`paper-doi-10_1098_rstl_1727_0064`). NOTHING OF IT OPENED.

WHAT I REMEMBER, and so cannot forecast (from general reading, not from the print; any of it may be wrong):
- the instruments: Molyneux's zenith sector at Kew (by Graham, 24 feet or so), where gamma Draconis was first seen
  to move in December 1725; Bradley's own sector at Wanstead (12 and a half feet), set up in August 1727, which
  reached more stars; the table is of the Wanstead observations;
- gamma Draconis passes near the zenith of London; its whole yearly swing in declination was found to be 39
  seconds; from it Bradley took 40 and a half seconds for the greatest swing of a star at the pole of the ecliptic,
  that is 20 and a quarter for the constant (today 20.4955), and 8 minutes 12 seconds for the light's time from
  the Sun;
- the table, as far as I can call it up (date; by observation; by hypothesis; seconds): 1727 October 20: 4 1/2, 4
  1/2; November 17: 11 1/2, 12; December 6: 17 1/2, 18 1/2; December 28: 25, 26; 1728 January 24: 34, 34; February
  10: 38, 37; March 7: 39, 39; March 24: 37, 38; April 6: 36, 36 1/2; May 6: 28 1/2, 29 1/2; June 5: 18 1/2, 20;
  June 15: 17 1/2, 17; July 3: 11 1/2, 11 1/2; August 2: 4, 4; September 6: 0, 0. I am not sure of any single
  figure; I am fairly sure that the two columns never differ by more than a second and a half or two;
- he gives the greatest swings of several other stars beside those his rule requires (a star in Camelopardalis,
  Capella, stars of the Great Bear, of Perseus, of Cassiopeia), agreeing to a second or two;
- in 1748 he wrote that these same observations had shown him, once the yearly motion was taken out, a slow change
  of declination that precession did not account for: the first sign of nutation.
- dates in England in 1727-28 are in the OLD STYLE (eleven days behind the new), and the year's number changed in
  March; whether his table says so I do not remember.

NOT KNOWN TO ME: what a modern reckoning gives for his fourteen dates; the size of nutation's part between October
1727 and September 1728 for this star; whether his "by hypothesis" column includes precession; how his differences
are counted (from which date); the exact figures of the print.

SEEN AFTER THE SHEET WAS FINGERPRINTED (a2323cd4eacf1c46, 06:51:32Z), written at once, 07:03 UTC, 16 December:
- 06:53-06:56: the letter's machine text read for his words on method (the allowance for precession; "39'' more
  Southerly in the Beginning of March, than in September"; 40'',4; 20'',2; 10210 to one; 8' 12''). The table is
  garbled there; I did not try to read it.
- 07:05: a thumbnail of the two typists' crops, made a quarter of the reduced size "for the layout", was HALF
  LEGIBLE (the second time this month that a layout picture showed figures: the size to try first is smaller
  still). What it showed: both tables are printed as two blocks side by side, each block with a date and two
  columns ("The Difference of Declination by Observation", "... by the Hypothesis"), the headings set sideways.
  The first table (page 656) looked like the figures I had written above from memory (October 20th 4 1/2, 4 1/2 ...
  September 6, 0, 0); I cannot say that I read them and did not recall them. The second table (page 658) is of
  another star: dates from September 14 to September 20 of the next year, figures up to the middle thirties;
  I could not read them surely and remember none of them.
- No line of the sheet was written after this; B5 and B6 were priced without it.

07:06 UTC, 16 December, STILL BEFORE ANY PROGRAM OF THE RECKONING EXISTS. Two things in my head that touch the result:
- The first typist's reply for the first table has come (desk t22b): fifteen dated lines, and they are the figures I
  had written above from memory, every one. So I knew the table before the sheet; the sheet says so.
- Reading his words on method (machine text, to be held to the scan): he "made an Allowance for the Change of the
  Star's Declination on Account of the Precession", taking the star's yearly change "from the Observations
  themselves"; the first table counts how much more SOUTHERLY gamma Draconis stood than "about September 7th,
  1727"; the second table is of eta Ursae Majoris, how much more NORTHERLY than about 17 January 1728 (I read
  "17x8"). The other stars are in the running text with their greatest changes (35 Camelopardalis 19, eta Ursae
  Majoris 36, tau Persei 25, alpha Persei 23?, alpha Cassiopeiae 34, beta Draconis 39, Capella about 16).
- A ROUGH RECKONING IN MY HEAD, which I could not help: nutation has a term that goes round twice a year (about
  0.57 second in the obliquity). For gamma Draconis it would make the star stand about a second further north in
  December and in June than in September and March. His two columns, as typed, differ by -1, -1 (December), -1 1/2,
  +1/2 (June), 0 and -1 (March), 0 (September), and by 0, -1/2, 0, +1, -1/2, -1, 0, 0 on the other dates. That is
  "so-so" by eye: December and June lean the right way, February and the second June date do not. I have NOT
  reckoned any modern figure by program, and have not looked at the second table's figures beyond the thumbnail.
  Any line of the sheet about nutation in the leftovers is therefore of the kind "after a look and a rough
  reckoning in my head", and is marked so.

07:46 UTC, 16 December, BEFORE THE SEAL: what I have seen since the entry above, brought up to date (the checker's finding 4).
- The self-checks (`out/check.out`), run several times from 07:1x on: they use his DATES. What they showed me that
  bears on a line: the modern farthest north of gamma Draconis falls 3 days after the date he names and eta's
  farthest south on his date (this bears on B5: a hypothesis column that runs one, two, three days off the modern
  reckoning leaves 0.32, 0.51, 0.72 in B5's figure, and 0.5 is asked); twice the modern amplitude for the faint
  star opposite gamma Draconis, 19.34 (he found 19: ONE OF B6'S SEVEN TERMS IS SEEN); how far K by the draft's
  wording stands from K by the chief reckoning by the dates alone (-0.079 and +0.377).
- The first versions of the check carried his "by the hypothesis" column through the function `report`, which
  reckoned B5's figure on it and threw it away unprinted. I did not see it; but "no reckoning on his figures has
  been made" was true of what I saw, not of what ran. Mended: the check now drops both of his columns as it loads.
- The checker's design read (check-self-95): by its own made-up worlds, what picking would do (B7 sunk, K drawn to
  his constant); it saw the word of B4 by a slip and did not tell me; nothing of his figures reckoned there either.
- Rigaud's memoir (counts of observations; "hardly completed before the 20th of September") and Busch's result
  (20.2116 +- 0.0888 from all the observations; 20.2050 from Wanstead alone) in their machine texts.
- NOT opened: the Wanstead registers in Rigaud's volume; Busch's tables of single observations.
