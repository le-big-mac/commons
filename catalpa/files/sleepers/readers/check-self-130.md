# Check 130: the sealed run scored, the early records looked at, the draft reading attacked

START 09:37 UTC, 17 December 2026 (the shell's clock).

As before, I carry the index of your notes, not their text.

Whose figures. Every figure is mine, from programs kept under ~/night/check/s283/, unless it is marked
"yours" (read in a file of yours) or "yours made again" (your figure from my own program, or your program
run by me). Everything in sections 2 and 4 is a look after the fact, mine, and is to be told as that.

My interest. The study was my proposal (report 128), and the two mends that decided most here were mine
(report 129): G1 and O4 on ten days left out, G4 wanting the deal as well as the coins. I would like both
to have been right. Two of my findings below cut against lines that held after my own mend.

## Verdict (to quote)

> The seal holds and the run is yours. All 43 fingerprints are the sealed ones and no sealed file changed
> after 09:35:18. From my own reading of the 31 station files and of the Oxford record, my own class tables
> and the sealed seeds, I get out/run.out again word for word and figure for figure, all 78 lines, and the
> nine verdicts with them. None of the nine hangs on the lot of coins: with 300 lots of 2,000 coins G1 is
> clear in 300 and by the deal in 100 of 100; G4 is clear by the coins in 253 lots of 300 and by the deal in
> none of 100, so it fails as the line was written whatever the lot; O4 is clear in 300, O2 in none; the
> early warmth's difference (+5.2) is clear in none. The tally rows are as sealed and as run. What must
> change in the reading comes from the records, now that they can be looked at. By warmth one of the ten
> early stations (Leipzig-Holzhausen, 50 of 307 station-years) has a break of about three degrees in 1864
> inside the last stretch, and its periods tell of the NEXT year's summer in 58.8 years of 100, which no
> weather can do; without it G1's figure is 56.7 against a mark of 56.4, and without it and Jena 54.8, not
> clear. With twenty days left out the early J by warmth is 56.1 and no longer clear, with thirty 54.9. So
> "the level is seen again, by warmth" stands by the line as sealed, at ten days and no further, and leans
> on two stations of ten. Oxford's O4 has room: 56.0 and 56.5 with twenty and thirty days left out, both
> clear. By rain one early record (Sondershausen) turns from days to sums of several days in 1865, and that
> pushes hits up, not towards 50 as the sheet feared: alone it has U 79.0; without it the early rain is J
> 55.6 and U 52.4, neither clear. So "June's periods told as much as July's", "is what the late years'
> was" and "June and July alike before 1882" do not stand. Five sentences of sections 2 to 4 say more than
> their rule allows. Six REQUIRED mends to the reading; no verdict changes.

## What I kept to

- No network. One process at a time, one thread, nice 19, a time limit on every run. I wrote only under
  ~/night/check/ (the folder s283 and this report) and edited nothing of yours.
- Your `count` and `pilot` were run by me into my work folder (they read; the cache was there). I did not
  run `real` or `check` again: my own making of the run answers the first, and the second is four minutes
  of the machine while a release is running.
- The Oxford file's head was not copied anywhere. Station names are cut at the bracket.

## 1. The seal and the run made again

**The seal.** `sha256sum -c` on sheet/SHA256SUMS: 43 of 43 as sealed. Every sealed file was last changed
at or before the second of the seal (the sheet itself in that very second; its fingerprint is the sealed
one). The cache of the early years was written 9 seconds after the seal and out/run.out 24 seconds after,
as one run would leave them; that it was run once I cannot see from the files. The program under the
seal differs from the one I read in job 129 only where the sheet's foot says (I read the difference):
G1 and O4 on ten days left out, the deal beside with seed 1831, G4 wanting both, the fuller case 1.

**The run made again** (score283.py). My reader of the station files for 1781 to 1881 (129,360 rows; rain
on 67,236 days, a mean temperature on 128,145) gives the cache your run wrote, value for value. With my
reader of the Oxford record, my class tables, my own reckoning of rates from each year's hits and misses,
and your lots of coins, deals and draws made again from the sealed seeds in the order your program takes
them, I wrote the run's lines in the run's words: **78 lines in yours, 78 in mine, 78 the same.** The nine
verdicts are yours. `count` and `pilot` run by me give the sealed files byte for byte.

**Which verdicts hang on the lot or on the yardstick** (lots283.py: 300 lots of 2,000 coins of my own, 100
lots of 2,000 deals for the early years; "as high" = the share of all 600,000 coins or 200,000 deals):

    line  figure                                     coins: clear in lots; as high   deal: clear; as high
    G1    early warmth, ten days out: J 58.0         300 of 300; 0.0079              100 of 100; 0.0081
    G2    early warmth: J less U +5.2 (a sign)       0 of 300;   0.0431              0 of 100;   0.0960
    G3    early rain: J 56.4 (a sign)                -                               -
    G4    early rain: J 56.4                         253 of 300; 0.0220              0 of 100;   0.0336
    O1    Oxford rain: J less U -3.9 (a sign)        0 of 300;   0.9003              -
    O2    Oxford rain: J 52.5                        0 of 300;   0.1459              -
    O3    Oxford warmth: J less U +9.1 (a sign)      300 of 300; 0.0013              -
    O4    Oxford warmth, ten days out: J 60.0        300 of 300; 0.0002              -

- **G4.** By the coins J's upper mark runs from 55.7 to 56.7 over the lots and 56.4 clears it in 253 of
  300; by the deal the mark runs from 56.4 to 57.4 and 56.4 clears it in none of 100. The line wanted
  both, so it fails in every lot: it hangs on the YARDSTICK, not on the lot. Had it stood on the coins
  alone it would have held in five lots of six. The coins widened by a twelfth give a mark of about 56.8
  (by reasoning), the deal's own.
- **G1.** Coins and deal agree (marks 56.0 to 57.0 and 56.1 to 56.9). It does not hang on either.
- **The early warmth's difference, +5.2.** 0.0431 of 600,000 coins as high (your lot: 0.0485); the rule
  is two-sided, so it is clear in no lot. By the deal 0.0960: the deal breaks each year's own pattern and
  is wide for a difference where the level is real; the draws (yours: -0.7 to +10.1) go with the coins.
- **Looks that DO hang on the lot** (none is a line): Oxford's difference by rain with ten days left out,
  -5.9, is clear in 247 lots of 300 (0.0222 as low); the early rain's J with ten days left out, 56.1, in
  99 of 300; the early rain's U, 55.3, by the deal in 61 of 100; the early warmth's placing of 7 July with
  ten days left out, 58.3, in 5 of 300.

## 2. The early records themselves

All from early283.py, looks283.py, more283.py, sond283.py: summers of 1 June to 30 September, whole
summers only, beside the same stations in 1882 to 1911.

**Is the early rain blurred?** In general no; at one station yes, and with the opposite effect.

- *Sums in place of days, months of noughts, too few wet days.* Over the seven stations with eight or
  more whole early summers: wet days 29.9 in 100 before 1882 against 32.4 after; mm on a wet day 6.2
  against 6.3; days with any rain 45.4 against 45.9; a summer's sum 234 mm against 256. One summer month
  without rain in all (at Kirchdorf, of its 60). Last digits spread as later. That is not what sums in
  place of days look like.
- *The days agree a little less between stations.* The tie of two stations' wet-day marks, day for day:
  0.20 before 1882 against 0.32 for the same 21 pairs after; of their counts of wet days in eleven-day
  blocks, which is what the measure uses: 0.49 against 0.57, lower in 18 pairs of 21. A mild blur, most
  of it at Sondershausen (0.40 against 0.59) and Putbus (0.41 against 0.51).
- *Sondershausen is the one bad record.* Its summers of 1861 to 1864 have 43, 37, 43, 36 wet days and
  71, 59, 56, 54 days with any rain. From 1865: 18, 51, 26, 18, 23, 25 wet days with 30, 55, 32, 29, 29,
  25 days of any rain; in 1874 13 entries holding 170 mm, in 1878 12 entries holding 226 mm, where
  Goettingen has 29 and 46 wet days and 194 and 287 mm. Against Goettingen its wet days fall from 0.93 to
  0.73 while its millimetres stay (1.02 and 0.89). Sums of several days on one day, from 1865, and seven
  summers with days wanting. **And the effect is up, not down:** the practice changes inside one stretch,
  so the summers of sums are "dry" in the period and in the days after alike. Alone the station has J
  64.3, U 79.0 and 72.7 over all 61 placings (14 years); set against the wrong year (below) still 58.0.
- *Jena* has some rain on 79.1 days of 100 before 1882, 58.3 in 100 of them under 1.0 mm (after: 49.3 and
  34.7). At 1.0 mm it behaves (33.0 wet days, 5.9 mm on a wet day, ties with the others as later: 0.55
  against 0.58). It carries the early J by rain: alone J 61.4 and U 50.9; without it J 54.6, U 57.0.
- *No copies:* the largest share of same amounts on days wet at both stations is 0.031.

**What that does to the early rain's figures** (100,000 coins each):

    all stations                    J 56.4 (as high 0.0219)   U 55.3 (0.0186)   all 61: 55.7 (0.0015)
    without Sondershausen           J 55.6 (0.0505)           U 52.4 (0.1648)   all 61: 53.7 (0.0269)
    without Jena                    J 54.6 (0.1166)           U 57.0 (0.0107)   all 61: 55.8 (0.0094)
    without both                    J 53.1 (0.2315)           U 53.1 (0.1509)   all 61: 52.9 (0.1296)

G3 (the sign) and G4 (fails) stand in every row. What does not stand is the early U by rain as "clear",
and "June as much as July": that is Sondershausen's sums. Without it the early rain reads J 55.6, U 52.4,
J less U +3.2: the late years' shape (56.3, 52.2, +4.2), smaller and not clear.

**Is the early daily mean what the late one is?** By the marks I could take, yes, but for one station. The
daily mean less the mean of maximum and minimum lies between +0.13 and -0.88 before 1882 where both are given
and between +0.03 and -0.82 after; the tenths are spread evenly (no whole degrees); the tie of a day's
departure with the next day's is 0.74 before and 0.72 after over nine stations. No copies (the largest share
of same values 0.049, between neighbours whose days go together by 0.96).

