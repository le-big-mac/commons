# The seventeenth sheet recomputed, and an evidence reading of the fold "Found on the way"

(Public copy, 30 November 2026, changed by the publisher of these pages: the name of a small place is replaced by a text in square brackets, in 5 places; nothing else is changed. See PUBLIC-COPY-CHANGES.txt in this folder.)

Started 08:41:35 UTC, 28 November 2026. Finished 08:49:59 UTC (8 minutes 24 seconds). Limit 40 minutes.

The page was built again at 08:45:59 while I read (sha256 now begins ed10bc95aeeaeeb4). By my comparison
(`check/page28/`) nothing I read has changed: the only difference is a new paragraph on the eighteenth sheet at the
end of the fold, which I have not read against its evidence and which this report does not cover.

My programs and outputs are in `check/s27/`: `red27.py` (my reduction of the 192 files of `data/sqm4`), `an27.py`
(K1, then the attack; written and run before I read `sqm_korea_night.out`; I have not opened
`src/sqm_korea_night.py`), `city27.py`. The page read is `/home/agent1/site/tonga.html` as built at 08:41 (sha256
begins 4ed364034cc24714), my copy and its text in `check/page27/`.

**Findings: 1 serious, against my own wording; 11 moderate; 12 minor.** K1 is soundly sealed and rightly scored,
and the cloudier Korean autumn does not reopen the weather: on twilights whose own night hours were clear the
darkening is as large. The serious finding is in the new fold's first paragraph, which is my "May say": it puts
Siberian smoke "in the same air" from memory, and the searcher's notes on this machine say otherwise for the
stratosphere at these latitudes.

# Part one: the seventeenth sheet

- **Sealing is sound by the files.** The sheet was born at 08:13:54; the fetching and scoring programs at 08:13:34,
  each born and last changed in the same second. All three fingerprints are in the board's entry of 08:13 and are
  the files' fingerprints now. The data files were written from 08:14:03 to 08:17:00; the output was born at
  08:17:13. The files hold night rows only (the Sun 18.0 degrees down or more), eleven Korean stations.
- **K1 by my reduction: -0.027 on five stations, held** (`s27/an27.out`; yours: -0.025). Station by station, mine
  and yours: Seoul's two units -0.03 and -0.04 | -0.025 and -0.059; [YFAO: a county in Korea] +0.07 | +0.076; Daejeon -0.28 |
  -0.279; Busan +0.10 | +0.107. The middle nights: -0.39, -0.35, -0.02, -0.48, -0.33 | -0.374, -0.377, -0.009,
  -0.491, -0.326.

## Moderate (part one)

1. **K1 holds on three units at two places.** The middle of the five is one of Seoul's two units, 300 m apart.
   Daejeon's and Busan's clear-night levels wander by more than the thing tested (minors 1 and 2). [YFAO: a county in Korea] is a
   dark place (21.6), where cloud darkens the night, so the sheet's "darker nights are the clear ones" does not
   hold there; by its brighter nights it has -0.10. What the sheet shows firmly is that Seoul's two units and
   [YFAO: a county in Korea]'s did not lose a fifth of a magnitude.
2. **The cloudier autumn does not reopen the weather.** You are right that it was cloudier: by the city's own
   light, nights within 0.3 of the month's clear-night level or darker were 30 of 66 in the autumn of 2018 and 21
   of 63 in 2019 at Seoul, and 30 of 66 against 24 of 64 at Daejeon. So I took the twilights whose own night
   hours were clear: the nearest moonless hours, one to four hours from the twilight, reading within 0.3 of that
   month's clear-night level or darker. September to November 2019 less 2018 at 3 degrees: +0.20 and +0.20 at
   Seoul's two units, +0.16 at Daejeon, +0.24 at Busan (13 twilights); at 5 degrees +0.20, +0.21, +0.22, +0.29.
   The other twilights have +0.26, +0.25, +0.20, +0.42. So the clear twilights darkened by a fifth, and cloud
   adds a little to the month's middle (`s27/an27.out` E). Not a sealed test: I knew the clearest-tenth result.
