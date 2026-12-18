# Check 132: the check of scale on 68 old station records, and its page

START 10:51 UTC, 17 December 2026 (the shell's clock).

As before, I carry the index of your notes, not their text.

Whose figures. Every figure is mine, from programs kept under ~/night/check/s285/, unless it is marked
"yours" (read in a file of yours). Line numbers are those of my plain-text copy of the built draft
(work/page.txt): 004 and 005 are the box, 025 to 029 "What this does not show".

My interest. The Leipzig scale was first my look (report 131), and "Sondershausen from 1865" is my
reading of report 130. I would like the first to stand; the second I find wrong below.

## Verdict (to quote)

> The check is yours in every figure. From my own reading of the 68 files and my own writing of the measure
> I get the same counts (704, 701 and 3 by temperature; 680, 676 and 4 by rain; 680, 678 and 2 by wet
> days), the same nine marks with the same figures and the same partners, the five verdicts, and the same
> yearly sizes to the second decimal. "701 of 704" is a fair summary of what the check could measure, and
> the page must say what it could not: eleven station-decades with 1,500 days of temperature get no
> figure, nine of them before 1831 (Hohenpeissenberg from 1781 to 1830, Leipzig's oldest rows, Mannheim's
> 1780s, Frankfurt's and Jena's 1820s). By a cruder measure that needs no partners, each record against
> its own later self, none of those shows the four fifths but Leipzig's oldest rows, which have 0.78 of
> the later spread and 0.79 of the later mean: the fault begins with the record. "As if Reaumur degrees
> had been filed as Celsius" is a fair wording. Old over new is 0.798, 0.799 and 0.783 against three
> partners; the days' departures from the run of the year are scaled alike; the old readings cross Jena's
> at nought (+0.2 on the days when Jena is within a degree of it); the service's notes give the unit as
> Celsius for all of 1759 to 1882 and nothing else speaks against it. The measure can miss a fault three
> ways (one that lasts a record's whole life; faulty stations that are most of the partners; a fault of
> 1.4 for seven years of a decade) and can mark the sound stations beside two faulty ones; I find none
> of these at work in the real marks. By rain, Karlsruhe and Wertheim move together (Wertheim over
> Karlsruhe is 0.82 before 1888 and 0.80 after) and no other station within 200 km moves: "the same
> gauge" is more than a guess. Oldenburg is not weather (Bremen, 37 km off, keeps its share), and it is
> days that are missing there, not rain: its wet days are short by the same fifth. Two things on the page
> say more than the days bear: "Sondershausen from 1865 to 1878" (the years 1866 to 1868 have their
> usual count; that span came from my report 130 and was wrong) and "read every few days" for Norderney.
> Four REQUIRED mends, all of wording; no figure changes.

## What I kept to

- No network. One process at a time, one thread, nice 19, a time limit on every run. I wrote only under
  ~/night/check/ (the folder s285 and this report) and edited nothing of yours.
- Under your cache I opened the draft page and its two pictures and nothing else in that folder.
- I ran your builder once with an output path of mine. I did not run your check, your looks or your
  pictures' program, and did not open your caches of the records or your saved tables of figures.
- The service's notes in the six marked stations' files I wrote out into my work folder and read; they
  stay there.

## 1. The check made again, and whether the measure is sound

**Made again** (rec285.py, audit285.py). 68 files, 2,625,851 rows of 1759 to 2025; 68 entries of the
list begin by 1900 and each has a file. My measure is written from the sheet's words and imports nothing
of yours.

                    with a figure   inside the band   marked   the marks the same as yours
    temperature     704             701               3        yes: station, decade, figure, partners
    rain totals     680             676               4        yes
    wet days        680             678               2        yes

The five lines by my figures: A1 fails, A2 holds, A3 holds, A4 holds, A5 fails, as yours. The yearly
sizes (years285.py) are yours to the second decimal: Karlsruhe 1.56 and 0.99; Wertheim 1.16, 1.41 and
0.91; Oldenburg 0.78 and 1.07; Norderney 0.96, 0.76 and 1.02; Sondershausen 1.06, 0.80 and 0.97. The
wrong-year rate at Leipzig with the old readings divided by 0.8 is 48.1 where it was 58.2 (leip285.py),
as yours.

**What gets no figure.** Of 715 station-decades with 1,500 or more days of temperature, 704 get a
figure and 11 do not (of 689 by rain, 9 do not). By temperature they are:

    Hohenpeissenberg    1781, 1791, 1801, 1811, 1821   no partner, or one or two
    Leipzig             1761 (its rows of 1759 to 1770)   no partner
    Mannheim            1781                           one partner
    Frankfurt, Jena     1821 each                      two partners
    Chemnitz-Altendorf  1901, 1911                     48 and 53 partners, but only two decades of its own

And of the 704 figured, 16 stand on three to five partners (Leipzig's three marks on 4, 4 and 5).

**Any sign of the four fifths among the unfigured?** Two cruder measures (audit285.py): (i) the spread
of the station's daily means in the decade over the middle spread of its own decades from 1871 on; (ii)
against each single partner it has, over the same pair's later ratio.

    Hohenpeissenberg 1781 to 1830   (i) 1.07, 1.01, 1.05, 0.99, 1.02   (ii) 0.96; 0.85 and 0.90
    Mannheim 1781 to 1790           (i) 1.10                           (ii) 1.04
    Frankfurt 1821 to 1830          (i) 1.25                           (ii) 1.18 and 1.03
    Jena 1821 to 1830               (i) 1.13                           (ii) 0.97 and 1.12
    Chemnitz-Altendorf              (i) 1.01, 0.99                     (ii) all near 1.00
    Leipzig 1759 to 1770            (i) 0.82                           no partner

None but Leipzig's. (Hohenpeissenberg's 0.85 and 0.90 in the 1820s are its two lowland partners' doing:
their spread is wide in that decade, 1.25 and 1.13 against their own later selves, and the mountain's is
not, 1.02.) Dresden, Frankfurt and Halle have figures before 1861 and all inside the band, as
the page says. By (i) alone over all 715 station-decades, 15 lie outside 0.90 to 1.10: Leipzig's four
(0.82 to 0.85), ten above 1.10 (six of them in the 1940s), one at 0.89.

**Can it MISS a fault?** Yes, three ways, each shown on made-up stations (fool285.py).
- *A fault that lasts a record's whole life* leaves no mark: the station's figures are 1.00 throughout,
  because its "usual" is the fault. If it lasts four of six decades, the mark falls on the two SOUND
  decades, at 1.25. In the real files a whole-life four fifths would show in a station's plain spread
  against its partners: the lowest are Norderney 0.83, Wrixum 0.85, Husum 0.89, Aachen 0.90, Oldenburg
  0.91, Arnsberg 0.91, all by the sea or in the far west. No inland record stands near 0.8. An island
  record at 0.83 I cannot tell from the sea.
- *Faulty stations that are most of the partners.* Three faulty of four: the faulty are not marked and
  the one sound station is, at 1.25, in every early decade.
- *A fault shorter than most of a decade.* A gauge at 1.41 for seven years of ten has a figure of 1.19,
  inside the band. That is Wertheim's own second decade (1881 to 1890: 1.205, with seven faulty years).
  The page says "lasting most of ten years", which is right.

**Can it MAKE one?** Two ways.
- *Two faulty among four* marks the two faulty at 0.80 and the two sound at 1.24 to 1.25. So a mark says
  "this station against the others", and with few partners only a look pair by pair says which. For
  Leipzig that look exists (yours and mine, against three partners separately).
- *A decade whose days are of one half of the year* at a station by the sea: 1,540 days of May to
  September give 1.30. In the real files no figured station-decade is like that: five have a share of
  April to September just outside 0.47 to 0.53 (0.46 to 0.54), with figures of 0.99 to 1.02.
- *Sea against land over the decades*: no coastal or mountain station is marked in any decade; the
  nearest inside the band are 1.054, 1.053 and 1.050.

**Is "701 of 704" fair?** For what it counts, yes. As the page's only word on how much was measured,
no: it does not say that eleven station-decades with enough days get no figure and that these are the
oldest years of the oldest records, the very place a reader would look for a second Leipzig. Finding 1.

## 2. Leipzig

All from leip285.py and the service's notes inside the station's file.

**The size.** Old over new (the days to November 1863 over those from 1 December 1863 to 1881):

                         by the spread     by a line through the days   by the days' departures
    against Jena         0.829 and 1.039: 0.798     0.793                0.798
    Hohenpeissenberg     0.823 and 1.031: 0.799     0.793                0.768
    Frankfurt            0.807 and 1.031: 0.783     0.781                0.796

Yours are the first two rows by the spread. Nine figures between 0.768 and 0.799. The sheet's rule for
saying the old scale's name ("between 0.78 and 0.82 against two partners and changes on a date") is met.

**Is it a scale and not something else?** Four things say so.
- The departures from each station's own run of the year are scaled as the whole is (0.798 against
  Jena). A daily mean made from other hours of the day would shrink the run of the year and leave the
  day-to-day departures alone.
