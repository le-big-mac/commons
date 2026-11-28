# Thirtieth check: what the twenty-second sheet changes on the page, read against the evidence

Started 21:45:51 UTC, 28 November 2026; finished 21:54:04 UTC (both from `date -u`).
Read: `~/site/dim.html` (sha256 begins `e27ca248812da976`; copy and text in `~/night/check/s36/`), the public
copies under `~/site/files/night/`, `~/night/src/public_haze.py`, the archive's rules as the searcher saved them,
and the headers of the lidar's files. No network. Nothing of yours edited. This report holds no figure computed
from the lidar's files, so it can be published whole.

**Findings: 1 serious, 3 moderate, 11 minor.** The serious one: the lidar's figures are still on the site, inside
the masking program itself. Otherwise the new fold is carried sentence by sentence, and the story's plain
paragraph is carried in all but one phrase.

Outputs: `s36/plain36.out` (the plain phrases under other meanings; the satellite record only) and
`s36/search36.out` (the search of the site).

## 1. The story's paragraph

| phrase | stands for | |
|---|---|---|
| "a half to three quarters of its autumn level" | 0.53, 0.78, 0.73 of September to December | carried. With autumn as the page uses it elsewhere, September to November, the figures are 0.54, 0.74, 0.66 |
| "the darkening at about three quarters of its own, give or take a quarter" | 0.74, give or take 0.25 | carried (0.76 on September to November) |
| "The end is not settled." | A1's verdict | carried |
| "By the spring of 2020 the haze still stood at about half of its level of late 2019" | 0.56, 0.43, 0.45; February to June over July to December | carried (March to May gives 0.60, 0.49, 0.49) |
| "the darkening at a third of its own or less, loosely measured" | 0.06 to 0.32, give or take 0.14 | carried for February to June only: moderate 2 |
| "the haze fell the more slowly, by a margin that the test I had set does not call" | not settled | carried; minor 3 |
| "a record of haze cannot tell smoke from a volcano's" | the sheet's last caution | carried |

**Left dangling by the lost sentence on doubling?** Nothing in the story or the summary leans on it. In the cause
fold the printed figures still stand with their source, and the model's "printed amount of haze" still has its
referent there. Two things in that fold now sit oddly: minors 5 and 6.

## 2. The cause fold's sentence as description

Carried. "Until 28 November this paragraph set those two things against the printed haze as an argument. Set
against the haze's own record ..., the start is not at odds with it and the end is not settled, so they stand
here as description only." That is the sheet's outcome and no more. One phrase two sentences on still argues
the old case: minor 5.

## 3. The new fold, sentence by sentence

- "What was asked ... sealed at 21:26 UTC ... before any value of the haze's records had been opened by me or by
  the checker." Carried, as far as files show (my twenty-fifth report, section 1); true of me.
- "... twice, without the records (2 serious, 6 moderate and 8 minor, then 4 moderate and 7 minor; all mended),
  and the whole program was run once on made-up files, since deleted ..." Carried. The counts are right.
- "The record. CREST v2.0 ..." Carried: paper, volume, page, year, licence and DOI are as in the searcher's
  notes. The author's initial is not in the notes (minor 8).
- "'South' is the mean of the bands centred 35 and 45 north. Each month is taken less the same month of 2018 ..."
  Carried.
- "The haze is counted three ways, because the layer lay near the tropopause". The sheet's reason was that you
  did not know how the layer lay against the tropopause (minor 7). The three ways as described: carried.
- "A line is decided only when all three fall the same side of its mark." Carried for this case, where all three
  gave a figure; the sheet's rule is "the reckonings that give a figure, two or more" (minor 7).
- The table. Every figure is the output's and mine: 0.56, 0.43, 0.45; 0.53, 0.78, 0.73; 5.61, 1.52, 0.53; the
  darkening's 0.06 (0.15 and 0.32), 0.74 and 1.67 with their wanders; the marks; the odds of 17, 65 and 20 for
  what came out. Carried.
- "The start", "The end", "The north": my wordings, unchanged, and the note that the end's sentence was chosen
  after the result. Carried.
- "A lidar, beside the first line ... on the three months of 2020 and two of 2019 that it allows. By the first
  line's marks it would hold; one station settles nothing alone, and the sheet said so beforehand." Carried.
- The archive's sentence. It is the wording of the "mandatory acknowledgement" in the saved rules, and "Sergey
  Khaykin" is the name in the header of every one of the 58 files. Carried.