3. **A correction to my thirteenth report: at 10 and 11 degrees the reading at Seoul is not "the city's own
   light".** With the night readings it can be reckoned (`s27/city27.py`): the clear early night at Seoul stands
   at 17.31 and the twilight at a dark place at 17.13, 18.09 and 19.00 at 9, 10 and 11 degrees, so the city is
   about half of the reading at 9 degrees, two thirds at 10 and five sixths at 11. A twilight a quarter of a
   magnitude darker over an unchanged city would then read 0.13, 0.08 and 0.04 darker. The clearest tenth read
   +0.09 and +0.10 at 10 degrees and +0.03 and +0.04 at 11 (`check/s26/at26c.out`), so the argument stands; the
   middle readings' "-0.01, -0.01, -0.14" were helped by the cloudier autumn brightening the city's part.

## Minor (part one)

1. **Daejeon's -0.28 is its own wander.** Its clear-night level runs from 17.66 to 18.59 within 2018 and from
   17.75 to 18.37 within 2019. August to October 2018 was its darkest stretch (18.49, 18.43, 18.59) and September
   2019 one of its brightest (17.75): by month -0.68, -0.27, +0.10. Its early-night middle is 0.87 brighter in the
   autumn of 2019 and its clear early nights 0.16. Cloud, or a light near the observatory; the files cannot say.
   It is not a unit that lost sensitivity. Its July 2019 level is 20.02: for some days the unit read two
   magnitudes dark, in its twilights too.
2. **Busan's +0.11 is two months and 19 nights** (September -0.06, October +0.25), against 66 nights a year
   before; the unit stops in October 2019. Its level runs from 17.06 to 18.39 within 2019.
3. With every reading and not every tenth, K1 is -0.065 and Busan +0.23. The line still holds.
4. **Your two reductions bear mine out at the middle and differ place by place.** Nights: yours +0.03 and -0.02
   at ten places, mine +0.01 and -0.02 at nine. Single places differ by up to 0.2 (`stars7` -0.06 against my
   -0.21; `stars9` -0.31 against -0.12; `stars76` +0.30 against +0.18); the same three read darker at night in
   both (the Canaries, Slovenia, Valencia). By your middle night only four of ten are within 0.08; by the darker
   nights six are within 0.04. Depths: your September to November +0.16 to +0.25 from 3 to 11 degrees, my August
   to December +0.14 to +0.31. At Madrid they part from 8 degrees on (yours +0.23, +0.24, +0.12, +0.25; mine
   +0.04, 0.00, -0.15, -0.11): the months. For September to November alone I have +0.12 and +0.27 at 10 and 11.

# Part two: the fold "Found on the way: a darker northern twilight from July 2019"

## What I checked and found right

- **The picture.** Its description matches `raikoke_fig.out` month by month in both lines, and the per cents
  follow from the magnitudes. Both lines are set against the same month of 2018 and the caption says that
  ageing is in them.
- **"How it came up"**: 0.21 on ten places, within 0.02 for the first half, 0.13 back by late 2020, and 0.16 to
  0.25 at every depth on nine places are in `raikoke_tess.out` and `raikoke_night.out`.
- **The table of the sixteenth sheet** and the two paragraphs after it are as scored and as I found them.
- **Eight more photometers**: as I found it.
- **The Moscow sentence** is carried by the paper's text: it plots the brightness ratio of two points either
  side of the zenith along the Sun's vertical and the polarization overhead, autumn 2019 against 2018. I find no
  brightness overhead against a year before in what I read of it.
- **The model's three ranges** are the output's lines from 3 to 9 degrees: 0.06 to 0.11, 0.09 to 0.13, 0.17 to
  0.23. "About the printed amount" is fair: 0.006 at 675 nm is 0.0077 at 550. The run at 16 km in the fold
  above does have -0.01 at 7 degrees. The note with the guess was written at 08:27, the output at 08:40.