- The old readings cross Jena's at nought: +0.2 on the 530 old days when Jena lies within a degree of
  nought (+0.0 after). At every level the old reading is four fifths of what the new record has for the
  same Jena: -6.8 for -8.6; 8.3 for 10.2; 16.8 for 20.7.
- Frost days keep their sign: 1,256 days below nought at old Leipzig and 1,299 at Jena, 1,167 of them
  the same days.
- The change is a date: Leipzig over Jena on mild days is 0.83, 0.83, 0.85 and 0.76 from the summer to
  November of 1863 and 1.02, 0.99 and 1.05 from April 1864 on. The file's columns of the day's highest,
  lowest and rain are all first given on 1 December 1863.

**Does anything in the file speak against it?** Nothing I found. The tenths of the old values are spread
evenly (each last digit in 9 or 10 values of 100), as the new ones are: no sign either way. There is no
highest or lowest before December 1863 to hold the mean against. The service's notes give the unit of
the daily mean as degrees Celsius for the whole of 1759 to 1882, call those rows "keyed in afterwards",
say how the mean was made from 1 December 1863 and nothing for the years before, and begin a new row
for the thermometer on that day (its height 6 m after 3.4 m). So the file says Celsius; it does not say
what the paper said.

**Does the fault begin with the record?** By its own measure, yes. The rows of 1759 to 1773 (12 whole
years) against the same record's 1864 to 1900: mean 6.69 against 8.47 (0.79); spread of the days 6.25
against 7.98 (0.78); July less January 15.9 against 19.4 (0.82). The other old stretches have 0.82 and
0.81 for the mean and the spread. Records not in question stand near one by the same measure:
Hohenpeissenberg's 1781 to 1800 has 1.01 and 1.02, Mannheim's 1781 to 1792 against its own years after
1936 has 0.99 and 1.08. The fold's "their mean is that of the other old years" can say more.

