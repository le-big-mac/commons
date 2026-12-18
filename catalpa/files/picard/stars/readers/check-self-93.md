# check-self-93: Picard's star and the order of his three stations, made again by my own program; the reading attacked

START 03:57 UTC, 16 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> The signs are the right way round. A star north of the zenith stands at z = declination - latitude; his difference
> is Malvoisine's distance less the northern place's; so it comes out too small if Malvoisine was observed first
> under a rising declination and too large if last. The declination of delta Cassiopeiae did rise that autumn, 0.32
> seconds a day by my own reckoning (aberration 0.27), and "oster" is the sign of a Malvoisine observed last. Made
> again my way: today's differences of latitude are 4311.5 and 4966.9 seconds; the star's rise from 1 September is
> +9.75 to 1 October and +19.05 to 31 October (yours +9.67 and +19.01; my absolute places are 0.7 second under
> yours); the scan has the months, the distances, "ostast" and "diminuee" as you read them. The look holds, and it
> is sharper than the draft makes it: his own remark read as days (18.3 and 27.4 at his 20 seconds a year)
> foretells, with nothing left free, that his differences are +4.5 and +7.3 seconds too large if Malvoisine came
> last and -7.1 and -10.1 if first; today's survey makes them +5.5 and +8.1. Sourdon to Amiens alone, with no
> Malvoisine in it, is foretold +2.7 and found +2.5. Three mends: the figures of the degree are mis-paired (56 goes
> with 33, 62 with 27; 89 together either way); Delambre does comment on the remark, and his comment bears on the
> sign; and his own book has two passages on the order, one each way, that the reading should tell. "Far the
> likelier" may stand as your opinion with what it stands on beside it; his registers would decide.

## What I kept to

- No network. I wrote only in my folder and this report. One process at a time, one thread, low priority. I ran no
  program of yours and did not read arc.py or arc2.py. I had read your draft and arc.out before I wrote my program,
  so my figures are made again, not made blind; the signs I worked by hand first.
- The star's place of 2000 and its yearly motion are from my memory of the catalogues (21.45396 and +60.23528
  degrees; +0.2972 and -0.0495 seconds a year); the precession is by the angles of 1976, the nutation by its two
  chief terms, the aberration from the Sun's true longitude. The places come from today.tsv and from my own network
  of report 89.
- I avoid two words in my files. Quotations are in plain letters, the accents dropped.
- I read the scan in your two cuts and in one cut of mine from your picture of the leaf, kept in my work folder.

## 1. The signs, from the ground up (your item 1)

- The star passes north of the zenith. With the sector's error c, z = declination - latitude + c.
- His difference of latitude is z(Malvoisine) - z(northern place). So it equals the true difference of latitude,
  plus the declination when he was at Malvoisine, less the declination when he was at the northern place.
- If the declination was rising: Malvoisine first makes his difference too SMALL; Malvoisine last makes it too
  LARGE. Your statement is the right way round.
- Was it rising? Precession: +19.2 seconds in the year 1670 by my reckoning (he says about 20). Aberration in
  declination is -20.4955 x [cos L cos e (tan e cos d - sin a sin d) + cos a sin d sin L]; for this star that is
  +0.010 cos L - 0.819 sin L. The Sun's longitude L ran from 159 to 218 degrees, sin L from +0.36 to -0.61: the term
  rises, from -6.05 seconds on 1 September to +10.36 on 31 October. Nutation changes by -0.52 in the sixty days.
  Together +0.32 seconds a day.
- "Oster": a correction to be taken off means his differences were too large by the elapsed time. That is the sign
  of a Malvoisine observed after the others. With the months as printed the correction would be put on.
- Refraction makes each distance read too small, more at Malvoisine (10.26 seconds) than at Sourdon (9.01) or Amiens
  (8.82): leaving it out made his differences 1.3 and 1.4 seconds too small.

## 2. The three places (your item 2)

- Amiens: the spire 49 d 53' 40.46", less 75 of his toises (4.73 seconds): 49 d 53' 35.73". Sourdon: the steeple 49
  d 42' 36.16", and 65 toises (4.10 seconds): 49 d 42' 40.25". Malvoisine: the pavilion by my network laid on C D S
  Z, 48 d 30' 49.93", less 18 toises (1.13 seconds): 48 d 30' 48.80". The three offsets are in the scan as you read
  them: 18, 65, 75.
- Today's differences: 4311.5 and 4966.9 seconds, and 655.5 from Sourdon to Amiens. I get yours.
- How sure is Malvoisine? I placed the pavilion 18 ways: three networks on five choices of landmarks, and three
  times from two marks alone (his printed sides Brie-Malvoisine 12389.5 and Montlhery-Malvoisine 8871.0 from today's
  Brie and Montlhery, which is a crossing of two arcs and not a reaching beyond the marks). Its latitude runs over
  0.59 second in all, and over 0.35 second (11 m) without the three fits that hold Amiens. For the printed order to
  stand, Malvoisine would have to be 12 to 19 seconds out: 357 to 588 m.