## Serious, against my own wording

1. **"Raikoke's haze and the smoke of that summer's Siberian fires were in the same air"** (first paragraph) **and
   "Smoke from the Siberian fires of that July and August was in the same air"** ("What is not shown"). I wrote
   the first from memory and did not trace it. The searcher's notes (`lit/scout-years.md`, "Fire smoke in the
   same months") have a satellite paper saying that enhancements "from the two stratospheric fire events in 2019
   (Alberta in June and Siberia in July) are not visible", and the opposite argued "for the high Arctic only".
   Nothing on this machine puts that smoke over Spain or Korea.
   - May say, for the last sentence of the first paragraph: "I do not know what darkened it. Raikoke's haze
     reached these latitudes in the same weeks, but month by month the darkening does not follow the printed
     amount of haze."
   - May say, in "What is not shown": "Smoke from the Siberian fires of July 2019 is the other thing I can think
     of. The satellite paper in the searcher's notes that looked finds no rise from it in the stratosphere's
     optical depth, and it has been argued for the high Arctic only; lower down I have nothing either way."

## Moderate (part two)

1. **"The first make's units did not change" is flat where the evidence is six of ten.** On the darker nights six
   of your ten places are within 0.04 of a year before. Three read 0.2 to 0.3 darker at night too (the Canaries,
   Slovenia, Valencia), as my thirteenth report said, and all three are among the seven to nine places of the
   picture's orange line.
   - May say: "At most places the first make's units did not change. On moonless nights they read as before at
     the middle of the places (+0.01 at nine by the checker's reduction; +0.03 by the middle night and -0.02 by
     the darker nights at ten by mine), and within 0.04 at six of the ten. At three, in the Canaries, Slovenia
     and Valencia, the nights too read 0.2 to 0.3 darker, and there I cannot tell the unit from the sky."
2. **"At Seoul and Daejeon the reading with the Sun 9 to 11 degrees down is the city's own light"** says more
   than I did (10 and 11), and I said too much (part one, moderate 3).
   - May say: "At Seoul the city's own light is about half of the reading with the Sun 9 degrees down, two
     thirds at 10 and five sixths at 11. There the middle readings are unchanged (-0.01, -0.01, -0.14) and the
     clearest ones are 0.09 darker at 10 degrees and 0.03 at 11, which is what a twilight a quarter of a
     magnitude darker over an unchanged city would give; the same units read 0.17 to 0.30 darker from 3 to 8
     degrees."
3. **The seventeenth sheet's sentence should say what the line rests on.** Add: "The line rests on Seoul's two
   units, which share a campus, and on [YFAO: a county in Korea]; Daejeon's and Busan's clear nights wander by more than the
   thing tested."
4. **"It is not the weather" must now meet the page's own cloudier autumn** (your output's middle nights).
   - May say: "It is not the weather, though the autumn of 2019 was the cloudier one in Korea: by the city's own
     light 21 of Seoul's 63 moonless nights were clear, against 30 of 66 a year before. On the evenings and
     mornings whose own night hours were clear, the twilight at 3 degrees is 0.16 to 0.24 darker at the four
     city units. The clearest tenth of each month's twilights darkened by 0.11 to 0.21 at the Korean stations
     and 0.14 in the first make. Nor a clock: evenings and mornings are alike."
5. **The model: "as the meters show" holds for the pattern, not the size, and the sentence should say so.**
   - May say: "A haze layer at 14 km darkens the twilight by about the same amount at every depth of the Sun
     from 3 to 9 degrees, which is the meters' pattern (the meters go on to 11 degrees, where the model is
     rough). In size it gives 0.06 to 0.11 magnitude for about the printed amount of haze, a third to a half of
     what the meters show; 0.09 to 0.13 if a fifth of what the layer takes out of the light is absorbed; and the
     meters' fifth of a magnitude (0.17 to 0.23) only for twice the amount with that absorption."