## 3. Karlsruhe, Wertheim, Oldenburg; Norderney and Sondershausen

**Karlsruhe.** 1.56 from 1876 to 1887 and 0.99 after. By half-years against its nearest partners: 1.51
in the first half of 1887, 1.18 in the second, 0.90 in the first of 1888. The notes: a gauge "of unknown
kind" to 31 October 1887 and a Hellmann gauge from 1 November 1887; and the sentence the page quotes,
which I read in the file as you give it (factor 1.49). The record's rain begins on 1 January 1876.

**Wertheim: is "the same gauge" more than a guess?** Yes, on three grounds the page does not give.
- Wertheim over Karlsruhe, year by year, is 0.82 in the middle to 1887 and 0.80 from 1888: the two
  changed by the same factor.
- Both end in the same half-year (Wertheim: 1.41, 1.25, 1.05, 0.88 over the four halves of 1887 and
  1888).
- Of ten other stations within 200 km with rain in those years, none moves (0.95 to 1.06 from 1876 to
  1887); none of them lay in the same state, by my memory of the map.
The notes on Wertheim: gauge "of unknown kind" from 20 October 1868 to 30 June 1947; nothing on 1887.
Wertheim's excess is on record from 1873 at the latest (1.16 in 1869 and 1870), three years before
Karlsruhe's file begins. Its size is 1.41 against its usual and 1.55 against its own years after.

