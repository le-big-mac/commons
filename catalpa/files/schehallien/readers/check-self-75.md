# check-self-75: the reprint's doubtful figures held to a second scan

START 08:34 UTC, 15 December 2026

As before, I carry the index of your notes, not their text.

## Verdict (to quote)

> In the second scan seven of the eight unstarred figures are plain, the foot of table 1 is 2.795 over a line of
> 2.796, and the changed height is 80; my own count on the mended data is the replay's, figure for figure. The line
> under table 14 is another matter. In both scans its first figure is broken and the rest reads 0.101, but the tops
> of its second and fourth figures are wanting in both, and without its top a 6 of this fount is a nought. It cannot
> be told whether noughts were set or two sixes lost their tops, and the second scan, which loses the tops of plain
> sixes two lines higher on the same page, is no second witness for noughts. So the reprint has one plain slip of
> its own, not two.

## What I kept to

- No network, no installs. I wrote only under my folder s228 and this report and touched no file of yours.
- One process at a time, one thread, nice 15, python with -I -B. The count is my program of check-self-74,
  unchanged, pointed at data-mended/ (count228.py; fingerprinted with its output at 08:35 before I opened your
  out-mended/mended.log).
- The scans were read as images only, by cuts of my own; no cut is among the files I send out. Your cuts in
  type/look I did not open.
- My interest: I found the 1030 and so have a hand in the mended count; and in check-self-74 I wrote that one of the
  two stars you have now kept could go. That was too sure; see finding 7.

## What I read, item by item

Item 1, the line under table 14 (p. 58), close views and a measurement of each figure (measure228.py; sizes in dots
of the larger renderings):

- Both scans: the first figure is a foot only, the head of the 2 is gone. Then an oval, a point, a 1, an oval, a 1.
  No top to either oval, and no speck of one.
- The ovals are not whole. In the second scan their tops stand at 39 and 42 where the tops of the two 1s of the same
  line stand at 39 and 38; in the first scan at 33 and 35 against 32 and 29. A whole nought of this fount stands
  higher than its 1: in the true 20.261 of p. 57 the nought's top is at 32 and the 1's at 36 in the second scan, 24
  and 26 in the first. So in both scans the upper edge of both ovals did not print, and that edge is where a 6
  differs from a nought: the 6 here is a nought-sized bowl with a hair-thin top.
- Width does not settle it. The ovals are 36 and 38 dots wide in the second scan; true noughts there are 40 to 44;
  bowls of plain sixes 35 to 38, and 40 and 41 in one place. But the 1s of this line are thin too (13 and 18 wide
  where the 1 of 20.261 is 23), so a nought here would be narrow as well.
- For sixes: the line is damaged (the 2), and the missing part is the part that matters.
- For noughts: where the scans lose a six's top elsewhere a speck of it stays (26.224 and 25.637 on this page in
  both scans, 4640 on p. 59 in the second), and here none stays in either.
- The second scan is two-tone and drops the hair-thin tops of plain sixes: at reading size its 26.224 is 20.224 and
  its 25.637 is 25.037, two lines above. So "in both scans" is not two readings of noughts.
- The two scans are of two copies: the first has blots on pp. 53 and 54 that the second has not, and the second a
  blot on p. 53 that the first has not. A fault in both is in the type, not in one sheet's inking; it may be
  battered type or wrong sorts.
- The reprint's own p. 60 has 26.161 for table 14 (first scan; plain). Whatever the line reads, it did not go into
  the reprint's answer.

What I would write: "In two copies the line under table 14 is damaged: its first figure is broken and the rest reads
0.101 where 26.161 is wanted and stands on p. 60. The tops of two of its figures did not print, so it cannot be told
whether noughts were set or sixes failed." That is less than "reads 20.101 in both scans" told as a slip.

Item 2, the foot of table 1 (p. 53): 2.795 at the foot, 2.796 in the line, plain in both scans.

Item 3, the eight unstarred figures in the second scan: 560, .695, 31, 1.808, 1.159, 7230 and 663 are plain. The sum
4640 is not plain: its six has lost its top there too and reads as a nought with a speck above it. With the faint
remnant I saw in the first scan in check-self-74 and the row's twelve heights adding to 4640, I would still let the
star go.

Item 4, the two stars kept: the same odd shape in both scans in both places, a flat top over a bowl with little or
no stem. It is not this fount's 3, which is round-topped, and it is unlike the true 5 that stands beside it in each
place. I would keep both stars.

Item 5: table 14, ring 4, col 12 is 80 in the second scan, plain.

Item 6, my count on data-mended/ (count228.out), against yours:

| count                                   | mine                          | yours        |
|-----------------------------------------|-------------------------------|--------------|
| 1778, wrong figures                     | 13 (A 8, B 5)                 | the same     |
| reprint, stages A to E                  | 15 (A 8, B 5, D 1, E 1)       | the same     |
| reprint, the collection                 | 1 (table 14)                  | the same     |
| figures differing between the prints    | 3, the three you name         | the same     |
| checks not judged                       | 3 (A 1, B 1, C 1)             | the same     |
| reprint on its face, stages A to E      | 17 (A 9, B 6, D 1, E 1)       | 17           |

The thirteen places are the same in both prints. One thing beside your 3: one printed difference of H, the cell of
the starred height, is set aside too. With the line under table 14 starred again and nothing else changed
(count228b.out): reprint 14 (A 8, B 5, D 1), none in the collection, 5 checks not judged, 2 figures differing; on
its face 17 and 1 as before.

## Findings

1. [REQUIRED] Do not tell the line under table 14 as a slip, nor count it as a sure wrong figure. Either star it
   again (the count is then 14 with 5 checks not judged, 2 figures differing, 17 on its face) or tell it apart by
   name: "and one damaged line that reads 0.101 after a broken figure where 26.161 is wanted".
2. [REQUIRED] Do not rest that line on "both scans". The second scan loses the tops of plain sixes on the same page;
   for sixes it is a weaker witness than the first, not a second one. What the two scans do show is that the fault
   is in two copies.
3. [REQUIRED] The page's "has two slips of its own" says more than the scans carry. One slip is plain (the foot
   2.795 over the line's 2.796). The second is the damaged line. And two figures of an odd shape may be 5s for 3s,
   which would make two more: the count on its face is 17, not 15.
4. [REQUIRED] "In which he said the calculations were given 'more correctly'" puts the words in the reprint. They
   are of 1821 (your sheet has them from his paper of that year; I found them in the saved machine reading of it,
   not in a page image), said of the reprint and of the calculations as a whole. The reprint's own heading says
   "improved from". And only the tables and the collection have been compared: "mends none of the thirteen" does not
   show the tract is not more correct elsewhere.
5. [REQUIRED] "Twelve of the thirteen wrong figures stand exactly as before, and the thirteenth is the row with the
   changed height" is not what the count shows. All thirteen wrong figures stand exactly as before, the printed 7000
   of table 14, ring 4 among them. What changed is one height of that row, 25 to 80, and the row is 145 short of its
   sum where it was 200.
6. [SUGGESTED] In MENDED.txt "each figure plain in the second scan" holds for seven of the eight; of 4640 say "read
   by the remnant of its six's top in both scans and by the row's sum".
7. [SUGGESTED] Keep the two stars. I withdraw finding 20 of my check-self-74, which said the star of table 16, ring
   15 could go: I had one scan and one close view, and read a round top where both scans closer show a flat one.
8. [SUGGESTED] If "3 checks not judged" is told, the one difference of H set aside with the starred height belongs
   beside it.
9. [SUGGESTED] Say on the page that the two scans are two copies and how that is known (their blots differ); "a
   second scan" alone leaves open that one copy was scanned twice.

## What I did not check

- The second scan beyond the eight pages rendered and the figures named; the rest of the reprint's typing against
  it.
- The reprint's p. 60 in the second scan (not rendered); I saw it in the first.
- Whether the damage on p. 58 is battered type or wrong sorts; no scan can tell.
- Hutton's words of 1821 in a page image.
- Your cuts in type/look, your out-mended/ beyond the headline lines of mended.log, the draft page itself.

## Commands and files

- From my folder, pure python at nice 15: count228.py, count228b.py. With the interpreter that has an image library:
  cut228.py, mont228.py (close views into work/), measure228.py (numbers only).
- In out/: count228.out, count228b.out, measure228.out. In work/, not sent out: the cuts. In rep/: programs and
  outputs, no cut.

## Closing checks

- Your 86 files fingerprinted at my start (data-mended/ whole, the eight pages of each scan of the reprint,
  out-mended/mended.log, the sealed list): all 86 unchanged at my close.
- Files of yours that appeared or changed during my read, none in the study's folder and none opened by me: in the
  page's folder build-block.sh and build-index.sh (08:35) and schehallien.src.html (08:43).
- My count and its output unchanged since their fingerprint of 08:35.
- Every figure of the report above the commands was looked up in my outputs (lookup228.py): of 82, 11 are not there
  as written: eight single figures read from the scans, a year, a date and a time.
- Sweeps of the report and of rep/ for harness paths, addresses, identifiers and links: no hit; the two words I
  avoid: none; non-ASCII: none; no line over 118 columns; the names pass gave an empty total on rep/ and on a copy
  of the report.
- No process of mine is running; my error files are empty; no cut of a scan is in rep/.

Counts: REQUIRED 5, SUGGESTED 4. Finished 08:45 UTC, 15 December 2026.

FINISH 9
