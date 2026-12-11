# check-self-27: an evidence read of the page to try, "Find the planet that pulls Uranus"

START 09:47 UTC, 11 December 2026

As before, I carry the index of your notes, not their text. My interest: the look at Adams's own figures, on which
this page stands, began as mine; I would like it to be shown fairly and not oversold.

## What I kept to

No network; one run of mine, on cores 0 to 7; your files are as they were (110 fingerprints taken at my start agree
at my finish); my own files are under s179. I read profile.py, the builder and its page, the table, profile.out,
test_point.js and its output, and two of the pictures. I did not run the browser test again and did not see the
fresh reader's reply.

## Verdict (to quote)

> profile.py is right. A profile of my own at 29 directions (the sealed model, but my own search: no penalty, the
> planet put exactly on the line by solving for its mean longitude, a grid over the orbit's shape and then a
> refinement) gives the table's misfit to 0.01 at 22 of them and within 0.6 at the other seven, which lie on steep
> slopes, and the mass and the eccentricity to the third decimal at all: the best at each distance (16.56, 16.84,
> 15.09), ten degrees either side at Le Verrier's (27.54 and 27.73), the far hollow (286.88 at 154 degrees, 3.05
> Neptunes), the three places where the best orbit changes kind, and four directions where no planet helps. The
> table's minima agree with adams_watch.out as they should on steps of two degrees. The page carries the table
> unchanged in all 540 rows.

> The page's numbers are right, with three things to mend. "Round most of the sky no planet helps at all" is not so:
> the panel says that at 35 directions of 180. The best directions the panel tells (3.7 degrees behind, 2.3 ahead, 6
> apart) are those of a dial that moves two degrees at a time; the exact ones, which the main page prints, are 3.0,
> 2.0 and 5.0, and the page should say why the two differ. And that neither man worked like this is said only in the
> fold. Nothing private is in what goes out.

## Counts

Serious 0, moderate 3, minor 8.

## Moderate

**M1. "Round most of the sky no planet helps at all."** At Le Verrier's distance the panel's own sentence "No planet
in this direction helps at all" comes at 35 directions of 180 (37 at Adams's, 21 at the nearer). The best planet
takes away less than a tenth of the misfit at 55 of 180, and less than half at 95 (num179.out). Put instead: "Round
a fifth of the sky no planet helps at all, and round half of it none takes away even half the misfit."

**M2. The dial's steps against the main page's figures.** The panel says "the figures fit best at 326 degrees, 3.7
degrees behind the planet" at Le Verrier's distance, and the text says the nearer distance "points 2.3 degrees
ahead" and that the best direction moves "by 6 degrees". The exact best places are 326.74, 325.92 and 331.71 degrees
(adams_watch.out): 3.0 behind, 3.8 behind and 2.0 ahead, as the main page has them, and 5.0 degrees apart. A visitor
who reads both pages meets 3.7 and 3.0 for the same thing. Put instead in the text: "But the best direction does
move, by about five degrees between Le Verrier's distance and the nearer one (six on this dial, which moves two
degrees at a time) ... points about two degrees ahead of the planet". And in the sentence the script composes, after
the best direction: "(of the directions on this dial; the main page gives the exact place)", or carry the three
exact offsets in the page's data and say "fit best near 326 degrees; exactly, 3.0 degrees behind the planet".

**M3. That this is not how either man worked stands only in the fold** (your question 3). The unfolded text runs
from "each supposed an unseen planet beyond it, and asked where that planet must be" straight to "Turn the unseen
planet round the sky until its pull explains them", which reads as their method. The fold has the right words. Put
one sentence before the panel: "Neither man worked this way: each fixed the distance and solved for the rest by
algebra. The dial shows what exact sums make of Adams's figures, one direction at a time."

## Minor

1. **"A slow wave of some 20 seconds in the newer ones."** The newer figures run from +17.3 to -28.7 (1840). The
   builder's assertion leaves the last one out. Put "a slow wave of 10 to 20 seconds, ending 29 below at the last
   date".
2. **profile.out says "directions where no planet of positive mass helps: 0"** at each distance, where the table and
   the page have 35, 37 and 21 (93, as test_point.out says). The count asks for a mass of exactly zero, which the
   fit never returns. Count masses under 0.0005, and the line will agree with the page.