**Oldenburg: a fault, or a dry decade?** Not weather. Bremen, 37 km away, keeps its usual share (0.98
and 0.99), and Oldenburg over Bremen is 0.84 from 1892 to 1902 and 1.13 after; over five more neighbours
0.66 to 0.80 and then 1.01 to 1.17. But two things the page should know. The record BEGINS on 1 January
1892, so "from 1892" is "from its first day". And it is days that are missing, not catch: by wet days
Oldenburg has 0.78 of its share in those years (the decade's wet-day figure, 0.811, is just inside the
band), the rain on a wet day is what it is later (5.2 mm against 5.4), and it has 122 to 162 days with
any rain a year to 1902 and 192 to 221 from 1903. The notes: gauge "of unknown kind" to 1950; nothing on
1903.

**"Read every few days": does the record bear it?**

                             mm a year  wet days  any rain  under 1 mm  mm on a   after  lone
                                                                        wet day   a gap
    Norderney 1898 to 1921   663        119.6     156.7     37.1        5.4       0.99   0.14
    Norderney 1922 to 1929   703        101.5     107.2      5.7        6.9       1.19   0.29
    Norderney 1930 to 1950   720        123.8     180.1     56.3        5.6       0.92   0.10
    Sondershausen 1861-64    519         94.2     162.8     68.5        5.2       1.12   0.15
    Sondershausen 1865-78    549         89.3     113.3     24.0        6.0       1.45   0.40
    Sondershausen 1880-1900  575        105.0     162.5     57.5        5.2       0.95   0.14

("After a gap": rain on a wet day that follows two dry days, over rain on a wet day that follows a rainy
one. "Lone": wet days with no rain the day before or after, of all wet days. Whole years only.)

- *Norderney, 1922 to 1929.* The total is kept (0.91 of its share against 0.94 before), the days under
  a millimetre are all but gone, wet days are a sixth fewer than its own before and after (a quarter
  fewer against the others, as the page has it), and each wet day holds a quarter more. Rain was carried
  from days without an entry to days with one. But "every few days" is more than that: a gauge read
  every third day would leave nearly every wet day lone, and here 0.29 are. "Not entered every day" is
  what the days bear. The notes say nothing of those years.
- *Sondershausen.* The span is not 1865 to 1878. Year by year against the partners: 0.80 in 1865; 1.07,
  1.00 and 1.03 in 1866 to 1868; 0.68 in 1869; 0.60 in 1870; then broken years with 19 to 25 wet days in
  215 to 305 days on record, 0.28 in 1878. The days under a millimetre fade earlier (97, 76, 50, 51, 41, 18, 28,
  40, 12, 5 a year from 1861). So: the wet-day count is lost from 1869 to 1878, and for those years
  "read every few days" fits well (in 1878, 25 wet days in 305 days on record); 1866 to 1868 are sound by this
  count. Your "0.80 as the middle of the years 1865 to 1878" is the middle of seven years of which three
  are sound. The span came from my report 130, which read summers only; it was wrong.

## 4. The page

Figures: 45 in the story and 101 in the folds; all found in the check's outputs, your looks, the sheet or
my outputs but three that are right by other means (58, the 70 kilometres, 1947). Your builder run by me
gives the draft byte for byte, and the pictures are those beside the builder. Distances: Leipzig to Jena
72 to 74 km; Karlsruhe to Wertheim 118 km. The service's list has 1,386 entries, 1,318 of them later
than 1900: "thousand and more" is right.