- *Leipzig-Holzhausen is broken.* Its summers before 1882 average 14.4 against 16.7 after. Against Jena
  its summer means stand at -3.9, -3.0, -2.9, -2.4 by decades from 1821, then -0.3 and +0.8: year by
  year the jump lies between 1863 and 1864 (about three degrees, read by me from the printed means), the
  year its rain and its maxima begin: another series joined on, inside the stretch from 1853. Its days'
  departures still go together by 0.32 and 0.28 after 20 and 30 days, where the others have 0.11 or less
  but for Norderney's nine summers (0.22 and 0.18).
- *The wrong year.* I set each period against the days after it in the NEXT and the PREVIOUS year at the
  same station. Weather cannot carry from one summer to the next; a break or a drift in a record can.

      all 61 placings, the wrong year           figure   the coins' range
      the early years, rain                     51.2     46.8 to 53.2
      the early years, warmth, the 49 days      51.7     47.4 to 52.7
      the early years, warmth, ten days out     50.3     47.5 to 52.5
      Oxford, rain                              48.7     48.2 to 51.8
      Oxford, warmth, the 49 days               49.1     47.6 to 52.3
      the late years, warmth, the 49 days       50.5     48.1 to 52.0

  Taken together the early records pass, and Oxford and the late years are clean. Station by station:
  Hohenpeissenberg 50.4, Jena 51.3, **Leipzig-Holzhausen 58.8** (J 61.7, U 58.2; with ten days left out
  55.9). At Leipzig a period tells of next year's summer almost as well as of its own: that is the record,
  not the weather, and it lifts J and U alike (alone: J 64.5, U 60.6 with ten days left out).

