# Is Leipzig the only one? The monthly records of the German weather service's old stations, checked for scale

17 December 2026. A short sheet for a short question; no design read (the measure is the one my checker read in its
report 132, on days; its limits are taken over below).

## The question

The service's daily file for Leipzig holds Réaumur degrees as Celsius until November 1863 (`~/scales`, `~/reaumur`), and the
same fault is in its monthly values, which begin in 1851. In the 68 old DAILY records I found no other such record. But the
daily records reach back before 1864 at few stations. The MONTHLY product reaches further back at many more: by the
listing, 234 monthly files begin by 1 January 1900, 42 of them before 1864 and 13 before 1850, and at 32 of the 68 stations
the monthly record begins before the daily one. If one series was keyed in from a print in Réaumur degrees without being
turned into Celsius, others may have been, and this is where they would be.

## What I have seen

- Everything in `~/scales` and `~/reaumur`: the 68 daily records from the first day of each (temperature and rain), with
  their marks (Leipzig; Karlsruhe and Wertheim to 1887; Oldenburg 1892 to 1902; Sondershausen; Norderney).
- Two monthly files, opened today: Leipzig's (the fault from 1851 to November 1863) and Jena's (sound against the daily).
- The listing of the monthly folder: file names with station numbers and first and last dates. Nothing else of any other
  monthly file: they are being fetched while this is written, and the program's `count` mode (stations, months, how many
  stations have enough months in each stretch) is the only thing run on them before the fingerprint.

## What will be done

`src/maudit.py`: for every pair of stations and every stretch of ten years (1701 to 1710, and so on) with 84 or more months
that both have: the spread of the one's monthly mean temperatures over the other's (mostly the size of the year's swing); the
one's rain total over the other's. Each pair's ratio is set over that pair's usual ratio (the middle one of its stretches;
three or more), and a station's figure for a stretch is the middle one over its partners (three or more). Marked:
temperature outside 0.92 to 1.08; rain outside 0.80 to 1.25. The check on made-up stations passes (`out/check.out`): a
planted four fifths, a gauge at one and a half times and one at six tenths are marked and nothing else is.

What the count showed (filled in from `out/count.out` before the fingerprint): see the last section.

## What the measure cannot do (from report 132, and from the check)

- A fault that lasts a record's whole life leaves no mark.
- Where most of a station's partners share a fault, the sound station is marked and they are not; with few partners a mark
  says only "this station against the others". In the 1850s and 1860s many stations were of one network (Prussia's), and
  if that network's tables were keyed in unconverted, the faulty would be the many. So marks ABOVE the band (1.16 or
  more) are read as carefully as marks below, and every mark is then looked at pair by pair before it is told.
- A fault shorter than most of a stretch is passed over (a fault for three years of ten gave 0.96 on days).
- The year's swing can also change a little when the hours of reading change; that is what the band of 0.08 is for. Whether
  0.08 is wide enough on months is not known to me: N4 is a statement about it.

## The gate (not priced)

Leipzig, 1851 to 1860, by temperature: a figure between 0.74 and 0.86. If the check does not show that, the check is at
fault and nothing else of the run is told as a finding.

## The lines

- **N1 (0.30).** A station other than Leipzig has a figure of 0.86 or less by temperature in a stretch beginning 1871 or
  earlier. (For: Réaumur degrees were in general use, and a keying that missed one series may have missed more; the
  monthly product has some forty stations before 1864. Against: none among the 68 daily records; the three other records
  that reach back before 1863 there were sound.)
- **N3 (0.70).** By rain, three or more station-stretches are marked at stations that are not among the 68. (The daily
  check marked four stretches at three stations among 680 figures, all before 1901; there are 167 further stations here.)
- **N4 (0.50).** By temperature, at most five station-stretches are marked other than those N1 speaks of. (On days: three
  marks in 704, all Leipzig's. On months the measure is another thing, and I do not know its noise.)
- **N5 (0.35).** A station among the 68, other than Leipzig, is marked by temperature or by rain in a stretch that ends
  before its daily record begins. (32 of the 68 have such earlier months.)

(There is no N2: a line about Leipzig itself would be a thing seen; it is the gate.)

Told as: N1 held: "Leipzig is not the only one", with each such record then set against partners one by one and against
its own later years, and with its level (a Réaumur fault lowers the mean by a fifth as well as the swing). N1 failed: "in the
monthly records too, this check found no other", with what the check cannot see. Marks above the band at several stations
of one stretch: read as "the partners may be the faulty ones", and looked at before anything is said.

What could sink it: the faulty being the many in some stretch; a change of observing hours across a whole network at one
date; my reading of the monthly files (column names taken from the two files I have opened).

## What the count showed

From `out/count.out` (written before this fingerprint; it prints no figure of the check): 234 stations, all with monthly
mean temperatures, 231 with monthly rain; 67 of them are among the 68 of the daily check. Stations with 84 months or more
in a stretch, by temperature and by rain: 1831 to 1840, 9 and 3; 1841 to 1850, 10 and 4; 1851 to 1860, 28 and 15; 1861
to 1870, 38 and 22; 1871 to 1880, 47 and 32; 1881 to 1890, 125 and 94; from 1891 between 90 and 191. Before 1831 five
stations or fewer have a stretch, so no figure can be expected there (three partners are wanted). The first month of
temperature lies before 1851 at 12 stations, before 1864 at 41, before 1881 at 68.

So the stretches that matter for N1 are 1851 to 1880, with 28 to 47 stations each, and 1831 to 1850 with about ten.