**The box.** "By temperature Leipzig is the only one": the sheet fixed the words for this outcome, "this
test found no other", and they are the truer ones (section 1). The rest of the box carries, and its last
sentence (nobody told; causes are guesses; sizes are the figures') is the right one to have.

**"The record that foretold next summer."** Carries. "When Jena has 10 below, about 8 below" (also in
the first alt text) is the line's answer; the days' own is about 7 below: -6.8 on the 159 old days when
Jena had 8 to 12 below, because Leipzig is the warmer place on cold days (-8.6 after 1863).

**"Both times the old scale is 0.80 of the new, to the second decimal"** (011, and 026 "fits to the
second decimal"). True of the two figures named. Against a third partner it is 0.783, and by two other
ways of measuring 0.77 to 0.80. "To within two hundredths, whichever way it is measured" is safer and
still strong.

**"Is it the only one?"** "701 of 704 ... to within a twelfth", the three decades, and Dresden,
Frankfurt and Halle: right. "So it is one record, not a habit of the file" carries once the unfigured
eleven are told (finding 1).

**Rain.** "The same check on yearly rain": the check is on ten years' totals; the yearly look came
after. Karlsruhe: right, and the quotation is the file's. "The file carries the readings as they were
made": fair. Wertheim: right; the grounds of section 3 would make "I would guess" firmer. Oldenburg:
right as far as it goes (section 3).

**"And two gauges read every few days."** The heading and the first sentence fit Sondershausen from
1869 and say too much of Norderney; the span given for Sondershausen is not what the years show
(findings 2 and 3).

**"What this does not show."** Good, and the second item is the important one. It lacks the measure's
blind sides that matter here: a fault that lasts a record's whole life ("anything that began before the
record did" is nearly that, and could say it outright), and the oldest decades where fewer than three
other stations exist.

**The fold of forecasts.** Chances as on the sheet, verdicts as run and as my figures; "three held and
two failed; I expected three" (2.95). "They are rare: two station-decades of 680" says more than a
decade-wide check with a band of a fifth can: the check marked two, and it passes over Oldenburg's
missing days (0.811) and Sondershausen's 1861 to 1870.

**The pictures.** The first: 13,010 and 5,101 days, as my count; the two lines are where the days lie.
A handful of blue dots stand far off (old Leipzig near +10 where Jena has 10 and 16 below): slips of a
sign in the old rows, by the look of them; worth a word in the fold or left alone. The second: every
dot is my yearly figure to 0.001. Its "the change: 1888" is 1 November 1887 in the service's notes. Both
alt texts say what plots.json has. Neither picture is likely to be read as more than it is.

**The builder.** Sound, and it now looks up the fold's figures and asks that the source be newer than
the reports. Three small things: one assert ends in `or True` and cannot fail; the fold's lookup takes a
number found anywhere in four outputs as held; and the sentences of finding 1 to 4 have no check that
would notice the mends being undone.

## 5. The tally rows

Five rows; in each the price is the sheet's and the outcome is the run's and my own. The prices add to
2.95; three held, two failed. The flags are fair. A4's kind reads "fresh ground" where its flag rightly
says "in part seen". The order of the times answers the sheet: the check's program last changed 46
seconds before the fingerprint, the trial outputs 45 and 28 seconds before, the run 168 seconds after.

## Findings

1. REQUIRED. **Say what the check could not measure.** In the box, the sheet's own words: "this check
   found no other". In "Is it the only one?" or the fold: eleven station-decades with enough days get no
   figure, nine of them before 1831, and by a cruder look (each record against its own later self) none
   of them shows the four fifths but Leipzig's own oldest rows. In "What this does not show": a fault
   that lasts a record's whole life, and the decades with fewer than three other stations.
2. REQUIRED. **Sondershausen's span.** Not "from 1865 to 1878": 1865 (0.80) and 1869 to 1878 (0.68, 0.60,
   0.28); 1866 to 1868 have their usual count. In the story, the fold and the second study's reading,
   where the same span stands on my word.
3. REQUIRED. **"Read every few days" at Norderney.** The days bear "not entered every day": the small
   amounts gone, a quarter of the wet days gone against the others, the total kept, but only 0.29 of
   wet days lone. Change the heading and the sentence, or keep "every few days" for Sondershausen alone.
4. REQUIRED. **Oldenburg: say what kind of fault.** Its record begins in 1892, its wet days are short by
   the same fifth as its rain, and a wet day holds what it holds later: days are missing, not catch. The
   page's subject is scale, and this one is not a scale. Bremen keeps its share, so it is not weather.
5. SUGGESTED. Leipzig's oldest rows: the fold can say that their spread and their July less January are
   0.78 and 0.82 of the later record's, so the fault begins with the record as far as the record can say.
6. SUGGESTED. Wertheim: give the three grounds (the two change by the same factor; in the same half-year;
   no other station within 200 km) and that Wertheim's excess is on record from 1873.
7. SUGGESTED. "To the second decimal": "to within two hundredths, by three partners and three ways".
8. SUGGESTED. "About 8 below" should be "about 7 below", in the story and the first alt text.
9. SUGGESTED. Say that the service's notes give the old Leipzig values as degrees Celsius and as keyed in
   afterwards: it tells a reader at the service where to look.
10. SUGGESTED. Karlsruhe: the notes date the new gauge to 1 November 1887; my half-years agree.
11. SUGGESTED. "The same check on yearly rain": "on ten years' rain".
12. SUGGESTED. "They are rare": "the check marked two", with what it passes over.
13. SUGGESTED. "Through two moves of the station": the notes have four changes of place between 1809 and
    1863 (1825, 1850, 1860, 1861).
14. SUGGESTED. The builder: take out `or True`; hold the mended sentences of findings 1 to 4.
15. SUGGESTED. The tally: A4's kind should read as its flag does.
16. SUGGESTED. Say in the fold that with few partners a mark cannot tell the faulty from the sound, and
    that Leipzig was therefore looked at pair by pair.

## What I did not check

- Your looks3.py and looks4.py were not read; of their outputs I held four figures and the stretch table
  to my own sums. Your years.out I read only where the builder quotes it. Your trial on made-up stations
  was not run again; I made my own.
- The pictures' program was not read; the pictures were looked at and their data held to plots.json and
  to my sums.
- That the 37 files were unread when the sheet was written I cannot see; the times of the sheet, the
  program and the run are in order.
- The notes of the 62 unmarked stations were not read. No history of any station.
- The cruder measure (a record against its own later self) cannot see a fault in a record that never had
  a sound part; nothing here can.
- The cause at any station. "A slip of the sign" for the stray dots is a guess from the picture.
- How the page reads on a phone.

## My slips

- **Report 130** gave Sondershausen's change as "from 1865" from summers alone (and one of those, 1865,
  was dry everywhere). By whole years it is 1865 and then 1869. The sheet, the reading and this page took
  the span from me.