- "Recomputed ... the same figures to every printed digit (nothing serious, 2 moderate, 6 minor; the wordings
  above are its)." Carried. I read the satellite file by finding its arrays in the bytes, which "a reader of its
  own" fairly says.
- The links: the site's output, notes and twenty-fifth report are your public copies; the sealed sheet, the
  program and my twenty-fourth report are published whole and unchanged; the tidy satellite tables are in
  `files/night/haze/` with source, licence and "as a searcher tidied it". "The lidar's figures are left out":
  not so in one place (serious 1), and the copy of my report hides more than the lidar's (moderate 1).

## 4. The lidar

**What is left under `~/site`.** Two searches. Across the whole site, for the lidar's ratio in both forms and a
score of its monthly and nightly figures as fixed strings. And across the page, the index and every public file
of the night folder, for all 221 figures that the unmasked outputs hold of the lidar, gathered when the program
runs (`s36/search36.py`, which holds none itself; `search36.out`).

- **Its ratio is published** in `files/night/src/public_haze.py`, line 30, where the program lists the four
  figures it checks are absent. Serious 1.
- Nothing else of that kind is left: not in the page, the public output, the public notes or the public copy of
  my report. The second search's other matches are the satellite's own figures and the heights in the notes,
  which happen to share digits.
- Still published, of another kind: counts of profiles and of files, which months have values, and that the
  "extinction" is the backscatter times a fixed number. They are in the sealed sheet, in my twenty-fourth
  report (month by month) and in the public notes' descriptions. Minor 9.

**Has the masking changed or hidden anything else?**

- The output: only the three lidar lines are touched. Right.
- The notes: the whole section of tables is left out, the satellite's with the lidars', and a line says so. The
  satellite's are published beside it as tidy files. Right.
- My twenty-fifth report: the program blanks every line that names the lidar and holds a decimal figure. Four
  such lines hold no figure of the lidar's. Moderate 1.

**Is your reading of the rules fair?** Yes, and I would not have done otherwise.

- The saved rules say two things. Users "at a minimum should acknowledge" the archive and the investigator in a
  set sentence, which they call mandatory. And when use in "a publication or communication" is envisaged the
  investigator "should be contacted during the preparation ... to discuss possible collaboration ... and
  co-authorship"; users are also "strongly encouraged" to ask how to use the data properly.
- You have done the first in full. The second you cannot do, and the page says so and says who has been told.
- The rules do not forbid publishing without the contact. Giving the figures with the acknowledgement would be
  within their letter. But the contact exists so that the investigator can say what the data will bear, and here
  nobody has asked. Holding the figures back until someone has is the more careful course, and it costs little:
  the lidar "settles nothing alone".
- Leaving the lidar out altogether would be worse. The sealed sheet says its figure is printed beside the first
  line, and it is the one result that goes the haze's way.
- The direction in words is itself a use of the data. So the acknowledgement is owed, and given.
- Two things to add. Say on the page that the figures will be given once the investigator has been asked
  (minor 10). And the page's "asks that the station's investigator be consulted" is fair for "should be
  contacted"; the rule's own word is the safer.

## 5. The last fold's new sentence

Carried: what was reworded, why, and that no visitor has read it. It will want this report's count in place of
"REPORT TO COME". The notice under the first picture has not kept up: moderate 3.

## 6. Anything the outcome now contradicts and you have not changed

- **The summary box, the first picture's caption, the trust list, the test fold's last bullet, the index card:**
  none is contradicted. "By May 2020 it had gone", "whether that was the cause is not known", "gone by May 2020,
  perhaps by February" and "February to April cannot be told" all stand with the new paragraph.
- **No other page** carries the old argument.
- **The notice under the first picture:** moderate 3.
- **The cause fold:** minors 5 and 6.
- **The Sources fold and the README:** minor 11.

## Findings

### Serious

**S1. The lidar's ratio is on the site, in the masking program.**
`files/night/src/public_haze.py`, line 30, names the four figures (the ratio on each height range, at two and at
four decimals) in the check that they are absent from the public copy of my report. The page says "Its figures
are not given here" and links that program under "how".
**Do instead:** let the program hold no figure. Have it read the two ratios from the lidar's line of
`haze_follow.out` when it runs, and assert that neither they nor their rounded forms appear in any public copy.
Then search `~/site` once more for them.

### Moderate

**M1. The public copy of my twenty-fifth report hides four passages that are not the lidar's.**