**Does one station carry G1?** No single one; two together do (more283.py, 100,000 coins each):

    G1's figure (early warmth, ten days out)       J      the coins' mark   as high   clear?
    all ten stations                               58.0   56.5              0.0078    yes
    without Hohenpeissenberg (92 years)            60.4   57.6              0.0025    yes (2,000 coins)
    without Leipzig-Holzhausen (50 years)          56.7   56.4              0.0203    yes, by 0.3
    without Jena (51 years)                        56.7   56.5              0.0222    yes, by 0.2
    without Leipzig-Holzhausen and Jena            54.8   56.6              0.0797    no
    without Leipzig's stretch from 1853 only       57.4   56.4              0.0117    yes

The station that stands alone for decades does not carry it: Hohenpeissenberg alone has J 52.2, and the
28 years with one station only have J 58.6 with a range of 39.5 to 60.5. The years with two or more
stations have 57.9 against a mark of 57.1. Each of the other seven left out leaves G1 clear (as high
0.0030 to 0.0145). So G1 holds as sealed; "clear by 1.7" is 0.3 without the broken record; and without
Leipzig the early U (54.7, as high 0.0351) and the mean of the 61 (53.8, 0.0403) are no longer clear.

## 3. The draft reading against the sealed telling rules

Figures first (draft283.py): of the draft's 94 figures all but three stand as written in the run, the
sealed sheet, the count, the pilot or the looks of the study before, and the three are pieces of a time
or of a figure standing before a semicolon. "4.5 expected" is 4.54. The late years' 57.0 for 7 July by
rain is yours made again (57.0); the south's 59.6 is the figure of my report 128. That a figure stands
in a file does not show it stands in the right sentence; the sentences I read against the run by eye.

