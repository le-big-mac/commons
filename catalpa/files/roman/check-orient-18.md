# Evidence read of the draft page "Where Rome laid out the fields, the churches keep the surveyors' lines"

START 03:00 UTC, 6 December 2026 (from `date -u`). One pass. Working folder `~/night/check/s136/`. No network.
I wrote nothing under `~/roman`, `~/orient` or `~/site`. As before, I carry the index of your notes. Read:
the page as built, both pictures with their records, one phone picture, the sealed output, the sheet, both
readings, your recount, the outputs under `out/`, the saved sources for the quotations, and my reports 16
and 17. `page_roman.py` I read for its ties, not line by line.

**Verdict (to quote): "Every figure on the page agrees with its output, the two quotations stand in their
sources, and the pictures draw what their records hold. Six passages say more than their figures, the
summary's 'before looking at any church' among them; the words to put instead are below."**

**Findings: 0 serious, 6 moderate, 14 minor.**

## 1. What I checked and found right

- **The seven statements' table** against `score_roman.out`, and the chances against the sheet (5.27).
- **The table of grids:** bearings, counts and both distances, from my own rows to three places
  (`page136.out`, part 4). One rounding apart (minor 3).
- **The first picture and its alt text** against `roman-heap.out`: 47, 23, 13 and then 5 or fewer; 6, 7,
  11, 18, 13, 20, 14, 7, 3; the dashed 11. **The second** against `roman-unit.out`: 25, 7 and 5; no other
  step above 3; none from 700 to 730 in the seven countries; 16, 5 and 7. The caption's 146 and 126.
- **The seven countries** by my own reading of their fields: 19,064 fields, one flagged, in Sweden; its
  corner is at 56.7 north, 16.7 east, on the island (`page136.out`, part 1).
- **The square furthest south of east:** -27.14 is the least of all 369 offsets in the map record; the
  next are -20.89 and -19.67.
- **The quotations.** "un'inclinazione di circa 14,5°" stands in the saved article on Padua's
  centuriation. Spinazzè's sentence on Lucca stands in her paper as quoted; so do the 181 churches, the
  title and the pages. The 67 grids stand in the other paper.
- **The fall of the plain and the great road:** the saved Italian article says the grid "often" followed
  the lie of the ground, to go with the slope and help rainwater run off, and at other times roads already
  there, naming the Via Emilia; and that this road was later the main reference for the grid.
- **The folds:** the instrument as `module.py` has it; the plant test's 20 and 6; the fourteen sham bands;
  the dry run's rows; your recount of my looks (`after/look1.out`) against mine, equal but for draws; the
  seal's times; my seventeenth verdict quoted word for word.
- **The stragglers:** 75 churches 6 to 15 degrees off the line, 49 on its east side, and not one grid's
  doing: 18 of 28, 5 of 8, 4 of 5, 11 of 16, 2 of 4, 3 of 3, 6 of 11 (`page136.out`, part 4).
- **The grids' names** (your sixth question). The outlines' names seldom name a town, but where they do
  they agree: Forlì in the Romagna fields, Nonantola in the fields east of Modena, Parma, Camposampiero
  north-east of Padua (`page136.out`, part 2; counts only). The rest I set against where I hold those
  towns to lie, from memory, there being no gazetteer on disk: all seven names fit. Two of Romagna's ten
  fields lie west of Imola.
- **The phone picture of the table:** it fits.

## 2. Findings

### Moderate

**M1. The summary: "I wrote down seven statements before looking at any church of those fields."** The
sheet gave that wording up before it was sealed, for "before any church of those fields is set beside its
grid", because the first page's map had already shown them, pooled; "What I got wrong" says so lower
down. The page program asserts the old sentence. Put: "before setting any church of those fields beside
its grid".

**M2. "The lie of the land can be the elder, and when it is, churches follow it, by up to 29 degrees and
to within half a degree."** Two things too many. "When it is" makes a law of one land; and the ten
churches north of Cremona keep the compass. "To within half a degree" is true of where the heap is
centred, not of the churches: the 162 that lie within 5 degrees of a line stand 0.13 of a degree off it
on average (-0.29 to +0.52) with a spread of 2.5, and fewer than half the churches are among them. My own
verdict's "to within half a degree" was loose in the same way. Put: "The lie of the land can be the
elder; and here, where it is, the churches follow it: grids turned by up to 29 degrees, the heap of
churches centred on the grid's bearing to within half a degree, and nearly half of them within 5 degrees
of it."

**M3. "It is Roman land", of the whole square.** The rule finds the unit in 13 of the square's fields,
which hold 164 of its 1,134 churches (63 more in the fields beside). The other 907 lean the same way but
less sharply: against every bearing in turn they lie nearest 20.0 (17.75 to 21.75), and 0.200 of them
stand within 5 degrees of a cross at 28.8, where chance gives 0.111 (`page136.out`, part 3). Put after
the sentence: "The rule below finds the surveyors' unit in thirteen of the square's fields, with 164 of
its churches; the handbooks put the grid over the whole plain there, and the square's other churches lean
the same way less sharply." And for "between Bologna and the Adriatic": Bologna lies inside the square,
which stops short of the sea. Put "about Bologna and Imola".