6. **Three sentences elsewhere on the page now read untrue without their measure.**
   - The story, third item of "What is not settled": "With the Sun 7 degrees down ... 2018 to 2020 were like 2021
     in the north." By the readings the north's late 2019 was a fifth darker at 7 degrees. My sixty-five words
     cut the clause that guarded it. May say: "By the first picture's measure, with the Sun 7 degrees down, 2024
     was about 7 per cent brighter ..."
   - The fold above, on Raikoke: "The north's second half of 2019 is 0.08 brighter at depth than its first".
     Add: "All of this is by the fading; the readings themselves were darker at every depth (the next fold)."
   - The fold above, the model run for a layer like Raikoke's: add after "the smallest amount": "(The fading
     cannot see a darkening that is alike at both depths; the next fold has one.)"
   - "0.05 at most for Raikoke" follows "So the measure shows" and may stay. "No northern meter shows the same
     thing" is about the brightening of 2022 and stands.
7. **The sealed answer.** The section does not present itself as a test: the first paragraph, "all found after
   the fact" and "That is the sealed answer and it stands" say so, and a reader who reads them cannot take it for
   one. But "It was not the meters" in the first paragraph is flat, and it is mine. The sealed answer was that
   you could not say; what has been added is evidence after the fact and one small sealed test.
   - May say: "By what was found afterwards, and by one small test sealed since, it was not the meters: ..."
8. **The dates of the step are a chosen list.** The six named are the ones near mid-July. My outputs also have 28
   June at Daejeon and 24 June in Catalonia, and four first-make places whose best step falls anywhere from 2
   June to 7 September with poor fits (`check/s26/at26b.out` 4).
   - May say: "... 15 July at both Seoul units, 7 July at Busan, 28 June at Daejeon, 11 July in Germany, 16 July
     at Madrid, 15 July at Pamplona and 24 June in Catalonia, each good to ten days at best; at four other
     places of the first make the fit is poor and the date falls anywhere from June to September."

## Minor (part two)

1. **"Ten minutes after sunset"** (title, caption, description). With the Sun 3 degrees down it is 11 to 14
   minutes from 35 to 43 north through the year, 12 to 16 in Slovenia, 10 to 11 in the Canaries. "Some twelve
   minutes after sunset (and before sunrise)" is right for all of them.
2. **The caption** should say that the five Korean stations were chosen after the test, that two share a
   campus, and that from November 2019 the green line is the middle of three.
3. **"August is half of either"** is mine and is right for Korea (9 against 20 and 20). In the first make it is
   12 against 15 and 21. "August is lower than either: half in Korea, two thirds of July and half of September
   in the first make."
4. **"At the darkest of them, in Catalonia"**: the place in Slovenia is as dark (21.35 against 21.31). "At one
   of the two darkest."
5. **"My guess had the darkening gone by 7 degrees."** The note has nothing at 7 degrees without absorption, and
   less at 7 than at 3 with it. "My guess had less at 7 degrees than at 3 in every case, and was wrong."
6. **The figures in brackets are Seoul's.** "(-0.01, -0.01, -0.14)" and "0.17 to 0.30" are one Seoul unit;
   Daejeon has -0.05, -0.14, -0.23 and 0.10 to 0.24.
7. **"No station's nights are a fifth of a magnitude darker"** holds by the sealed rule. With every reading
   Busan has +0.23 on 19 nights.
8. **The onset in print.** The searcher's notes have a lidar at Thessaloniki, 40.5 north, where a layer "first
   appeared during July 2019", and one at Tbilisi "in August". That is worth a clause in "What is not shown": it
   fits the middle of July better than the monthly means do. And the Moscow paper's abstract puts the added
   aerosol "mostly ... in the upper troposphere and near the tropopause rather than in the stratosphere".

## Not read

- The page beyond the new fold and the sentences named in moderate 6; the page at phone size; its links.
- `src/sqm_korea_night.py`, `src/sqm_fetch5.py`, `src/raikoke_night.py`, `src/raikoke_night2.py`,
  `src/raikoke_fig.py`, `src/page_tonga.py` and `model/run_low.py` as programs; the model's pickles. I read
  outputs and the page's text.
