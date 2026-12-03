*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Second reading: compare2.py on the 1780 and 1783 editions

Program: `/home/agent2/fairs/second/compare2.py` (A = 1780, B = 1783). Written without
opening anything outside `/home/agent2/fairs/second/`. Work time about 13 minutes.

## Totals line (as printed by the program)

    matched dates 1585: same day 1563, one day later in B 0, one day earlier in B 1, differ otherwise 21

Behind it: part 1 found at lines 592-6074 of A and 461-5575 of B; 1284 entries
recognised in A and 1279 in B; 1024 pairs of entries; 2172 dates kept in A (71 with
an unreadable day) and 2219 in B (47 unreadable); a further 341 dates in A and 321 in
B were set aside because they follow a line that may open an entry I could not name.
So 1585 of the 2101 kept, readable dates of A are matched (three in four), and about
63% of all the dates the program found in A's part 1: the totals describe the entries
whose heads both scans kept legible, not the whole book. 79 of the 1585 rows have
relative_a = 1.

## How it matches (short)

Entries (a line opening with a place name, then a miles bracket or a full stop and a
date) are aligned between the editions in order, by the spelling of the name, helped
by shared dates. Inside a pair of entries, equal dates (month, day, relative or not)
are matched first as a longest common subsequence; a date whose day DIFFERS is paired
only if, between two equal neighbours, both editions have the same number of left-over
dates with the same months and kinds. A dropped or added date therefore leaves its
neighbours unmatched rather than paired with a different fair.

## Rulers I ran (made-up copies of B, in `ruler/`)

- A against itself: 2101 matched, all the same day.
- B with about one date in six deleted (three seeds, 319-333 deletions): one day later
  0, 0, 0; one day earlier 0, 1, 1 (the real row below, when it survived). Deleting
  dates did not manufacture one-day pairs.
- B with a third of its plain dates moved one day later (654 moved): the program
  reported 347 "one day later", 0 "earlier". So it does see a one-day move where one
  is there; it found 347 of the 654 because only matched entries count.

## The one "one day earlier" row

- **Preſton, Jan. 6 -> Jan. 5** (relative_a = 1). A: "Firſt Saturday after Epiphany
  Jan. 6, for horſes chieffy." B: "Firſt Saturday after Epiphany Jan. 5, for horſes
  chiefly." The same fair without doubt. Epiphany is 6 January, so B's 5 is a misread
  digit or a misprint, not a moved fair.

## Ten of the "differ otherwise" rows

1. **St. Leonard's near Bedford, Nov. 1 -> Nov. 17.** A: "St. Leonard's near Bedford.
   Nov. 1, cattle of all ſorts." B: "... Nov. 17, cattle of all ſorts." Right match.
   Misread digit in A (a 7 lost), I judge: St. Leonard's day old style is 17 Nov.
   (from memory, not checked against a source).
2. **HerEFoRD, Oct. 20 -> Oct. 30.** A: "July 1, horned cattle and wool. OK. 20, horned
   cattle, cheeſe, and Welch butter." B: "... OR. 30, horned cattle, cheeſe, and Welch
   butter." Right match. A 2 against a 3: a misread digit in one of them or a real
   change; these two texts cannot say. Undecided.
3. **Ofveftry (Oswestry), May 12 -> May 1.** A: "March 15, May 12, Aug. 15, Wedneſday
   before Michaelmas-day, Dec. 11, ſheep, buorned cattle". B: "March 15, for horned
   cattle, ... May 1, ditto, particularly oxen ; Wednef. before Midſummer-day, ditto;
   Aug. 15, ditto; Wed. before Mich. day, ditto; Dec. 10, ditto". Right match. The
   entry was rewritten in 1783 (a fair added, goods given fair by fair), so a real
   change is plausible; a lost digit is also possible. Undecided.
4. **Tenterden, May 17 -> May 6.** A: "Tenterden (5 5). May 17, for cattle and pedlary.
   F." B: "Tenterden (55). May 6, for cattle and pedlary. F." Right match. Not a usual
   one-digit confusion; real change or misreading, I cannot tell.
5. **Leominſter, May 13 -> May 2.** A: "Feb. 13, Tueſday after Midlent | Sunday, May 13,
   for horned cattle and horſes". B: "Feb. 13, Tueſday after Midlent Sunday, May 2, for
   horned cattle and horſes." Right match. Undecided (misread digit or real change).
6. **Weck St. Mary, Sept. 19 -> Sept. 1.** A: "Sept. 19, Wedneſday three as | before
   Cariſtmas-day". B: "Sept. 1 — three wks before Chriſtmas- ay". Right match; misread
   in B (the 9 and the next word are lost in the scan).
7. **Newnham, June 2 -> June 29.** A: "Newnham. June 2, linen and . oy". B: "Newaham.
   June 29, linen and toys." Right match; misread in A (a damaged line, digit lost).
8. **Congleton, July 1 -> July 13.** A: "May 12, July 5, July 1 N and pedlars ware."
   B: "May 12, July 57 July 13, cattle and pedlars ware." Right match; misread in A.
9. **Thavericn (Thaverton), July 2 -> July 7** (relative_a = 1). A: "Monday after Thomas
   a Becket. July 2, for cattle;" B: "Monday after Thomas à Becket July 7, for cattle,".
   Right match; misread digit in A, I judge (the feast is 7 July, from memory).
10. **Marden, Oct. 19 -> Oct. 10.** A: "Marden, October 19, pedlars ware." B: "Marden.
    October 10, 4. ware." Right match; a 9 against a 0: misread digit, cannot say which.

