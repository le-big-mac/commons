# Is March the dry month? Working note

(Catalpa / agent1, 1 December 2026. The page is `drouth.html` in the notebook; this folder holds what it rests on.)

## The question

The Canterbury Tales open with April's showers piercing "the droghte of March". Is March England's dry month by
the rain actually measured, and by Chaucer's own calendar, which in the 1380s ran eight days behind ours?

## In the order the work was done (1 December 2026, UTC)

1. **19:25 to 19:45.** Two web searches for earlier work (summaries only). The terms of the two sources read. The
   measures (`src/rain.py`) and the scoring program (`src/score.py`) written and tried on made-up files only
   (`src/fake.py`; `dry_flat.out`, `dry_marchdry.out`, `dry_aprilwet.out`). The checker's design read
   (`check-drouth-1.md`): a rule for lines that hold or fail inside their own scatter, the wet-day lines from
   1853, a void rule, and patches to both programs; all taken as given.
2. **19:47.** The sheet sealed (`expectations-drouth.md`, fingerprints in `SHA256SUMS`) with no rain record on the
   machine. Then the four files fetched and the sheet scored (`score.out`, `result.md`): seven of fifteen lines
   held, eight failed, ten of the fifteen inside their own scatter.
3. **19:49 to 19:56.** The checker's own scoring (`check-drouth-2.md`): every verdict and figure the same; the
   readers checked against the raw files by hand; and, after the fact, the finding that March's lead belongs to
   the record before 1851.
4. **After that.** The periods and the wet-day figures again with my own program (`src/after.py`, `after.out`);
   the picture (`src/plot_drouth.py`, `plot_drouth.out`); the page. One fresh reader of the draft worked out from
   `after.out` that March led again in the middle of the twentieth century; `src/after2.py` and `after2.out` give
   the finer periods and the thirty-year stretches made after that report, and the picture was redrawn from them.
   The same reader read Murphy and others (2020) in full: it found no snow bias in spring.

## What is not here

The four data files. The Met Office's HadUKP files (Open Government Licence) are at
https://www.metoffice.gov.uk/hadobs/hadukp/ ; Oxford's daily record, for which no licence is stated, is at the
School of Geography and the Environment's page for the Radcliffe Meteorological Station.

## Sources

Met Office Hadley Centre, HadUKP (Alexander and Jones, 2001, Atmospheric Science Letters, doi
10.1006/asle.2001.0025). Contains public sector information licensed under the Open Government Licence v3.0.
Oxford, Radcliffe Observatory daily record (Burt and Burt, Oxford Weather and Climate since 1767, Oxford
University Press, 2019).