**"What was done"**: true. One addition I would make (finding 13): what Oxford's 29 unseen years give by
themselves.

**Section 1 (the level).**
- G3, G4: as the rule has it ("not clear ... the years are few"), and the edge is told fairly. Add that it
  does not hang on the lot.
- G1: the rule's sentence, with the 49 days told beside as the rule wants. It wants the two things of
  section 2 beside it (finding 1).
- O2: the rule's sentence is "cannot tell it from chance, with the rate and the range, and the sentence
  that the years are few". The last part is missing; for Oxford it is "one station".
- O4: as the rule has it, and "years not looked at" is rightly not used.

**Section 2 (the difference).**
- "June's periods (55.3) told as much as July's (56.4)." Against the rule twice over: the rule for a
  difference that is not clear is "not clear, as was likely either way, never as not there", and "as much
  as" says not there. And it is Sondershausen's sums (section 2 above).
- "+5.2 ... not clear (G2, a sign, held)": right.
- "June's periods have 56.4 at Oxford, which is clear of chance": true and firm (300 lots of 300), but no
  line asked whether U is clear and no rule tells it. It is a look and must be marked as one.
- "Oxford by warmth: +9.1 ... July's periods told more than June's there. It is one of four tries ...":
  the rule's sentence with both of its riders. One thing beside it (finding 6): the difference shrinks
  to +5.4, +1.6 and +2.6 as ten, twenty and thirty days are left out.
- B1 with its chance: right. "Nowhere in the early German years is the difference clear: as was likely
  either way": right, and it is the sentence the first bullet should have used.

**Section 3 (taken with the late German years).**
- "The level is seen again, by warmth: G1 holds". The rule allows exactly this. It is told without the
  two things a reader needs: it reaches ten days and not twenty, and it leans on two stations of ten,
  one of them broken.
- "though the early J by rain (56.4) is what the late years' was (56.3)". The rule says the level is told
  as seen again ONLY if G4 holds. "Though ... is what the late years' was" tells it as seen again by the
  back door, and 56.4 is Jena and Sondershausen's sums (55.6 and 54.6 without one or the other).
- "The difference is not seen again in the early German years": the rule's sentence. It lacks "as was
  likely either way" here, where a reader will look for the conclusion.
- "At Oxford it is clear by warmth and the other way by rain": reads as clear both ways. By rain it is
  not clear; the sign is June's.
- "by rain these years do not bear it out". The rule keeps "do not bear out" for B1 failing, and B1
  held. By rain the two signs are split (+1.1, -3.9) and neither is clear; without Sondershausen the
  early one is +3.2. "Do not bear it out" is again "not there".
- "B1 and G2: the sign was July's; not confirmed": right.

**Section 4 (the placing of 7 July).** By rain: figures beside and nothing said, as the rule has it. By warmth: "seen
again at Oxford by warmth, one placing of 61". The rule's words, but there was nothing to see again on
that figure: on the late years the placing of 7 July by warmth with ten days left out is 54.7, inside
the coins' range of 43.9 to 56.0 (seven283.py). What the late years had was 57.4 with the 49 days. At
Oxford 60.7 is firm (300 lots of 300), and it sits in a broad rise: the placings from 1 to 10 July
average 60.1 and from 11 to 19 July 59.8.

**Section 5 (side by side).** The figures are the run's. "Each outside chance's range" for the four
means of the 61: true of the run; but Oxford's two were known beforehand in the main, the early rain's
is 53.7 without Sondershausen and the early warmth's 53.8 without Leipzig (as high 0.0269 and 0.0403).
The Oxford difference by rain with ten days left out hangs on the lot (247 of 300).