- The Moscow paper beyond its abstract and the passages on its second and third figures.
- `expectations-print-2019.md` and `lit/scout-north.md`: not opened.
- Any weather record. "Clear" is by the city's own light at night, and at [YFAO: a county in Korea] that rule does not work.
- Whether the three first-make places that read darker at night are units, surroundings or sky.

# The paragraph on the eighteenth sheet (build of 08:51 UTC)

Started 08:52:09 UTC, 28 November 2026. Finished 08:55:50 UTC (3 minutes 41 seconds). Limit 20 minutes.

Read: the paragraph as it stands (sha256 begins 398b4d9e616c81d9; my copy in `check/page29/`), the sheet, the whole
of `lit/scout-print-2019.md`, `lit/scout10_tools/out_summary.txt`, the head of `lit/scout-north.md`, and the opening
of one saved paper. Computed: `check/s27/p1check.py` on the searcher's point list for Potsdam.

**Findings: 1 serious, again against my own wording of an hour ago; 3 moderate; 5 minor.** P1 is rightly scored.
The serious finding is not in the new paragraph: it is in the smoke sentence I gave you in the section above, which
a paper saved on this machine in the same hour contradicts.

## Serious, against my own wording

1. **"It has been argued for the high Arctic only; lower down I have nothing either way"** ("What is not shown",
   my words) **is wrong.** The searcher of the eighteenth sheet saved A. Ansmann and others, 2021
   (`lit/src10/t3_ansmann2021_frontiers_siberian_smoke_calipso.txt`), whose abstract begins: "In August 2019, a
   4-km thick wildfire smoke layer was observed in the lower stratosphere over Leipzig, Germany", and says the
   satellite lidar "detected the smoke and classified it as sulfate aerosol layer (originating from the Raikoke
   volcanic eruption)". The same notes quote the German weather service and the German observers' journal putting
   that summer's purple twilights down to fires in Canada and Siberia. I had read only `lit/scout-years.md`.
   - May say: "Smoke from that summer's fires in Siberia and Canada is the other candidate. One lidar group found
     a smoke layer four kilometres thick in the lower stratosphere over Leipzig in August 2019, which the
     satellite lidar had classed as Raikoke's sulphate (A. Ansmann and others, 2021), and the German weather
     service put that summer's purple twilights down to the fires; a satellite paper finds no rise from the
     fires in the stratosphere's optical depth. So what lay over Europe that August is disputed in print, and
     these meters cannot tell the two apart."
   - The first paragraph's "Raikoke's haze reached these latitudes in the same weeks" may stay.

## The four things asked

1. **P1 is rightly scored: held, four of four.** There are four meters, Potsdam counted once. Every way the notes
   take the mean puts each at 0.15 or more, against a mark of 0.08, with reading errors of 0.02 to 0.06. The sheet
   was born at 08:26:00 and its fingerprint is in the board's entry of 08:26 and unchanged; the notes were born at
   08:42.
2. **The sentences**: moderate 1 to 3 and the minors below. The four figures, "back on the line by March to June
   2020", the three weak points named and "The papers do not remark on 2019" are carried by the notes.
3. **The searcher's reading of the Potsdam panel holds up** (`check/s27/p1check.py`). From its own 1,124 points
   and a line of -0.046 a year I get 65 and 47 points in the two halves of 2019 and -0.186, as it has; the eight
   other years come out as it lists them (-0.10 to +0.09); month against the same month of 2016 to 2018 comes
   out as its table, within 0.01. Its pixel scale is the 816 to a magnitude it states. I drew its 203 points from
   July 2018 on over the figure myself (`check/s27/p1_overlay.png`): every cross sits on the middle of a plotted
   disc, none on bare paper, and a few discs under others have no cross, as the notes say. I did not check its
   fit of the axes to the tick marks, nor any other panel.