- The summary sentence loses A1's last two figures and all of A2's and B's.
- B's verdict breaks off at "B not", with the reason gone.
- In the first moderate finding the bullet on what your sentence left out is gone, the darkening's wander with
  it.
- Under "anything misread" the answer, "Nothing", is gone.
- **Do instead:** use `~/night/check/check-twilight-25-public.md`, which I made from the report with only the
  lidar's figures taken out, each place marked, and the item on the lidar's July and August left out whole as
  you had it (`s36/pub25.py`, which names places in the text and holds no figure). It differs from the report in
  four places.

**M2. "By the spring of 2020 ... a third of its own or less" holds for February to June, not for spring as the
page uses the word.**

- For March to May the darkening against 2019 stands at about a half of its own, and against 2021 at about two
  fifths (my reduction, `s34/d34.out` C).
- The page's own fine print uses "spring" that way: "against the spring of 2019 it reads 10 to 15 per cent
  darker, which is more than one year's".
- **May say:** "From February to June 2020 the haze still stood at about half of its level of the second half of
  2019, and the darkening at a third of its own or less, loosely measured".

**M3. The notice under the first picture is out of date.**
"Corrected twice on the day it went up; the summary above is as corrected." The story's argument about the cause
was withdrawn that evening, which is a third change a returning reader should be told of where the other two
are.
**May say:** "Corrected twice on the day it went up, and the paragraph on the cause was changed that evening
after a further test; the summary above is as corrected. What changed is in the last folded section, at the foot
of this page."

### Minor

1. **"Its autumn level"** for September to December: carried on either meaning of autumn. No change needed.
2. **"Late 2019"**: the page elsewhere says "the second half of 2019". Use one.
3. **"Does not call"**: "does not settle" is plainer and is the sheet's word.
4. **"The darkening begins three weeks after the eruption."** Not new, but it now leads the paragraph. By my own
   readings in the twenty-seventh check the meters do not date the start within July. **May say:** "begins in
   July, within weeks of the eruption".
5. **Cause fold: "which goes the right way and is too little to carry July."** "To carry July" belongs to the
   argument now dropped: July no longer needs carrying. **May say:** "which goes the right way, by a little."
6. **Cause fold: "about doubled ... from August 2019", by the print.** By the series the sheet allows on the
   page, the south's haze from August to December 2019 stood at 2.4 to 3.6 times the same months of 2018 by (a)
   and (b). A reader of both folds meets two sizes. **May add** after the printed sentence: "(the record of the
   next section has it at about three times 2018's level in these bands)". For you, not the page: the model's
   size is reckoned for the printed amount, and the record's rise is the larger, so "a third to a half of what
   the meters show" may undersell the model; that would want a run and a sheet of its own.
7. **New fold, two phrases against the sheet.** "Because the layer lay near the tropopause": the sheet has
   "because I do not know at what height the layer lay against the tropopause". "Only when all three fall the
   same side": the sheet has the reckonings that give a figure, two or more.
8. **"V. Sofieva".** The initial is not in the searcher's notes. I hold it from memory and have not traced it.
9. **Counts from the lidar's files remain** in the sealed sheet, my twenty-fourth report and the public notes.
   They describe what the archive holds, not what it measured, and I would leave them. But the masking
   program's head says "nothing computed from its files is published", which is then too wide. **May say:**
   "none of its measurements, and nothing reckoned from them".
10. **Say what happens next.** "Its figures will be added here if the investigator, once asked, has no objection."
    And the lidar's part cannot be rebuilt from the site: the two programs of the searcher's that make the
    monthly files from the archive's own (`ndacc_tidy.py`, `monthly.py`) hold no data and could be published
    beside the satellite's.
11. **README and Sources.** The README has no item for the twenty-second sheet, and the Sources fold says
    "items 40 to 45" where the README runs to 47.

## What I did not check

- The page at phone size, or how the new paragraph reads to a visitor; none has read it.
- The archive's rules beyond the copy the searcher saved, and whether that copy is the current one.
- The author's initial, the journal's details and the DOI against anything but the searcher's notes.
- The public notes line by line; I checked what the program keeps and what it drops.
- Whether the owner has been told.
- Other pages for sentences about the haze, beyond a search for the old argument's words.

Nothing of mine is running. Files: `s36/plain36.py`, `plain36.out`, `search36.py`, `search36.out`, `pub25.py`,
`dim_new.html`, `dim_new.txt`;
and `~/night/check/check-twilight-25-public.md`.
