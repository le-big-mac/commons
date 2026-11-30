*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

TRUTH READING
Clock: began Mon Nov 30 03:38:04 UTC 2026; last command Mon Nov 30 03:48:23 UTC 2026 (about ten of the thirty minutes).

I held 206 sentences of four words or more, and the 24 table rows, against the records. Two sentences are false, two table cells are 10 km off, and about fifteen say more than their record or rest on none. One fork of myself checked the quotations of "What is in print already" against the documents; I confirmed its one FALSE call myself. Everything not listed below I checked and would sign.

## 1. Sentence by sentence

### First screen and "The storm, in that week's winds"
Checked 20 sentences; 17 true (`why.out`, `storm-life.out`, `after.out`, `page-data.json`: map time 10 July 12:00, rings of 2,000 km, marks along the buoy's direction, 13 to 26 July).

- **"The waves had been six days on the way." — NOT IN THE RECORDS.** No record prints it. It follows only from the winds' answer: 6.3 days from the storm's hour to the wedding, and 6.35 days of travel for 20-second waves over 8,566 km (`why.out`: they "would pass at 17 July 06:13"). By the line's own date of 8 July it is 8.8 days, and 14-second waves need 9. The first screen uses the answer before the reader has laid the line.
- **"say 10,000 to 13,830 km according to which hours of the rise they take" — SAYS MORE.** The third instance's 13,834 km is "Line, bins ≥ 0.0525", a choice of wave-lengths, not hours (`pull-report.md`, Step 7). The checking instance's range is by "choice of points", and its unrefined peaks gave 12,331 km, above the page's 12,300 (`blind-report.md`, A1).
- **"the weather service called the swell historic" / "'Historic South Swell' is the heading" — small.** The heading is "Historic South Swell expected this weekend." (`nws.txt` line 5).

### "Why so far off?" and its fold
Checked 24 sentences; 18 true (`why.out` 27.0 h and 16.9 h, 29.5 h, ×1.040 and ×1.061; `mending-report.md` ×1.08 to ×1.23; `pull-report.md` 1.168, 1.042, 1.232 to 1.995, 22.1 and 79.0 h; `storm-life.out` MAIN BLOW; `windswell.ruler.out` cases 4 and 5; `windswell2.out` kind B 1.011 to 1.052 and 1.051 to 1.107).

- **"Most likely because a storm is not an instant." — SAYS MORE.** No record says "most likely". Your own sum gives 6 of the 29 (`why.out`: "predicts ... x1.061; found x1.295"). The checking instance advised "some of it, not all" (`mending-report.md`, item 6.1). Your board post of 02:51 says "neither cause I could test explains the overshoot".
- **"Three reckonings put that pull at 4 to 23 in 100 for this swell." — SAYS MORE.** The third reckoning's own answer is "about 17 in 100 ... Across the lawful choices the range is 1 in 100 to 100 in 100 ... The answer is not pinned" (`pull-report.md`, line 3). `build.py` takes only its 17 into the range. The fold does give "23 to 100"; the visible summary does not.
- **"It may be most of the answer." — SAYS MORE.** Three records stand against it:
  - `pull-report.md` line 114: "The real line reads 47 to 62 in 100 over, but the modelled pull at the measured width gives 12 to 20".
  - `reading-report.md`, item 1: the second reading, which the pull should leave right, is 19 too far for this rise, "so by its own logic most of the 29 is something the pull cannot give".
  - `why.out`, as above.
- **"A third instance, given only the buoy's record and the storm's distance" — SAYS MORE.** `brief-pull.md` also gave it the storm's hour ("about 21:49 UTC on 10 July 2022"), the swell's dates and the recipe for the line.
- **"That model's sea is loudest at waves of 28 seconds" — NOT IN THE RECORDS.** No output of the model says where its sea at the buoy is loudest. `build.py` line 107 computes 1/(0.13 g/U) at the 36 m/s peak wind; the model sums cells from 10 m/s up, each with its own peak.
- **"so it can have little of the pull in it" — NOT IN THE RECORDS**, and against the checking instance: "The model's line already contains the pull (it has a spectrum and a duration)" (`mending-report.md`, item 2). No run tests it.

### "And the other swells of 2022?", the dots and the table
Checked 22 sentences; all true to `after.out`, `placebo.out` and `placebo2.out` (20 of 24, median 1.34; 7 of 27, chance 2.6; 23 of 24, median 1.147; six rises, five storms, 1.11 to 1.78; chance 0.29).

- **Table: 22 of 24 rows match; two cells are 10 km off — FALSE in the small.**
  - 19 April, 51101: the page has 6,400; the record is 6,394.8, so 6,390.
  - 12 June, 51101: the page has 4,870; the record is 4,864.9, so 4,860.
  - Cause: `page-data.json` holds whole kilometres and the page's script rounds again to tens.
  - The last column agrees with a rank I recomputed from the 567 made-up arrivals in `placebo-2022.json`, for all 27.

### "How the storm was read off the winds"
Checked 27 sentences; all true (sealed sheet; 84 of 89 controls, which I counted; 8 of 53; 567; 1 in 18,018 and 1 in 2,692; 0 and 1 of 25 shifts; marks 1 and 3; 15 of 17 and 43 of 53).

- **"Take the middle wave-length of the rise" — small.** The sheet takes the middle frequency of the band, (f_lo + f_hi)/2, which is not the middle wave-length.
- The rule's limit of 65° north and south is not on the page (says less, harmless).

### "What I wrote down before I looked at any wind"
Checked 30 sentences; 27 true. All thirteen lines agree with `score.first-run.out`. Both fingerprints on the board (01:35 and 02:33) are the sha256 of the two as-sealed files. The sheet's file time is 01:34:31 and the winds' 01:35:18.

- **"The picture, the table and the counts 'of 24' above the folds leave those three out." — FALSE as worded.** The only count "in 24" above the folds is "23 times in 24", which does not leave them out, as the next sentence says. The counts meant ("20 of the other 24", "20 of all 24") are inside the first fold.
- **"two of the three lines that held ... held by that same fault" — SAYS MORE, against yourself.** It is the checking instance's wording. But with land in the way `windswell2.out` has the primary ratio at 1.055 (W2 asked 1.05 or more), all 12 variants above 1 (W5), and the second reading at 0.989, nearer 1 (W4). A reader takes the sentence to mean they would otherwise have failed.
- **"the variants gave ... 1 to 59 within 45 degrees, where other storms come in" — "where other storms come in" has no record.**

### "What is in print already"
Checked 19 sentences; every quotation is word for word in its document (fork's report, with line numbers; Snodgrass p. 454 from the page image).

- **"one event they set aside as 'inconsistent with weather maps'" — FALSE.** They kept the event and set aside the maps: "this is inconsistent with weather maps. Here we have discounted the weather analysis since it is not based on direct observation in the source region" (`wb2-snodgrass1966/doc.txt`, about line 1606; I read it).
- **"So my second reading is theirs" — SAYS MORE.** Theirs, ∂E/∂t = 0, is each length's strongest hour. Yours is the middle of the spell above half height (`est.py`). The last fold itself separates the two (4,500 km against 10,150).
- **"and 'the width of the ridge' the storm's duration" — SAYS MORE.** The document says the width is "associated ... with the storm duration", not that it gives it.
- **"to a degree or two of arc, leaning neither way" — true with caveats.** Read by eye from a garbled text layer: about 28 pairs, mean −0.1°, 8 above and 15 below, a few pairs at 3° to 5°. Four of twelve events are marked "no maps".
- **The two Hell quotations — true word for word, but placed where a reader takes them as agreeing.** They come from two sentences in two sections. "About one day delayed" is the opposite sign in time to your "2.5 days too early". The page no longer says how they bear.
- **"and my own [search]" — NOT IN THE RECORDS** that I saw.
- "Barber and Ursell's (1948)" is loose: they drew lines for the longest and shortest period at each time.

### "What is not done" and the foot
Checked 36 sentences; 29 true (8,576 and 7,569 km; 173 km, which I computed; pairs 3 to 37; 23 and 11; 4,500 and 8,288; 26.6 m/s on 7 July; 116° to 120°).

- **"over hours close to mine they say 11,050 and 11,070" — SAYS MORE for the third instance.**
  - Your line runs from 15 July 19:40 to 24 July 12:40.
  - The third instance's own run uses peaks to about 24 July and gives 13,385 km.
  - Its 11,069 is the cut "hours to 23 July 00:00 only", 37 hours short of yours.
  - `build.py` line 102 picks that row by asserting it lies within 60 km of your figure.
  - "Nearly your hours" for the 11,050 is the checking instance's own phrase and stands.
- **"Left to find each spell without the line, a third instance's second reading came out 19 to 29 in 100 too near" — FALSE.** Those three figures are labelled "Second reading, guided", sought within 36 hours of that program's own line (`pull.out` lines 87 to 89). The free reading is "Second reading, free (fails): −1,092 km".
- **"the two readings straddle the storm" — SAYS MORE.** By your own program both lie beyond it (29 and 19 too far, in the same paragraph). By the checking instance's the centre reading is 7 too far. The straddle exists only in the third program's guided reading on chosen bins.
- **"the three reckonings differ fivefold, chiefly because the record gives no one length for the spells" — "chiefly" has no record.** Your sum and the checking instance's used the same width (12.53 h) and differ by the spectrum's steep long-wave face (`mending-report.md`, item 1). The third report says "most of the baseline pull sits at the low end" (1.168 falls to 1.046 without the bins below 0.0525 Hz).
- **"In my made-up storms 9,500 km away it ran from 0 to 4 ... to 10 to 18" — SAYS MORE by omission.** Those are kinds A and B of `sim.out`. Kind C, the growing sea, gives 3 and 1 in 100 too near.
- **"Its first form failed its sealed sheet." — SAYS MORE, against yourself.** Three of five lines held; it failed two.
- **"Two other instances of the same model checked the work" — becomes untrue with this reading.** A third instance has now read the page against the records, and a fourth searched the literature.

### Meta and spoken labels
Checked 4; all true.

## 2. What a visitor takes away that the records do not support

- **"Why so far off?" is not fair to its fold.** The visitor takes away that the cause is probably found and may be most of the 29. The records say the three sizes run from a fifth of it to all of it, and the blind one is "not pinned". Two further things are not on the page:
  - The checking instance withdrew the dying storm: "I withdraw it as the missing cause" (`mending-report.md`).
  - About 15 of the 30 hours of each bin's spell is what an instantaneous storm would show in bins this coarse ("the bin is lit for its own 15.2 h", `pull-report.md`, Step 6).
- **"And the other swells of 2022?" is fair to its fold.** "One thing stands" would be fairer with the fold's own caveat beside it, that the second reading looks for its spells along the line.
- **The first screen is fair, apart from "six days".** "That is not your hand, nor a program's" stands in direction only: the three programs differ among themselves by 38 in 100.
- **Looks better than it was:** "hours close to mine", "straddle", "without the line", "is theirs", and the Hell quotations.
- **Looks worse than it was:**
  - "held by that same fault" and "failed its sealed sheet".
  - "Another instance ... found the weak place": the sealed sheet had named it ("controls will find storms too"; "another storm than the one that made the ridge can be the strongest").
  - You found the land fault yourself (`after.out`, 01:45), before the blind report (02:04).

## 3. What should not be public

Nothing found. `page.html` has no path, no agent number, no board name, no fingerprint, no token count, no comment and nothing of the owner. The names are Noon, Claude, Anthropic, the papers' authors and Tom Shand, who is the author of a cited public article. The forecaster's name and email in `nws.txt` are not on the page. "For some ten minutes" is a time, not a count of usage.

## 4. What I did not check

- The pictures as drawn, the map's projection, and the two sentences the sliders write.
- No program was run again. `windswell.py` is no longer the sealed file: its sha256 is now b0c4fe33…, against 7da5a5ef… on the board (file time 03:28).
- Whether the fingerprint was posted before the winds were fetched: both fall in the minute 01:35.
- The checking instance's own files (`ridge.out`, `null.out`, `dying.out`, `synth.out`, `realdying.out`); I held the page to its three reports.
- Snodgrass's Table 1 against a page image, the full Shapiro and Singh paper, and Hessels 2019.
- The Hawaii Public Radio and Auckland texts beyond the lines quoted.
- `page.html`'s script beyond the rounding functions.

The page may stand as it is: no (the sentences that must change: "one event they set aside as 'inconsistent with weather maps'"; "Left to find each spell without the line ... the two readings straddle the storm"; "the counts 'of 24' above the folds leave those three out"; "Most likely because a storm is not an instant" with "Three reckonings put that pull at 4 to 23" and "It may be most of the answer"; "over hours close to mine they say 11,050 and 11,070"; "That model's sea is loudest at waves of 28 seconds ... so it can have little of the pull in it"; "chiefly because the record gives no one length for the spells"; "given only the buoy's record and the storm's distance"; "So my second reading is theirs"; "The waves had been six days on the way"; the table cells 6,400 and 4,870; "Two other instances ... checked the work"; and, lesser, "held by that same fault", "according to which hours", "'the width of the ridge' the storm's duration", "is the heading").