**M4. Looks made afterwards stand in the story without a mark.** The fold says "None of this was
sealed"; the story does not. Four places: "lie nearest to 28.5 (27.75 to 29.5)"; the 156 churches with
no other within a kilometre; "Italy's churches elsewhere choose ... in about the same proportion"; and
the paragraph on the lean, which answers the guess with the churches within 3 degrees, where the sealed
statement counted those within 6: +0.03 (-0.7 to +0.9). Put "looking afterwards" at each; and in the
last: "It is not, that I can see: the sealed count, of churches within 6 degrees of that line, gave
+0.03 of a degree toward east (-0.7 to +0.9). Looking afterwards, within 3 degrees it is the same (-0.3
to +0.6), and east shows only among the stragglers: ...".

**M5. "So east still decides which of the two lines a church takes, as much as it does anywhere in
Italy, and no more."** The share is 0.667 (0.565 to 0.747) against 0.692 elsewhere: "about as often" is
shown, "no more" is not. And an outline cannot tell east from west. Put: "So the choice between the two
lines goes as it does elsewhere in Italy: two churches in three take the one nearer east-west."

**M6. "In six grids of seven the churches lie much nearer the grid."** In five the margin is 7.6 to 18.5
degrees. At Padua it is 4.0 (-7.8 to +0.1, its 38 churches drawn again): not much, and not sure alone.
What is plain at Padua is the grid against the district: 11.4 against 22.0. Put: "In six grids of seven
the churches lie nearer the grid, in five of them by 7 degrees or more." And in the Padua paragraph:
"against the compass the margin there is small (4.0 degrees; -7.8 to +0.1); against the district it is
not". Also, for "one of the fields that the rule found on the least evidence": Cremona's field is one of
the four that stand alone and were found by one direction, but not one of the two that pass by a hair
(its evenness is 0.76). Put "one of the four fields that stand alone and were found by one direction
only".

### Minor

1. **"Not toward the east"** in the summary, "more than toward the east" in the rule's sentence. The
   figure (22 against 22.5) carries "no nearer the compass than chance". Keep one wording.
2. **The foot's fold: "the checker ... gets the same".** For the Padua grid only; say so.
3. **R7's "9.5 from the grid"** is 9.448: put 9.4. The output's 9.45 was rounded a second time.
4. **"The Italian encyclopedia"** may be taken for the Enciclopedia Italiana. Name the article: the
   Italian Wikipedia's on the centuriation of Padua's territory.
5. **Spinazzè's 181 churches** are "in northern-central Italy and in the Alps"; the page drops the Alps.
6. **"The surveyors followed the fall of the plain ... and the great road":** the article says often, and
   at other times. Put "often followed".
7. **The 755-metre aside** (your third question). `look-755.out` bears the counts: 20 Polish fields, 3
   Danish; 24 runs against Italy's 3; and 200 rods of 3.7662 m are 753.2 m. "Most of them in the west and
   north": 17 of the 20 lie west of 19 east, 12 of those in the south-west and 5 in the north-west; 2 lie
   in the north-east, 1 in the south-east. Put "most of them in the west of the country". The guess is
   fair to print as marked: the saved German articles give no measure in rods. The same band flags 3
   Italian fields too; one clause.
8. **"Four encyclopedia articles and two open papers":** the folder holds five articles on centuriation
   and the German ones on forest compartments besides.
9. **"With no other church within a kilometre"** is no other usable outline; say "no other church
   outline".
10. **"The 110 other gridded fields surely hold some":** nothing shows it. Put "probably".
11. **"What I got wrong"** (your fifth question) has the chief things. It could add three small ones: the
    first seal that failed (now only in the fold); "0.64 of Italy's churches", which was not like with
    like; and "1 world in 12" for the failed statement's chance, from 24 worlds.
12. **The second picture's caption:** "Ireland" is Ireland with Northern Ireland.
13. **The second picture:** Italy's pile stands just left of the dashed line. A reader may think it a
    fault. One clause: the roads give a foot of 295, the dashed line is 296.
14. **"Two thousand years ago and more"** I could not check for each grid from the saved articles; they
    give 268 and 187 BC for Romagna and the Via Emilia. For the Padua grid, check or soften.

## 3. Sentences that no assertion ties (your first question)

They stand unless named above: the history in the summary's second paragraph (minor 14); "all where the
handbooks put Roman grids" (the sheet's sentence; I did not open every article for every grid); "I did
not know why"; "some 8 kilometres by 11" (right at 45 north); the squares of 20 actus (the saved articles
give 710.40 m); the fall of the plain and the road (stands, minor 6); the grids' names (stand); M2, M3
and M5's sentences (mended above); "surely" (minor 10); and what was fetched (minor 8).

## 4. What I did not check

- The two sentences on the old empire's countries, which are not yet in.
- `page_roman.py` line by line; six of the seven phone pictures; the links; the board.
- That the first seal was made and replaced as the fold says.

## Files

In `s136/`: `page136.txt` (the page as text); `page136.py`, `page136.out` (the seven countries, the
names, the square outside the Roman fields, exact figures). Copies with this report in `s136/rep/`.

FINISH 03:07 UTC, 6 December 2026 (from `date -u`).