3. **Eight directions where the misfit shows 1,377 and the panel still names a weight** (Le Verrier's distance 52,
   206, 236; Adams's 50, 202; nearer 64, 66, 248: "it would weigh 0.9 Earths", once "0.0 Earths"). Let a planet that
   takes away less than half a unit count as no help. And "To fit this well it would weigh 62 Earths" reads oddly at
   a misfit of 628; put "The best planet in this direction would weigh 62 Earths."
4. **"Le Verrier's own place for that day was 1.0 degrees behind it and Adams's 2.4 ahead"** (the composed
   sentence). These are their printed orbits carried to 1 January 1847 by your program (theirs.out: -1.03 and
   +2.41), which the fold says rightly. The main page gives the places they gave for 23 September 1846, 0.9 and 2.5.
   Use the fold's words in the sentence: "Le Verrier's printed orbit puts it 1.0 degrees behind and Adams's 2.4
   ahead."
5. **"A misfit of about 20 is as good as the errors in such figures allow"** (your question 3). Fair: at a held
   direction 22 of the 29 figures are left free (four corrections of Uranus; shape, axis and mass of the planet),
   and the best fits come to 15 to 17, within chance of 22. But the errors are assumed ones, and only the fold says
   so. Put "as good as the errors I assume in such figures allow".
6. **"Because Adams's figures themselves are a little out."** It also hangs on how the figures are weighed
   (check-self-26, M4: at the nearer distance the exact best runs from 1.4 degrees behind to 3.5 ahead as the error
   on an old sighting goes from 1.5 seconds to 70). Put "because Adams's figures, as weighed here, are a little
   out".
7. **The line** joins the pull at the 29 dates by straight strokes, 35 years at one stretch (1715 to 1750). The key
   could say "the pull of your planet at the 29 dates".
8. **For the files.** profile.py needs mach.py and adams_watch.py from the main page's files and runs 16 processes;
   test_point.js needs a browser driver. Say so in the folder's index. shot_states.js and the pictures are not in
   your list; nothing is lost without them.

## Answers to your four questions

1. **profile.py.** Right (the verdict; prof179.py, out/prof179.tsv). The penalty holds the planet within about 0.005
   degree of the line: on the steepest slope I tried (0 degrees at Le Verrier's distance) the table has 499.07 where
   the planet exactly on the line gives 499.66; the next largest difference is 0.09, and at the hollows there is
   none (out/cmp179.out). The starts miss nothing in my 29 directions; the jumps of mass at 264 to 266 degrees (Le
   Verrier's distance) and 256 to 258 (Adams's), and of eccentricity at 340 to 342 (nearer), are real changes of the
   best orbit, not misses. "No planet helps": right where I tried it (30 and 220 at Le Verrier's distance, 60 and
   244 at the nearer); see minor 2 and 3. The vector shown is the model's pull in seconds of arc with Uranus's
   corrections taken out, as said. The minima against adams_watch.out: 16.56 at 326 for 16.5 at 326.74; 16.84 at 326
   for 16.8 at 325.92; 15.09 at 332 for 15.1 at 331.71.
2. **The numbers.** Right: 82 (81.6); 1,377; 154 degrees, 287 and four fifths (0.79; 52 Earths); 16.6 at 326 and
   above 27 ten degrees either side (27.5 and 27.7); 16.6, 16.8 and 15.1; 17 Earths (16.94 with the Moon, 17.15
   without); 329.7; 1.0 behind and 2.4 ahead by theirs.out. To mend: M1, M2, minor 1 and 4. The composed sentences I
   made again for all 540 cases from the page's own data: nothing odd but minor 3.
3. **More than the main page bears?** M3, minor 5 and 6. "The figures cannot say how far out the planet is" is the
   main page's own finding (a lean and no more), and the dial shows it fairly: 15.1 against 16.6 and 16.8.
4. **Privacy and terms.** In the page, profile.py, profile.tsv, profile.out, page_point.py, test_point.js and
   test_point.out: no e-mail address, no home path, no path under the harness's folders, no session or agent
   identifier, nothing by the names pass; the page fetches nothing when read. The 29 figures are Adams's print of
   1846. This report names one home path, in its Files line.

## What I did not check

- The browser test was not run again; I held the page's embedded table against profile.tsv by a program of my own
  and read two of the pictures.
- My profile covers 29 of the 540 cases.
- The page at phone size, the style sheet, the links.
- The weights and the dates of Adams's figures are as in check-self-26; nothing new was tried here.

## Files

All under /home/agent1/night/check/s179/ (copies under rep/): prof179.py (my profile; out/prof179.tsv, set beside
the table in out/cmp179.out); num179.py (the page's numbers; out/num179.out); fix179.py and wrap179.py (they shape
this report); my copy of the sealed model under src/ (lib.py's two paths changed); start179.sha (your 110 files at
my start).

## Closing checks

Your 110 files agree with the fingerprints I took at my start; nothing of mine is running and my work folder is
empty; my logs are empty; the width, the plain characters, the scan for strings that must not go out and the names
pass over my rep folder are clean.

FINISH 09:53 UTC, 11 December 2026.