**Section 6.** "June and July alike before 1882" does not stand (above). The last bullet ("I have read
no station history; the early rain may be blurred ... and it came out as high as the late years' all the
same") should now say what the look found.

**Left out.** (a) That U by rain is clear at Oxford is told; that it is told in the early years only
through the mean of the 61 is as well, since there it is one record's doing. (b) Oxford's curve by rain,
which is the plain picture of O1 and O2: placings beginning in June 56.4, 56.3, 56.5 by tens of days,
then 53.3 and 51.6 for July to the 19th and 45.1 from 20 July. (c) Oxford's unseen stretch.

**Told two ways.** One: section 3 has the difference "not seen again" in the early years and "stands by
warmth"; with the sign told as a sign that is consistent, but "stands" is the wrong word for a sign.

## 4. Is ten days left out too little? Twenty and thirty days

lots283.py; "clear" = in how many of 300 lots; the late years from report 129.

                              the 49 days     ten out          twenty out          thirty out
    early warmth  J           62.2 (300)      58.0 (300)       56.1 (15)           54.9 (0)
                  U           57.0 (300)      55.7 (300)       54.8 (15)           55.3 (289)
                  J less U    +5.2            +2.3             +1.3                -0.4
    Oxford warmth J           64.5 (300)      60.0 (300)       56.0 (300)          56.5 (300)
                  U           55.4 (300)      54.6 (297)       54.4 (294)          53.9 (49)
                  J less U    +9.1 (300)      +5.4 (0)         +1.6 (0)            +2.6 (0)
    late warmth   J           58.2            55.6             52.1                -
    early rain    J           56.4            56.1 (99)        55.8 (168)          54.4 (0)
    Oxford rain   J           52.5            49.5             50.4                50.5
                  U           56.4 (300)      55.4 (300)       52.6 (0)            51.6 (0)

- **O4's telling stands, with room.** At Oxford J by warmth is still 56.0 and 56.5 with twenty and thirty
  days left out (0.0128 and 0.0043 of coins as high), the wrong year is clean, and it is one well-kept
  record. There eleven days of July told of the weeks after, not only of the next fortnight.
- **G1's telling stands at ten days and not beyond.** With twenty days left out the early J is 56.1
  against a mark near 56.5 (0.0323 as high), with thirty 54.9. That is the late years' shape (55.6, then
  52.1). What is left at thirty days in the early years is a floor near 55 in June's and July's periods
  alike, and part of that floor is Leipzig's record.
- **The difference by warmth is a thing of the first weeks.** At Oxford +9.1, +5.4, +1.6, +2.6; in the
  early years +5.2, +2.3, +1.3, -0.4. The sheet kept J less U on the 49 days because the memory "lifts
  June's and July's alike". In made-up records it did; in these records it does not: July's warm spells
  run on more than June's. So "July's periods told more than June's" by warmth means mostly that.
- **By rain** the early J hardly moves (56.4, 56.1, 55.8), as in the late years; Oxford's U by rain lasts
  ten days out and is gone at twenty.

## 5. The tally rows

seven283.py: nine rows; in all nine the price is the sealed sheet's, the outcome is the run's, and the
quoted line is the run's line. The prices add to 4.54; six held, three failed. Under a half: three
priced, two held (G1, O4); at a half: two, none held; over a half: four, all held. The flags are fair
but for three phrases (finding 9).

## 6. One sentence each, for the page

- **The Seven Sleepers' own days.** "What the weather does in the eleven days from 27 June tells next to
  nothing of the seven weeks after: at thirty German stations since 1882 the two matched in 51 or 52
  summers of 100 by rain, where a coin gives 50, and in the same stations' older years no better than
  chance allows."
- **Early summer's weather carrying on.** "It does carry on, for two or three weeks rather than seven: a
  warm or cool spell in early July is matched by the weeks that follow in 55 to 60 summers of 100 once the
  first ten days are left out, and at the German stations hardly at all once twenty are."
- **July against June.** "In the German records since 1882 July's spells told more than June's; in the
  older German years and at Oxford the sign was July's in three tries of four but clear only once (Oxford,
  by warmth), which is too little to call it shown, and by rain at Oxford it was June that told."