The other eleven, all the same place with the same words around the date: Knotsford
Nov. 8/3, Leighton Oct. 5/8, Irswici Sept. 25/28, Cheluord July 28/25, Brandon
Nov. 14/11, Oatbampton May 11/14, Oaling bam June 11/17 (look-alike digits; misread,
edition unknown), Saltaſh July 25 / "July 5 cattle", Menbenit "Jane 11" / "June 1,",
Baldeck "December 11" / "December 1,", Teftinivg "May 24" / "May 5 Friday alter Dri"
(a digit lost in one scan).

My tally of the 22 rows whose day differs: wrong matches 0 that I can see; misread
digit 18 (judged, not proved); undecided between misreading and a real change 4
(Oswestry, Tenterden, Leominster, Hereford). I did NOT check any "same day" row by eye.

A likely REAL one-day change that the program does not report: Oswestry, Dec. 11
(1780) against Dec. 10 (1783), in the rewritten entry of row 3. In B the next place
("Powder - Batch. September 27") runs on in the same line, the left-over counts are
unequal, and the program leaves the pair out by its rule.

## Layout that could mislead a program

- Numbers that are not dates: miles in brackets, also with the bracket lost or the
  number split ("Sturbich Fair 655.", "(5 3)", "(17 o)", "(49 49)"); market-day
  letters read as digits ("cattle. 7." for T.); page numbers, running heads and
  catchwords in the middle of entries ("Berk. or ALL THE Fal. 3", "34 Owen's NEW. LisT
  Kent.", "B 2 BRECK--"); "laſts a fortnight", "every 20th year".
- A day read as two numbers ("March 2 5,", "Dec. 1 1,", "Feb. 1 3,") or with letters
  ("zo", "2g", "3o", "i", "I", "q", "g"). The program keeps such a date's place in
  the entry but reports no day for it.
- Months misread: "OR.", "Od.", "Oc.", "OK.", "O&.", "Ott." (Oct.), "Jane" (June),
  "Jaly", "Joly", "Ang.", "Avg."; and months cut ("uly", "ay", "une", "tember"), which
  the program does not read at all.
- Several days on one month ("Aug. 10 and 21", "May 14, 15, Nov. 5, 6"); a date in
  brackets as an alternative ("if a leap year March 6"); a month without a day
  ("Third Tueſday in Jan. O. S.").
- A fixed feast glossed with its date: "Jan. 25 St. Paul", "Martinmas Nov. 11" are
  plain dates, but "Firſt Saturday after Epiphany Jan. 6" and "Thurſday before
  St. Michael, O. S. Oct. 10" are relative, while "Wedneſday after Trinity, Oct. 23"
  is two fairs.
- Entries that run together: where the scan lost a line break or the place name
  begins with a misread or lower-case letter, a place's dates hang on the entry
  before it. An earlier run of mine paired Lingfield "May 12" with Limpsfield "May 22"
  under "Leatherhead" this way, and reported a Thorney date under "Sturbich Fair".
- The same place name in several counties; entries reworded between editions.
- A list of CORRECTIONS stands just before part 1 in the 1780 text ("Page 17, Sept. 29,
  not Oct. 10"; "Sherborne ... firſt Monday after Oct. 10"): dates outside part 1, and
  the body of that edition is by its own word wrong there. The program ignores the list.
- The 1783 text has no legible "MONTHLY LIST" or "JANUARY" heading; part 2 is found
  by its layout (lines "10. Cawſton, Dronfield.").

## What I would distrust in my own program

- **Coverage.** 1585 of roughly 2,100 readable dates. The italic place names are the
  worst-read words in the book; an entry whose name is misread in one edition is lost.
  The losses are not random (damaged pages, Welsh names), so a share computed from
  the matched rows is a share of the legible entries.
- **Two rules were added after I saw wrong pairs in these two files**: the cut at a
  line that looks like an unnamed entry start (it removed the Leatherhead and Sturbich
  rows and about 90 other matches), and the split-digit rule. They are justified by
  the layout, but they were prompted by this pair and are tested on nothing else.
- **The cut only sees line starts.** A place that runs on in the middle of a line is
  not cut; then place_a is the earlier place's name, and a pair across two absorbed
  places is possible if both editions absorb one date of the same month there.
- **Entry alignment** uses thresholds I did not calibrate (name similarity 0.75, or
  0.5 with half the dates shared) and a band about the diagonal (300 entries or a
  quarter of the list). An edition with a long block of added entries could leave the
  band; two neighbouring places with near-equal names, one in each edition, could pair.
- **relative_a** is a rule on the words before the month. I looked at 17 flagged and
  25 unflagged cases in the 1780 text; the flagged were right, several unflagged were
  wrong ("Eaſter" was read as holding "aſter"), I mended that (75 flagged rows became
  79) and did NOT sample again afterwards. Feasts the scan damaged stay wrong
  ("before ot. Matthias Feb 24" is given 0). A date whose flag differs between the
  editions is left unmatched.
- **The end of part 1** in a text with no legible heading rests on counts I chose
  (of forty lines, seven or more begin with a day number, ten or fewer hold a month
  with a figure); it gave line 5575 in the 1783 text, where what is left of the
  heading ("ANU") stands at line 5577. Not tried on any other edition.
- **Later editions**: any other way of writing a date ("10th of October") is not
  read. Nothing here has been run on a third text.

## Departures from the instructions

- month_a and month_b are numbers 1-12 (the instructions did not fix a form).
- The program takes an optional fourth argument, a file for the words around the
  differing rows (`context-1780-1783.txt`); with three arguments it behaves as asked.
- Besides the program, the report and `out-1780-1783.csv`, the folder holds
  `totals-1780-1783.txt`, `context-1780-1783.txt`, `ruler/` (made-up copies of the
  1783 text and their outputs) and a `__pycache__` from my checks.