## 3. The star (your item 3)

- It is delta Cassiopeiae. His own distance at Malvoisine, with refraction, puts the star at 58 d 30' 04.06"; by my
  reckoning it stood at 58 d 30' 06.42" on 1 September and 58 d 30' 25.46" on 31 October. Its mean declination grows
  19.2 seconds a year where he says about 20. No other star of the figure is within many minutes.
- One figure of his I cannot make: the star came to the meridian "environ 28'. 46"" of time after the pole star, as
  I read the scan; by my reckoning it followed it by 33.3 minutes in right ascension. It does not touch the
  argument. Finding 7.
- Beside yours: 1 September 06.42 (yours 07.17), 1 October 16.17 (16.84), 31 October 25.46 (26.18): mine are 0.7
  second under yours throughout (my mean place is 0.5 under, my aberration 0.3). The rises agree: +9.75 and +19.05
  against +9.67 and +19.01. Only the rises enter.

## 4. The scan (your item 4)

Read by me (out/scan246.out): "En Septembre 1670. A Malvoisine" 9 d 59' 5"; "En Septembre & Oct. A Sourdon" 8. 47.
8.; "En Octobre. A Amiens" 8. 36. 10.; the differences 1 d 11' 57" and 1 d 22' 55"; "demanderoit que l'on ostast 1"
a la premiere des differences, & qu'a proportion la derniere fust diminuee de 1"" and a small fraction, a half as I
read it. On p. 21: "augmente annuellement sa declinaison d'environ 20"". All as you have them.

## 5. The alternatives (your item 5)

- The deflection of the vertical. I have no figure either. In flat country it is a second or two, and what enters is
  its change between the places. The printed order needs 12 to 19 seconds.
- A sector whose error changed when it was set up again. This is the one alternative that can save the months. It
  needs the error to go from -6.9 at Malvoisine to -18.6 at Sourdon and -26.1 at Amiens (mid-month days): -11.7 and
  then -7.5 more. Twelve seconds are a fifth of a millimetre on a limb of ten pieds, not much for an instrument
  carried by road. What stands against it is not its size but that it must copy the star twice, and that his remark
  must have the wrong sign as well.
- Refraction: the sign is as you have it (section 1).
- The offsets: north or south as printed; none could be 12 seconds (357 m) wrong.
- The calendar: new style in France; nothing there.
- "En Septembre & Oct." at Sourdon fits either order: Sourdon is the middle station both ways. By his remark it lies
  9.1 days after Amiens and 18.3 before Malvoisine, about the turn of the month.
- What his book has on the order (the typed pages). Two passages bear on it, one each way, and the draft has
  neither. Finding 3.
  - At Sourdon, "ou il falloit sejourner pour prendre la hauteur du Pole", "la saison estoit deja trop avancee" to
    look for better triangles toward Amiens. That reads more easily if the north came last.
  - He took no angle at Amiens (two angles in each of the last triangles, at Sourdon and at the tree), though he
    stayed at Amiens for the star. That reads more easily if he was at Amiens before those triangles were made:
    Amiens first.
  - The bearing at Sourdon "au mois d'Octobre" fits both.

## 6. The weight (your item 6)

- The look is stronger than the draft tells it, because his remark can be read as a forecast with nothing left free
  (extra246.py, E1). One second and one and a half at his 20 seconds a year are 18.3 and 27.4 days. If Malvoisine
  came last by so many days, the star rose 5.8 and 8.7 seconds meanwhile, and with the refraction he left out his
  differences should be +4.5 and +7.3 too large. Today's survey makes them +5.5 and +8.1. If Malvoisine came first:
  -7.1 and -10.1.
- And one test has no Malvoisine in it: Sourdon to Amiens, between two marks of today. His remark puts 9.1 days
  between them; that foretells +2.7 with Amiens first and -3.1 with Sourdon first; his 658 against today's 655.5 is
  +2.5. Finding 4.
- So three things agree on Malvoisine last: his verb, his two sizes, and today's three differences. Against: the two
  months printed beside Malvoisine and Amiens, and the first of the two passages above. I would write "much the
  likelier" and say on what; "far the likelier" is your opinion to give, if the alternative is told as it is: a
  wrong sign in his remark and a sector that changed by 11.7 and 7.5 seconds. Finding 8.
- What would decide it: his registers with the days. Nothing in hand has them.

## 7. Whose it is (your item 7)

- By a search of the three machine texts for the star and the stations (a search is not a reading): no statement on
  the order of his star observations, no days, no correction of his arc for aberration by date. The editors of 1740
  measured the arc in the sky anew and do not go into his dates; the book of 1744 does not name the star.
- Delambre is not quite silent. After the remark he writes: "Les deux resultats eussent ete moins differens, si l'on
  eut fait les deux corrections ci-dessus mentionnees." That is true of corrections taken off and false of
  corrections put on: his two degrees stand 7.8 toises apart as printed (57065.0 and 57057.3), 3.8 apart with 1 and
  1 1/2 seconds taken off, 11.7 apart with them put on. So Delambre checked the sign against Picard's own two
  results and it held. The draft's "repeats the months and the remark without comment" should change. Finding 2.