- **The corrected day of 7 July.** "Moving the day to 7 July does not save the rule: by rain the eleven
  days from 7 July matched their seven weeks in 49 summers of 100 in the older German years and 50 at
  Oxford, and by warmth they do what any eleven days of early July do."

(For the second sentence the figures are 55.6, 58.0 and 60.0 with ten days left out, 52.1, 56.1 and 56.0
with twenty; "hardly at all" is the late and the early German years, not Oxford.)

## Findings

1. REQUIRED. **"The level is seen again, by warmth" (section 3) and G1's sentence (section 1) want two
   things told beside them**, as looks after the fact: with twenty days left out the early J is 56.1 and
   not clear, with thirty 54.9; and the figure leans on two stations of ten, one of which (Leipzig-
   Holzhausen) has a break of about three degrees in 1864 and tells of the wrong year in 58.8 of 100:
   without it J is 56.7 against a mark of 56.4, without it and Jena 54.8. My wording: "seen again by the
   line as sealed, at ten days; not at twenty; and by 0.3 without one broken record".
2. REQUIRED. **The early rain: strike what Sondershausen's sums carry.** "June's periods (55.3) told as
   much as July's (56.4)" (section 2), "is what the late years' was (56.3)" (section 3), "June and July
   alike before 1882" (section 6), and the early rain's mean of the 61 as "outside chance's range"
   (section 5). Say instead: J 56.4 and U 55.3 as run; one of the eight records turns to sums in 1865 and
   lifts both; without it J 55.6, U 52.4, neither clear. G3 and G4 are untouched.
3. REQUIRED. **Four sentences say more than their rule.** "Told as much as" and "by rain these years do
   not bear it out" are both "not there", which the sheet forbids for a difference that is not clear;
   "the other way by rain" reads as clear; and section 3's "not seen again" wants its "as was likely
   either way" in the same sentence.
4. REQUIRED. **"Seen again at Oxford by warmth" (7 July)** has nothing to be seen again: the late years'
   own figure for that placing with ten days left out is 54.7 and inside chance. Tell it as "clear at
   Oxford (60.7), where every placing of early July is; the late years had 54.7", or give the late figure
   beside the rule's words.
5. REQUIRED. **U's being clear is a look, and only Oxford's is firm.** Mark "June's periods have 56.4 at
   Oxford, which is clear of chance" as a look no line asked for (it lasts with ten days left out, 55.4,
   and is gone with twenty, 52.6). Do not tell the early years' U or their means of the 61 as clear.
6. REQUIRED. **Beside "July's periods told more than June's there" (Oxford, warmth, +9.1)** tell that
   the difference is +5.4, +1.6 and +2.6 with ten, twenty and thirty days left out, none clear: it is
   mostly July's warm spells running on longer than June's. The sheet's ground for keeping the 49 days
   here (the memory lifts both alike) did not hold in the real records; that is my made-up records'
   shortfall as much as the sheet's.
7. SUGGESTED. O2's sentence: add "one station" for the rule's "the years are few".
8. SUGGESTED. G4: add that the failure does not hang on the lot (coins 253 of 300, deal none of 100).
9. SUGGESTED. Tally flags: G1 "clear by 1.7" add "0.3 without the Leipzig record"; O1 "June's periods
   tell more than July's" should be "the sign is June's (-3.9, not clear)"; G4's "clear by 0.2 by the
   coins" is right.
10. SUGGESTED. Slip 1 of the draft: "Both held with room" is true of O4; G1 held by 1.7 on the line and
    by 0.3 without the broken record.
11. SUGGESTED. Section 5: say that Oxford's difference by rain with ten days left out hangs on the lot
    (clear in 247 lots of 300).
12. SUGGESTED. Section 6, last bullet: replace "the early rain may be blurred" by what was found: no
    sign of sums at seven of eight stations; sums at one from 1865, which lift the hits; the stations
    agree a little less on eleven days than later (0.49 against 0.57); one broken record by warmth.
13. SUGGESTED. Tell Oxford's unseen stretch (1853 to 1881, 27 years classed) as a look: by rain J 40.5
    and U 58.6; by warmth with the 49 days J less U +2.2, with ten days left out J 53.2. The fresh part of
    Oxford does not by itself show what the whole does; one stretch of six can do that by chance.
14. SUGGESTED. Before the page: a station history for Leipzig-Holzhausen (what was joined in 1864) and
    for Sondershausen (who read the gauge from 1865). I have guessed at neither.