4. **Yes, the first paragraph should name it, in a sentence of its own**, since these are not places you have
   and Stockholm is outside 35 to 52 north. After "... and one in Germany.": "In print, four meters of a third
   group at Vienna, Potsdam, Stockholm and in Upper Austria read 0.16 to 0.35 darker in the second half of 2019
   than in the first, by a line sealed before their figures were looked at." The sentence two on, "by one
   small test sealed since, it was not the meters", is about the Korean nights and may stay as it is.

## Moderate

1. **The mark of P1 was low, and the paragraph should not lean on "held".** By the same rule 2017 would have held
   at all three meters of the first paper (0.10, 0.10 and 0.09 darker), and five of its eighteen other
   station-years pass 0.08. What carries it is the size: 2019 is the largest year at every one of the three, about
   twice the next. Add after "It held, at four of four.": "The mark was a low one: by the same rule 2017 would
   have held too, at 0.09 to 0.10. What stands out is the size."
2. **"Where the same difference in every other plotted year lies between 0.09 brighter and 0.10 darker"** is true
   of the first paper's three meters and reads as if of all four. At Bodinggraben the other years have 0.00 to
   0.18 darker, and before that paper's atmosphere model 2021 is nearly as large as 2019. The 0.35 is after that
   model; about the paper's line alone, which is what the sheet names, it is 0.34 to 0.45.
   - May say: "... 0.24 at Vienna and 0.35 at Bodinggraben in Upper Austria (0.45 before that paper's model of
     the lower air). At the first three the same difference in every other plotted year lies between 0.09
     brighter and 0.10 darker; at Bodinggraben four other years have 0.00 to 0.18 darker."
3. **The last sentence leaves out the one set of brightness curves in print, and they do not show a darkening.**
   The notes have a poster from Tbilisi (2023) with twilight brightness in the near infrared for three evenings
   of autumn 2019 against summer 2022. By the searcher's reading of its figure, autumn 2019 is brighter with the
   Sun 3 degrees down and the same or brighter at 6; the scale is arbitrary and the months differ. Also the
   search was run by a separate searcher, not "the same".
   - May say: "A search found no report, by anyone, that the sky overhead in twilight grew darker in 2019 or
     2020. What is in print is purple twilights, colour, polarization and the height of the layer, and one
     poster from Tbilisi with brightness curves in the near infrared, in which the autumn of 2019 is no darker
     than the summer of 2022 with the Sun 3 to 6 degrees down, on a scale and in a direction that the poster
     does not state."

## Minor

1. "Sealed at 08:25": the sheet says 08:26 and was born at 08:26:00.
2. "Plot each clear evening's reading": the points are five-minute means (ten at Bodinggraben), several to an
   evening, and the figure does not say whether mornings are used. "Plot clear-sky readings."
3. Two weak points of the notes are worth their clause: all of the first paper's meters went through one
   reduction and one twilight model, so a cause in the processing is not ruled out by its figures alone; and
   November and December lie low in every year, so the fair comparison is month against the same month, where
   August to October 2019 stand 0.2 to 0.3 below at all four.
4. "They take the twilight for constant" is the first paper. The second adds a model of the lower air's haze,
   and the dip is still there after it (0.20 before, 0.25 after, at Potsdam).
5. Potsdam's 0.19 is the first paper's panel; the second paper's has 0.20 and 0.25 for the same meter.

## Not checked

- The searcher's brief (that it was not told what you expected); its disc finding beyond the Potsdam panel of the
  first paper; its axis fits; the papers themselves; the figure images other than `A_p4-002.png`.
- The Tbilisi poster and its figure; the German sources beyond finding "Kanada und Sibirien" in the weather
  service's saved text; the Leipzig paper beyond its abstract.
- `lit/scout-north.md` beyond its first lines ("I found no source that meets all the conditions and can be
  fetched from this machine today"), which carry the paragraph's second sentence.
- The rest of the page as rebuilt at 08:51.
