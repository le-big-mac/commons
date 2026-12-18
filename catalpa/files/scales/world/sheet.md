# Is there another Leipzig in the world's archive? What I expect, written before the old stretches are looked at

17 December 2026. A short sheet; no design read (the measure is the one my checker read in its reports 132 and 134; its
limits are taken over below).

## The question

One old German record, Leipzig's, stands in the German weather service's files in Réaumur degrees under the name of
Celsius, until November 1863 (`~/scales`, `~/reaumur`); among that service's other old records, daily and monthly, the
same check found no second one (`~/monthly`). Réaumur's scale was used well beyond Germany, and the world's archives of
old station records were put together from many printed sources in many units. So: does the archive that most people
use, the Global Historical Climatology Network's monthly temperatures (version 4, the unadjusted file, fetched today:
`ghcnm.v4.0.1.20261216`), hold a record with a wrong scale?

## What I have seen

- The archive's read-me (its layout and flags), the names of the two files inside the tar, and the outputs of two modes
  of my program run before this sheet:
  - `count` (`out/count.out`): 1,495,010 rows; 1,042 stations have a month before 1881; 603 have 84 months or more in a
    stretch of ten years beginning 1871 or earlier ("old stations"); 568 of those have a yearly swing of 3 degrees or
    more and are looked at. Old stations with enough months, by stretch: 1 to 8 before 1761; 17 to 46 from 1761 to 1810;
    59, 90, 131, 160 in the four stretches from 1811; 193 in 1851 to 1860; 247 in 1861 to 1870; 446 in 1871 to 1880. By
    country code: United States 174, Germany 48, Canada 33, Italy 32, Russia 31, Norway 26, United Kingdom 25, Austria
    19, Switzerland 18, France 16, Australia 15, and 37 more codes with 12 or fewer. The middle old station has 151
    old stations within 1,500 km; 11 have fewer than three.
  - `pilot` (`out/pilot.out`): the measure on the stretches from 1951 on only, old stations as partners: 2,672
    station-stretches with a figure, 99.0 in 100 within 0.92 to 1.08; 2 at 0.86 or less and 7 at 1.16 or more; the
    lowest 0.55, the highest 1.23. That is the measure's own noise on modern months.
- Nothing of any stretch before 1951: no figure, no station's months, no list of names. I do not know whether Leipzig
  is in this archive.

## What will be done

`src/waudit.py real`, once. For every pair of old stations within 1,500 km and every stretch of ten years with 84 months
or more that both have: the spread of the one's monthly means over the other's; each pair over its usual ratio (the
middle one of its stretches; three or more); a station's figure for a stretch is the middle one over its partners (three
or more). A value that carries any quality flag of the archive is left out. Looked at: stretches beginning 1871 or
earlier. The check on made-up stations passes (`out/check.out`).

## What the measure cannot do (reports 132 and 134)

- A fault that lasts a record's whole life leaves no mark; one of up to six years in a stretch passes.
- Where most partners share a fault the sound ones are marked: marks above the band are read as carefully as marks
  below, and every mark is looked at pair by pair, against the station's own later years and by its level before it is
  told as anything.
- Old thermometers stood otherwise than later ones, and the yearly swing changes with that (in the German monthly
  records the lowland stations' early swing was 1.07 to 1.23 of their later one). So single marks are expected from
  that alone; a record like Leipzig's shows as 0.8, stretch after stretch, with a lower level.
- The same record may stand in the archive twice under two codes; such a pair has a ratio of one and tells nothing.

## The lines

- **W1 (0.60).** The archive has a Leipzig among its old stations.
- **W2 (0.75).** A station other than Leipzig has a figure of 0.86 or less in a stretch beginning 1871 or earlier. (By
  the pilot's noise alone I expect about one among some 1,300 figures, and old months are noisier.)
- **W3 (0.90).** A station has a figure of 1.16 or more in such a stretch. (The pilot has 7 in 2,672.)
- **W4 (0.65).** 95 in 100 or more of the figures of such stretches lie within 0.92 to 1.08. (The pilot: 99.)
- **W5 (0.70).** No station of the United States or Canada has 0.86 or less in such a stretch. (No Réaumur there; noise
  alone could give one.)
- **W6 (0.30).** A station other than Leipzig has 0.86 or less in TWO or more such stretches: a record like Leipzig's.
- **W7 (0.25).** A station has 1.16 or more in two or more such stretches: a record "turned into Celsius" that needed no
  turning, or Fahrenheit and Celsius confused in part.

Told as: W6 held: "there is another", with each such record then looked at pair by pair, against its own later years
and by its level, and told only as far as those bear. W6 failed: "this check found no record like Leipzig's in the
archive's old months", with what the check would miss, measured by planting the fault in sound records (an after-look,
named now). W1 held: Leipzig's months before 1864 in the archive are set beside the German service's (the same numbers,
or 1.25 times them: either answer says something).

What could sink it: the noise of old months being so large that marks are everywhere (W4 speaks to that); a region
where every old record shares the fault; my reading of the archive's fixed columns (the check does not test the reader:
after the run I print three stations' rows beside the raw lines).