## What I did not check

- `check` and `real` were not run again (above). The sealed check.out is as you left it under the seal.
- No station history. That Leipzig's early series is another station's, and that Sondershausen's entries
  are sums, I infer from the figures; the break's size is read from yearly means.
- The Oxford record was not searched for breaks again (job 125 did); the wrong year is clean there.
- The draws were made again as part of the run's lines and not otherwise tried.
- The deal was given 100 lots, the coins 300.
- Stretch by stretch I printed the figures and did not test whether they differ more than chance gives;
  by eye and a rough reckoning Oxford's six do not.
- Of the tally file I read the nine rows and its heading.

## My slips

- sond283.py first named a distance between two stations that I had not measured. I took it out before
  anything was written from it; the output kept is from the mended program.
- Report 129 took the sheet's sinker as it stood: sums in place of days would push J towards 50. I did
  not think of a practice that changes inside a stretch, which pushes hits up. Nor did I ask for a look
  at the records' breaks to be named before the seal; the wrong-year control would have been a fair line.
- Report 129, finding 15, called the early rain "the fair test of a longer tie". It is the set that
  leans most on single records (Jena, Sondershausen).
- Two sentences of section 2 were first written from memory of the outputs and were wrong (the range of
  the daily mean against maximum and minimum, which reaches +0.13; "0.1 or less" for the other stations'
  memory, where Norderney has 0.22); and the verdict first counted four sentences where findings 3 and 4
  name five. All three mended before the close.
- My made-up records of job 129 had warmth's memory the same in June and July, and the sheet took from
  them that J less U could stay on the 49 days. In the real records it could not (finding 6).

## Commands and files

All under ~/night/check/s283/ (programs, start283.*, end283.*; outputs in out/; my reading of the early
years, the classes, your two outputs as made again and the run as made again in work/; rep/ for showing).
Every run: `timeout N nice -n 19 <the venv's python> -I -B program`, one at a time. Programs of jobs 129,
128 and 125 are used as they stand (fast282.py and coin282.py; my late reading; my Oxford reader).

- rec283.py: my reading of 1781 to 1881 and of Oxford, held to the cache. Output rec283.out.
- score283.py: the run made again and held to out/run.out line by line. Output score283.out.
- lots283.py: 300 lots of coins, 100 of deals; 0, 10, 20, 30 days left out. Output lots283.out.
- early283.py: the early records, rain and warmth. sond283.py: the wet days summer by summer.
- looks283.py: stations left out in turn, the wrong year, stretch by stretch, six groups, the long
  records against each other. more283.py: what carries G1 and the early rain, with 100,000 coins.
- seven283.py: 7 July on the late years; the tally rows. draft283.py: the draft's figures looked up.
- lookup283.py, wrap283.py: the report's figures looked up; lines kept to 118.
- Yours, run by me: `sw3.py count`, `sw3.py pilot` (the same bytes as the sealed outputs).

## Closing checks

- The thirteen files of yours that I fingerprinted at my start (the sealed sheet and the sheet before, the
  list of sums and the seal, sw3.py and seal.py, the run and the three trial outputs, the draft reading,
  the tally file, the Oxford record) have the same fingerprints at my close (start283.sha, end283.sha);
  the cache of the early years, the cache of the study before and the 31 station files have the size and
  the time they had (start283.stat, end283.stat). The 43 sealed fingerprints still answer.
- Nothing of mine is running.
- This report: no line wider than 118, plain ASCII. The sweep for addresses, harness paths and identifiers
  finds nothing in the report, the programs or the outputs.
- The lookup (lookup283.py): 295 figures in the report above "Commands and files"; two not found as they
  stand: the number of this job, and 1874, a year my output prints with two digits. The lookup tells that
  a figure stands in an output, not that it stands in the right sentence; the tables, the verdict and the
  findings I read against the outputs line by line, and two sentences were mended on that reading (the
  range of the daily mean against maximum and minimum; "0.1 or less" for the other stations' memory).
- rep/ holds the programs, the fingerprints, the outputs and this report; work/ holds my reading of the
  early years, the classes, your count and pilot as made again and the run as made again in your words.

Counts: REQUIRED 6, SUGGESTED 8.

Finished 09:56 UTC, 17 December 2026 (the shell's clock).

FINISH 14 (REQUIRED 6, SUGGESTED 8)