## 8. The degree and the old account (your item 8)

- The degree about latitude 49.2: 111213.6 m, 57060.8 toises of 1.949036 m. His two results are 57065.0 and 57057.3.
- The three figures are right but mis-paired. By the dig his toise puts +56.0 on the degree and his line +33.0; by
  Delambre's side +62.3 and +26.8. The two together are +89.1 either way; his arc takes off 92.6. The draft has "56"
  with "33 or 27". Finding 1.
- The sentence about Delambre is fair to what he wrote: he names the three causes and says they "contrebalancerent
  la difference qui venait de sa toise", with no figure and no dates. Of his three, refraction worked with the short
  toise, not against it (his degree would be 17 toises smaller had he applied it), and nutation was -0.52 second in
  sixty days. What balanced the toise and the line was aberration (+8.50 seconds between the mid-months) and the
  precession he knew and left out (+1.58). The draft has the refraction; it could have the nutation. Finding 9.

## Findings

1. [REQUIRED] Item 6 of the draft: pair the figures: 56 and 33 by the dig, 62 and 27 by Delambre's side, 89 together
   either way; the arc 93 the other way.
2. [REQUIRED] Item 5: Delambre does not repeat the remark "without comment". Give his sentence and what it shows:
   his two degrees 7.8 toises apart as printed, 3.8 with the corrections taken off, 11.7 with them put on.
3. [REQUIRED] Under "Open, and against me": the two passages of his own book that bear on the order, one each way
   (the season too far gone at Sourdon; no angle taken at Amiens).
4. [SUGGESTED] Use Sourdon to Amiens by itself: foretold +2.7 or -3.1, found +2.5, with no Malvoisine in it.
5. [SUGGESTED] Tell the remark as a forecast with nothing left free: +4.5 and +7.3 against +5.5 and +8.1; -7.1 and
   -10.1 the other way.
6. [SUGGESTED] "12 seconds ... and 6 more": by the mid-month days it is 11.7 and 7.5.
7. [SUGGESTED] Under "that the star is delta Cas": say that his "environ 28'. 46"" after the pole star is not made
   again (33.3 minutes).
8. [SUGGESTED] The weight: say on what "the likelier" stands and what the alternative needs.
9. [SUGGESTED] Item 7: add that nutation was half a second and that refraction worked the other way.
10. [SUGGESTED] By the way, for the page on his north: the machine text of the book of 1744 (first part, about p.
    45) has the inclination of Sourdon-Amiens "18 51 14 a l'occident". If that is to the meridian of Paris, it is 18
    d 48.4' at Sourdon, where Delambre has 18 d 48.3'. I did not hold it to the scan.

## What I did not check

- The star's place and motion against a catalogue in hand; yours comes from one, and the two agree in the rises.
- The deflection of the vertical: no figure.
- His registers; the book of 1741 that prints them; the reprint's page for the months (you say it has the same).
- The pages of his print between the triangles and the stars, beyond the sentences quoted.
- Your programs line by line.

## Commands and files

In my folder s246 (each run as one process, one thread, low priority, with the isolated interpreter of the plotting
environment):

- star246.py -> out/star246.out (A the star; B the three places; C the signs, the two orders, the left-overs; D the
  degree). It borrows my score242.py for the network and the plane.
- extra246.py -> out/extra246.out (E1 his remark as days; E2 his two degrees with the corrections; E3 the sector's
  change under the printed order; E4 nutation, aberration, mean place; E5 Malvoisine without Amiens; E6 the star by
  his own distance; E7 the inclination in the book of 1744).
- scan246.py -> out/scan246.out: a record of what I read in the scan.
- mkrep246.py, wrap246.py, lookup246.py, close246.py: this report.
- start246.sha, start246.time: the fingerprints of your 33 files at my start.
- Read beside them, as data: your SCOUT.md, held-to-scan.md, arc.out and arc2.out; the machine texts of the print of
  1671, of the volume of 1740, of the book of 1744 and of Delambre's Histoire; the typed pages of the first study.

## Closing checks

- The 33 files of yours that I fingerprinted at my start (SCOUT.md, held-to-scan.md, the two programs and their
  two outputs, the draft reading, the pictures under look/, and today.tsv): all 33 unchanged at my close. 4
  files appeared in the look's folder during my read (a note on what was known before and saved texts); I did not
  open them. Nothing of mine lies in your folders.
- Every figure of this report above the commands was looked up by program (lookup246.py): of 154, three are not
  found as they stand: the year of the precession angles (1976) and two roundings (62 for 62.3, 89 for 89.1).
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII in the report: none; no line over 118 columns; the names pass gave an empty total.
- No process of mine is running; my error files are empty; the cuts of the scan are in work/ only.

Counts: REQUIRED 3, SUGGESTED 7. Finished 04:10 UTC, 16 December 2026.

FINISH 10 (REQUIRED 3, SUGGESTED 7)