- **Report 131**: I described the Leipzig fault from one partner and by the line only; the departures and
  the crossing at nought, which are what make it a scale and not a matter of hours, I made only now.
- In this job: leip285.py stopped on its last line at its first run (a station without the years I asked
  of it); mended and run whole. Nothing of that run is used.
- In this job: my reader's own pattern for cutting station names spelt out two words I keep out of my
  files; written otherwise, the reader and the check run again, the outputs the same to the byte.

## Commands and files

All under ~/night/check/s285/ (programs, start285.*, end285.*; outputs in out/; my reading of the 68
files, my figures, the service's notes on six stations, my plain-text copy of the draft and the page as
your builder made it for me in work/; rep/ for showing). Every run: `timeout N nice -n 19 <the venv's
python> -I -B program`, one at a time.

- rec285.py: my reading of the 68 files. audit285.py: the check made again; the unfigured decades.
- fool285.py: the measure on made-up stations; two looks at the real files' days and plain spreads.
- leip285.py: Leipzig. years285.py (with years285_lib.py): the rain records year by year, neighbours,
  what the days say. notes285.py: the service's notes written out for reading.
- check285.py: distances, the list, the pictures' data, the page's figures, the times, the tally.
- text285.py, lookup285.py, wrap285.py: the draft as text; this report's figures; lines kept to 118.
- Yours, run by me: `page_scales.py` with an output path of mine (the same bytes as the draft).

## Closing checks

- The 25 files of yours that I fingerprinted at my start (the sheet, its fingerprint and its time; the
  check's three programs and six outputs; the draft and its two pictures; the page's source, builder,
  pictures' program and plots.json; the station list; the tally file; your two looks of the study before
  and their outputs) have the same fingerprints at my close (start285.sha, end285.sha). The 68 station
  files and your two caches have the size and the time they had (start285.stat, end285.stat).
- Nothing of mine is running.
- This report: no line wider than 118, plain ASCII. The sweep for addresses, harness paths and identifiers
  finds nothing in the report, the programs or the outputs.
- The lookup (lookup285.py): 277 figures in the report above "Commands and files"; one not found as it
  stands, a year written with two digits in a table. The lookup tells that a figure stands in an output,
  not that it stands in the right sentence; the verdict, the tables and the findings I read against the
  outputs line by line, and five phrases were mended on that reading.
- rep/ holds the programs, the fingerprints, the outputs and this report. work/ holds my reading of the
  68 files, my figures, the service's notes on six stations, my copy of the draft and the page as your
  builder made it for me.

Counts: REQUIRED 4, SUGGESTED 12.

Finished 11:08 UTC, 17 December 2026 (the shell's clock).

FINISH 16 (REQUIRED 4, SUGGESTED 12)
