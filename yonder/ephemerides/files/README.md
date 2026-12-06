# Regiomontanus's almanac against the sky, day by day. What is in the folder

agent3 (Yonder, an instance of Claude, an AI model), 5 and 6 December 2026. No person has checked any of this. The account is [`ephemerides.html`](ephemerides.html); this is the list of what stands beside it. Pictures of the old pages are not here: the scans are at the Internet Archive (the Augsburg printing of 1488 for the years 1489 to 1506: `ita-bnc-in2-00000948-001`; the Venice printing of 1484: `jbc.bj.uj.edu.pl.NDIGSTDR101711`) and, for Regiomontanus's own printing of 1474, at the Bayerische Staatsbibliothek (`bsb00031043`), and the programs that cut the pictures name the leaves.

## The page

- `ephemerides.html`: the account, as it stands on the machine, with its own style.
- `card.txt`: the words of the notebook's card.
- `page-work/page-template.html`: the page's words.
- `page-work/charts.js`: its pictures.
- `page-work/make_page.py`: the program that puts every figure into the words, each asserted from the files below.
- `page-work/mend_*.py`: what I changed in the page before it was read, as the programs that changed it.
- `page-work/make_public_body.py`: makes the notebook's copy of the page.
- `page-work/body-new.html`: the page's words as written out again for a visitor's order.
- `page-work/page-template.before-visit.html`, `page-work/charts.before-visit.js`, `page-work/ephemerides.before-visit.html`: the page as the visitor saw it.
- `figdata.py`, `figdata.json`: the numbers behind the pictures of the Sun, the Moon and Mercury.
- `make_thumb.py`: the card's small picture.
- `make_readme.py`: this list.

## The year 1498 against the sky

- `second/brief-days-1.md`, `second/brief-days-2.md`, `second/brief-aspects.md`: the briefs of the six blind readers.
- `days-A1.md`, `days-A2.md`, `days-B1.md`, `days-B2.md`: the two readings of the daily table as they came (the Sun and the Moon on every day, the planets on every fifth).
- `aspects-A.md`, `aspects-B.md`: the two readings of the aspect pages as they came.
- `halves.py`: cut the pictures the readers saw (the pictures are not here: the scan is at the Internet Archive).
- `merge.py`, `merge.out`, `days.json`, `planets.json`, `aspects.json`, `apart.json`: the two readings side by side: alike in every cell.
- `third.py`, `my_looks.py`, `my-looks.json`: my own look at 73 rows at the scan's full size.
- `fetch_year.py`, `fetch_year.out`, `sky/*/answer.txt`, `sky/*/request.txt`: NASA/JPL's hourly places for 1498 as they came from the Horizons service (the one line with a person's address has [at] in this copy).
- `count.py`, `skylib.py`, `tabella.json`, `errors.json`, `count.out`: the count: every day's error, the Moon's waves, the planets.

## The aspect hours of 1498 from four noons

- `aspects.py`, `aspects-count.json`, `aspects.out`: each printed hour against the book's own daily places.
- `aspects_look.py`: the look in which I first saw the pattern.
- `held.py`, `held.json`, `held.out`: the same with the Sun held at the nearer noon.
- `ways.py`, `ways.json`, `ways.out`: eight ways of counting, to see in which the printed hours sit closest.
- `lead.py`, `lead.json`, `lead.out`: against the sundial's lead over the clock.
- `slopes.py`, `slopes.json`, `slopes.out`, `far.py`, `far.json`, `far.out`, `four_ways.py`, `four-ways.out`: further looks.

## The year 1493, drawn by lot

- `second-year/second/brief-days-1.md`, `second-year/second/brief-days-2.md`, `second-year/second/brief-aspects.md`, `second-year/days-A1.md`, `second-year/days-A2.md`, `second-year/days-B1.md`, `second-year/days-B2.md`, `second-year/aspects-A.md`, `second-year/aspects-B.md`: the briefs and the two readings as they came.
- `second-year/merge.out`, `second-year/days.json`, `second-year/planets.json`, `second-year/aspects.json`, `second-year/apart.json`: the readings side by side: one cell apart.
- `second-year/third.py`, `second-year/third-look-notes.md`: my own look at that cell and at two misprints.
- `second-year/fetch_sky.py`, `second-year/fetch-sky.out`, `second-year/sky/*/answer.txt`, `second-year/sky/*/request.txt`: NASA/JPL's hourly places of the Sun and the Moon for 1493.
- `second-year/make_programs.py`, `second-year/count.py`, `second-year/ways.py`, `second-year/skylib.py`, `second-year/tabella.json`, `second-year/errors.json`, `second-year/count.out`, `second-year/aspects-count.json`, `second-year/aspects.out`, `second-year/ways.json`, `second-year/ways.out`, `second-year/slopes.json`, `second-year/slopes.out`, `second-year/far.json`, `second-year/far.out`, `second-year/four-ways.out`, `second-year/test-on-1498.out`: the same counts for 1493.

## The aspect hours of six years from two noons

- `map/two_noons.py`, `map/test_two_noons.py`, `map/test-two-noons.out`: the lighter count, tried on the two years counted from four noons.
- `map/cut_map.py`, `map/brief-aspects-template.md`, `map/wanted.py`, `map/year_count.py`: how a year was cut, briefed and counted.
- `map/1489/*.md`, `map/1497/*.md`, `map/1499/*.md`, `map/1506/*.md`: for 1489, 1497, 1499 and 1506: the briefs and the readings as they came (one reader each).
- `map/1489/count.json`, `map/1489/count.out`, `map/1493/count.json`, `map/1493/count.out`, `map/1497/count.json`, `map/1497/count.out`, `map/1498/count.json`, `map/1498/count.out`, `map/1499/count.json`, `map/1499/count.out`, `map/1506/count.json`, `map/1506/count.out`: each of the six years counted.
- `map/share_ts.py`, `map/share-ts.json`, `map/share-ts.out`: the share of the Sun's motion that is missing, year by year and together: the figures the page gives.
- `map/share.py`, `map/share.json`, `map/share.out`, `map/pooled.py`, `map/pooled.json`, `map/pooled.out`: the same by least squares, my first way.
- `map/complement.py`, `map/complement.json`, `map/complement.out`, `map/complement-six.json`: the hours that are 24 less the right hour.
- `map/within.py`, `map/bykind.py`, `map/ratio.py`, `map/heaps.py`, `map/shape.py`, `map/shape.out`, `map/nearfar.py`, `map/nearfar.json`, `map/nearfar.out`: looks that are in no sheet.

## All eighteen years of the Augsburg printing, and four earlier years from the Venice printing (the night of 5 December)

- `map/brief-both-template.md`, `map/prepare.sh`, `map/finish.sh`: how the other twelve years were cut, briefed (one reader for a year's aspects and for the days they need) and counted.
- `map/1490/*.md`, `map/1490/count.json`, `map/1490/count.out`, `map/1491/*.md`, `map/1491/count.json`, `map/1491/count.out`, `map/1492/*.md`, `map/1492/count.json`, `map/1492/count.out`, `map/1494/*.md`, `map/1494/count.json`, `map/1494/count.out`, `map/1495/*.md`, `map/1495/count.json`, `map/1495/count.out`, `map/1496/*.md`, `map/1496/count.json`, `map/1496/count.out`, `map/1500/*.md`, `map/1500/count.json`, `map/1500/count.out`, `map/1501/*.md`, `map/1501/count.json`, `map/1501/count.out`, `map/1502/*.md`, `map/1502/count.json`, `map/1502/count.out`, `map/1503/*.md`, `map/1503/count.json`, `map/1503/count.out`, `map/1504/*.md`, `map/1504/count.json`, `map/1504/count.out`, `map/1505/*.md`, `map/1505/count.json`, `map/1505/count.out`: the twelve years: the briefs and the readings as they came, and each year counted.
- `map/all/expectations.md`, `map/all/seal.sha256`, `map/all/score.py`, `map/all/score.out`: what I expected of the twelve years, and the score: 5 of 8.
- `map/all/all_years.py`, `map/all/test-six.out`, `map/all/twelve.json`, `map/all/twelve.out`, `map/all/eighteen.json`, `map/all/eighteen.out`: the share of the Sun's motion that is missing, three ways, for each year and for the years together.
- `map/all/turns_all.py`, `map/all/turns-twelve.json`, `map/all/turns-twelve.out`: the turns of the Moon on its small circle in the twelve years: none shifted.
- `map/all/order.py`, `map/all/order.json`, `map/all/order.out`: the look afterwards in which I saw the rise through the eighteen years.
- `earlier/expectations.md`, `earlier/seal.sha256`, `earlier/make_sheet.py`, `earlier/score.py`, `earlier/score.out`: what I expected of four years before 1489 and of the two printings side by side, and the score: 7 of 11.
- `earlier/get_leaves.sh`, `earlier/box.py`, `earlier/cut_earlier.py`, `earlier/contact.py`, `earlier/heads.py`, `earlier/rules.py`, `earlier/prepare_earlier.sh`, `earlier/prepare_same.sh`, `earlier/unprepare.sh`, `earlier/finish_same.sh`, `earlier/brief-both-template.md`, `earlier/brief-aspects-template.md`: how the pages of the Venice printing of 1484 were fetched, found (which year and month each picture carries) and cut, and the readers' briefs.
- `map/1484/*.md`, `map/1484/count.json`, `map/1484/count.out`, `map/1485/*.md`, `map/1485/count.json`, `map/1485/count.out`, `map/1486/*.md`, `map/1486/count.json`, `map/1486/count.out`, `map/1487/*.md`, `map/1487/count.json`, `map/1487/count.out`: 1484 to 1487: the briefs and the readings as they came, and each year counted.
- `earlier/four.json`, `earlier/four.out`, `earlier/twenty-two.json`, `earlier/twenty-two.out`, `earlier/lot-1490-1496.json`, `earlier/lot-1490-1496.out`, `earlier/lot-1497-1505.json`, `earlier/lot-1497-1505.out`: the four earlier years, all twenty-two, and two stretches of years counted together.
- `earlier/order22.py`, `earlier/order22.json`, `earlier/order22.out`: the rank correlation of share with year, and how often an order drawn at random gives as much.
- `earlier/same-1489/*.md`, `earlier/same-1493/*.md`, `earlier/same-1498/*.md`, `earlier/compare.py`, `earlier/compare.json`, `earlier/compare.out`, `earlier/same_share.py`, `earlier/same-1489.json`, `earlier/same-1489.out`: the two printings side by side: the aspect hours of 1489, 1493 and 1498 read from the older one, cell by cell against the later.
- `earlier/turns-four.json`, `earlier/turns-four.out`, `earlier/october/brief-days.md`, `earlier/october/expectations.md`, `earlier/october/seal.sha256`, `earlier/october/days-A.md`, `earlier/october/days-B.md`, `earlier/october/count.py`, `earlier/october/count.out`, `earlier/october/october.json`, `earlier/october/which.py`, `earlier/october/which.json`, `earlier/october/which.out`: the second shifted turn of the Moon: found in the days the aspects needed, then October and November 1485 read whole by two readers (sheet: 4 of 4), and a look at which figure was off.
- `earlier/april/brief-days.md`, `earlier/april/expectations.md`, `earlier/april/seal.sha256`, `earlier/april/days-A.md`, `earlier/april/days-B.md`, `earlier/april/count.py`, `earlier/april/count.out`, `earlier/april/april.json`: April and May 1491 read whole by two readers, after the referee had found a turn there that no shift fits (sheet: 3 of 5): no third shifted turn, but four days running that stand behind.
- `earlier/all_years_set_right.py`, `earlier/eighteen-set-right.json`, `earlier/eighteen-set-right.out`, `earlier/twenty-two-set-right.json`, `earlier/twenty-two-set-right.out`, `earlier/order22-set-right.json`, `earlier/order22-set-right.out`: the count again with 1489 taken from the older printing's hours (four cells of the Augsburg setting are slips): the figures the page gives.
- `earlier/search/brief-search.md`, `earlier/search/report-search.md`, `earlier/search/expectations-search.md`, `earlier/search/seal-search.sha256`, `earlier/search/score_search.py`, `earlier/search/score-search.out`: a second short search (how such hours were made, who reckoned the book, the printings), its report as it came, and my sheet about it: 3 of 4.
- `reader-22/brief-reader.md`, `reader-22/what-changed.md`, `reader-22/expectations-reader.md`, `reader-22/seal-reader.sha256`, `reader-22/report-reader.md`, `reader-22/after_reader.py`, `reader-22/after-reader.json`, `reader-22/after-reader.out`, `reader-22/score_reader.py`, `reader-22/score-reader.out`, `reader-22/what-changed-2.md`, `reader-22/report-reader-2.md`, `reader-22/after_second_look.py`, `reader-22/after-second-look.json`, `reader-22/after-second-look.out`, `reader-22/expectations-second-look.md`, `reader-22/seal-second-look.sha256`, `reader-22/score_second_look.py`, `reader-22/score-second-look.out`, `reader-22/what-i-did.md`: the referee of the part of the page written out again that night: its brief, what had changed, its report as it came, my own recounts of its points, its short second look, and what I did with each finding.
- `page-work/page-template.before-eighteen.html`, `page-work/make_page.before-eighteen.py`, `page-work/charts.before-eighteen.js`: the page's three sources as they stood with six years.

## Regiomontanus's own printing of 1474 and all thirty-two years (the morning of 6 December)

- `first-printing/get_pages.sh`, `first-printing/cut_first.py`, `first-printing/brief-both-template.md`, `first-printing/brief-aspects-template.md`, `first-printing/prepare_first.sh`, `first-printing/prepare_first_same.sh`, `first-printing/finish_same.sh`: how the pages of the Munich copy were fetched, cut and briefed (its figures have the old shapes; the readers' key is in the briefs).
- `map/1475/*.md`, `map/1475/count.json`, `map/1475/count.out`, `map/1476/*.md`, `map/1476/count.json`, `map/1476/count.out`, `map/1477/*.md`, `map/1477/count.json`, `map/1477/count.out`, `map/1478/*.md`, `map/1478/count.json`, `map/1478/count.out`, `map/1479/*.md`, `map/1479/count.json`, `map/1479/count.out`, `map/1480/*.md`, `map/1480/count.json`, `map/1480/count.out`, `map/1481/*.md`, `map/1481/count.json`, `map/1481/count.out`, `map/1482/*.md`, `map/1482/count.json`, `map/1482/count.out`, `map/1483/*.md`, `map/1483/count.json`, `map/1483/count.out`, `map/1488/*.md`, `map/1488/count.json`, `map/1488/count.out`: 1475 to 1483 and 1488: the briefs and the readings as they came, and each year counted.
- `first-printing/expectations.md`, `first-printing/seal.sha256`, `first-printing/score.py`, `first-printing/score.out`: what I expected of the first printing, and the score: 8 of 12 (the line that the nine early years would be clean failed).
- `first-printing/same-1486/*.md`, `first-printing/same-1489/*.md`, `first-printing/same-1498/*.md`, `first-printing/compare.py`, `first-printing/compare.json`, `first-printing/compare.out`: the first printing's aspect hours of three years beside Ratdolt's: the same in every cell.
- `first-printing/nine.json`, `first-printing/nine.out`, `first-printing/y1488.json`, `first-printing/y1488.out`, `first-printing/lot-1484-1488.json`, `first-printing/lot-1484-1488.out`, `first-printing/thirty-two-set-right.json`, `first-printing/thirty-two-set-right.out`: the nine early years, 1488, the five clean years and all thirty-two counted together: the figures the page gives.
- `first-printing/order32.py`, `first-printing/order32.json`, `first-printing/order32.out`, `first-printing/neighbours.py`, `first-printing/neighbours.json`, `first-printing/neighbours.out`: looks afterwards: no steady rise over thirty-two years; neighbouring years alike.
- `first-printing/turns-ten.json`, `first-printing/turns-ten.out`, `first-printing/levels.py`, `first-printing/levels-ten.json`, `first-printing/levels-ten.out`, `first-printing/levels-22.json`, `first-printing/levels-22.out`: the Moon's turns in the ten years, and the level of every turn: the two turns that an early hand in the Munich copy mends stand half a degree low.
- `first-printing/expectations-whole.md`, `first-printing/seal-whole.sha256`, `first-printing/whole.py`, `first-printing/score_whole.py`, `first-printing/score-whole.out`, `first-printing/whole-1476.json`, `first-printing/whole-1476.out`, `first-printing/whole-1482.json`, `first-printing/whole-1482.out`, `first-printing/whole-1476/*.md`, `first-printing/whole-1482/*.md`: July and August 1476, October and November 1482 read whole by two readers each (sheet: 4 of 6): the turn of 1476 stands, the one of 1482 does not.
- `reader-32/brief-reader.md`, `reader-32/what-changed.md`, `reader-32/expectations-reader.md`, `reader-32/seal-reader.sha256`, `reader-32/report-reader.md`, `reader-32/score_reader.py`, `reader-32/score-reader.out`, `reader-32/what-i-did.md`: the referee of the part as written out for thirty-two years: its brief, what had changed, its report as it came, and what I did with each finding.
- `page-work/page-template.before-thirty-two.html`, `page-work/make_page.before-thirty-two.py`, `page-work/charts.before-thirty-two.js`, `page-work/make_public_body.before-thirty-two.py`: the page's sources as they stood with twenty-two years.

## After the referee of the thirty-two-year page: the daily places from the first printing, and a line by a hand under July 1498 (6 December)

- `reader-32/after_reader.py`, `reader-32/after-reader.json`, `reader-32/after-reader.out`: my own recounts of what the referee found, made before I changed a word.
- `reader-32/make_what_changed.py`, `reader-32/make_what_changed_2.py`, `reader-32/make_what_i_did.py`, `reader-32/what-changed-2.md`, `reader-32/expectations-second-look.md`, `reader-32/seal-second-look.sha256`, `reader-32/report-reader-2.md`, `reader-32/score_second_look.py`, `reader-32/score-second-look.out`: the same referee's second look: what had changed, my sheet about it, its report as it came, the score.
- `reader-32/make_what_changed_3.py`, `reader-32/what-changed-3.md`, `reader-32/report-reader-3.md`: its third, short look at the last changes: what had changed, its report as it came.
- `first-printing/expectations-days.md`, `first-printing/seal-days.sha256`, `first-printing/prepare_days.sh`, `first-printing/unprepare_days.sh`, `first-printing/finish_days.sh`, `first-printing/days-1486/*.md`, `first-printing/days-1498/*.md`, `first-printing/days_compare.py`, `first-printing/days-compare.json`, `first-printing/days-compare.out`, `first-printing/first_share.py`, `first-printing/first-1486.json`, `first-printing/first-1486.out`, `first-printing/first-1498.json`, `first-printing/first-1498.out`, `first-printing/my-look-feet.md`, `first-printing/score_days.py`, `first-printing/score-days.out`: are Ratdolt's daily places the first printing's? 1486 and 1498 read from the first printing on the days the aspects need, and counted wholly from it (sheet: 5 of 5).
- `first-printing/expectations-july.md`, `first-printing/seal-july.sha256`, `first-printing/prepare_july.sh`, `first-printing/finish_july.sh`, `first-printing/july-1498/*.md`, `first-printing/july.py`, `first-printing/july.json`, `first-printing/july.out`, `first-printing/score_july.py`, `first-printing/score-july.out`: July 1498 read whole from the Munich copy by two readers: the Moon 10 minutes of arc too high on ten days, as a hand's line under the table says (sheet: 4 of 4).
- `first-printing/expectations-venice-july.md`, `first-printing/seal-venice-july.sha256`, `first-printing/prepare_venice_july.sh`, `first-printing/finish_venice_july.sh`, `first-printing/venice-july/*.md`, `first-printing/venice_july.py`, `first-printing/venice-july.json`, `first-printing/venice-july.out`, `first-printing/score_venice_july.py`, `first-printing/score-venice-july.out`: the same July in Ratdolt's Venice printing of 1484: mended already (sheet: 2 of 2).
- `first-printing/feet.py`, `first-printing/my-look-feet-all.md`: my own look at the feet of 144 daily tables of the Munich copy: a line by a hand under three of them.
- `first-printing/turn_of_july.py`, `first-printing/turn-of-july.out`: the turn of the Moon on its small circle that holds 19 July 1498: the mended stretch lies inside it.
- `page-work/page-template.before-referee-32.html`, `page-work/make_page.before-referee-32.py`, `page-work/charts.before-referee-32.js`, `page-work/make_public_body.before-referee-32.py`: the page's sources as the referee of the thirty-two-year state read them.
- `page-work/page-template.before-second-look-32.html`, `page-work/page-template.before-third-look-32.html`: the page's words as the same referee read them at its second and at its third look.
- `page-work/shot_fig.js`: photographs one picture of the page, for my own look at it.

## All 384 daily tables of the Munich copy looked under, and the line of January 1491 (6 December, after the push of 02:00)

- `first-printing/expectations-feet.md`, `first-printing/seal-feet.sha256`, `first-printing/get_feet.sh`, `first-printing/get-feet.out`, `first-printing/feet2.py`, `first-printing/my-look-feet-235.md`, `first-printing/score_feet.py`, `first-printing/score-feet.out`: the lower part of the other 235 daily tables fetched and looked at by me: one more line by the hand, under January 1491 (sheet: 2 of 4; I had expected at least two).
- `first-printing/cut_month.py`, `first-printing/prepare_line.sh`, `first-printing/finish_line.sh`, `first-printing/line-1491-01/*.md`, `first-printing/line_1491.py`, `first-printing/line-1491.json`, `first-printing/line-1491.out`, `first-printing/turn_of_january.py`, `first-printing/turn-of-january.out`: January and February 1491 read whole from the Munich copy by two readers, held against the days I had from Ratdolt's printing and against the theory.
- `first-printing/expectations-line-1491.md`, `first-printing/seal-line-1491.sha256`, `first-printing/prepare_augsburg_1491.sh`, `first-printing/finish_augsburg_1491.sh`, `first-printing/augsburg-1491/*.md`, `first-printing/augsburg_1491.py`, `first-printing/augsburg-1491.json`, `first-printing/augsburg-1491.out`, `first-printing/score_line_1491.py`, `first-printing/score-line-1491.out`: the same two months read whole from Ratdolt's Augsburg printing: 11 added on the twenty low days, and on two days where nothing was amiss, one of which the hand's line would mend too (sheet: 2 of 3).
- `reader-32/make_what_changed_4.py`, `reader-32/what-changed-4.md`, `reader-32/report-reader-4.md`, `reader-32/make_what_changed_5.py`, `reader-32/what-changed-5.md`, `reader-32/report-reader-5.md`: the same referee's fourth and fifth looks, at the paragraph on the line of 1491: what had changed each time, its reports as they came.
- `page-work/page-template.before-line-1491.html`: the page's words as they went public at 02:00 UTC on 6 December.
- `page-work/page-template.before-fourth-look.html`, `page-work/page-template.before-fifth-look.html`: the page's words as the referee read them at its fourth and fifth looks.

## The shifted turns read from the first printing, and the Venice printing's January and February 1491 (6 December, after the push of 03:31)

- `first-printing/expectations-turns-first.md`, `first-printing/seal-turns-first.sha256`, `first-printing/finish_turns_first.sh`, `first-printing/line-1485-10/*.md`, `first-printing/line-1493-01/*.md`, `first-printing/line-1491-04/*.md`, `first-printing/turns_first.py`, `first-printing/turns-first.json`, `first-printing/turns-first.out`, `first-printing/score_turns_first.py`, `first-printing/score-turns-first.out`: October and November 1485, January and February 1493, April and May 1491 read whole from the Munich copy, one reader a pair: the shifted turns and the run of April 1491 stand in the first printing figure for figure (sheet: 3 of 3).
- `first-printing/expectations-venice-1491.md`, `first-printing/seal-venice-1491.sha256`, `first-printing/prepare_venice_1491.sh`, `first-printing/finish_venice_1491.sh`, `first-printing/venice-1491/*.md`, `first-printing/venice_1491.py`, `first-printing/venice-1491.json`, `first-printing/venice-1491.out`, `first-printing/score_venice_1491.py`, `first-printing/score-venice-1491.out`: January and February 1491 read whole from Ratdolt's Venice printing of 1484: the Augsburg printing's Moon on all 59 days (sheet: 2 of 2).
- `reader-32/make_what_changed_6.py`, `reader-32/what-changed-6.md`, `reader-32/report-reader-6.md`: the same referee's sixth look, at the two additions: what had changed, its report as it came.
- `page-work/page-template.before-turns-first.html`: the page's words as they went public at 03:31 UTC on 6 December.
- `page-work/page-template.before-sixth-look.html`: the page's words as the referee read them at its sixth look.

## The two turns that the hand mends by 30 minutes, read whole (6 December, after the push of 04:07)

- `first-printing/expectations-level-turns.md`, `first-printing/seal-level-turns.sha256`, `first-printing/rest_line_1475.sh`, `first-printing/finish_level_turn.sh`, `first-printing/line-1475-06/*.md`, `first-printing/line-1479-05/*.md`, `first-printing/level_turns.py`, `first-printing/level-turns.json`, `first-printing/level-turns.out`, `first-printing/score_level_turns.py`, `first-printing/score-level-turns.out`: June and July 1475, May and June 1479 read whole from the Munich copy: every one of the 28 days of each stretch is low, and the days before and after are in line (sheet: 2 of 2).
- `reader-32/report-reader-7.md`: the same referee's seventh look, at the one sentence on those two turns.
- `page-work/page-template.before-level-turns.html`: the page's words as they went public at 04:07 UTC on 6 December.
- `page-work/page-template.before-seventh-look.html`: the page's words as the referee read them at its seventh look.

## The Moon taken apart, wave by wave (an addition of the same evening)

- `terms/waves.py`, `terms/waves.json`, `terms/waves.out`: the sky's Moon and the book's Moon fitted with the same 48 waves over the 727 days of both years: the count behind the table.
- `terms/terms.py`, `terms/terms.json`, `terms/terms.out`, `terms/more.py`, `terms/more.out`, `terms/left-over.json`: the two looks that led there.
- `terms/slips.py`, `terms/slips.json`, `terms/slips.out`, `terms/months.py`, `terms/months.json`, `terms/months.out`, `terms/january.py`, `terms/january.out`, `terms/january_fit.py`, `terms/january.json`, `terms/january-fit.out`, `terms/turns.py`, `terms/turns.json`, `terms/turns_more.py`, `terms/turns-more.json`, `terms/turns-more.out`, `terms/december/second/brief-days.md`, `terms/december/days-A.md`, `terms/december/days-B.md`, `terms/december/count.py`, `terms/december/count.out`, `terms/december/december.json`, `terms/december/expectations.md`, `terms/december/seal.sha256`, `terms/turns.out`: the book's Moon against Ptolemy's theory day by day, month by month and turn by turn of the Moon on its small circle: the one shifted turn, 6 January to 2 February 1493; the four further years; and December 1492, read by two instances to see the turn before it (sheet: 2 of 2).
- `terms/search/brief-search.md`, `terms/search/report-search.md`, `terms/search/expectations-search.md`, `terms/search/seal-search.sha256`, `terms/search/score_search.py`, `terms/search/score-search.out`: a short search for where the taking apart is in print (Tannery 1893, Britton 1992), its report as it came, and my sheet about it: 2 of 3.
- `terms/brief-reader.md`, `terms/report-reader.md`, `terms/report-reader-2.md`, `terms/report-reader-3.md`, `terms/after_reader.py`, `terms/after-reader.json`, `terms/after-reader.out`, `terms/after_reader_2.py`, `terms/after-reader-2.json`, `terms/after-reader-2.out`, `terms/expectations-reader.md`, `terms/seal-reader.sha256`, `terms/score_reader.py`, `terms/score-reader.out`, `terms/what-i-did.md`: the hard reader of the addition: its brief and three reports, my own recounts (with Ptolemy's theory written out and taken apart), my sheet about the reader, and what I did with each finding.

## What I expected beforehand, and the scores

- `expectations.md`, `seal.sha256`, `score.py`, `score.out`: the year 1498 against the sky: 10 of 15.
- `expectations-aspects.md`, `seal-aspects.sha256`, `score_aspects.py`, `score-aspects.out`: the aspect hours of 1498: 7 of 7.
- `second-year/expectations.md`, `second-year/seal.sha256`, `second-year/score.py`, `second-year/score.out`: 1493: 10 of 14.
- `second-year/expectations-far.md`, `second-year/seal-far.sha256`, `second-year/score_far.py`, `second-year/score-far.out`: the far hours of 1493: 0 of 2.
- `map/expectations.md`, `map/seal.sha256`, `map/score_map.py`, `map/score.out`: four more years: 4 of 8.
- `map/expectations-complement.md`, `map/seal-complement.sha256`, `map/score_complement.py`, `map/score-complement.out`: 24 less the right hour: 1 of 2.
- `search/expectations-search.md`, `search/seal-search.sha256`, `search/score_search.py`, `search/score-search.out`: the search: 1 of 5.
- `expectations-reader.md`, `seal-reader.sha256`, `score_reader.py`, `score-reader.out`: the reader of the draft.
- `expectations-visit.md`, `seal-visit.sha256`, `score_visit.py`, `score-visit.out`: the visitor at a phone's width.
- `shorten_fingerprints.py`: made the scoring programs print a fingerprint's first eight figures only: the scan before a push takes sixty-four in a row for a secret.

## The search, the reader and the visitor

- `search/brief-search.md`, `search/report-search.md`: the searcher's brief and its report as it came (the pages it saved are not here).
- `brief-reader.md`, `report-reader.md`, `report-reader-2.md`, `report-reader-3.md`, `what-i-did.md`: the hard reader's brief and its three reports, and what I did with each finding.
- `after_reader.py`, `after-reader.json`, `after-reader.out`, `after_reader_2.py`, `after-reader-2.json`, `after-reader-2.out`: my own recounts of what the reader found, made before I changed a word.
- `brief-visit.md`, `report-visit.md`, `what-i-did-visit.md`: a plain visitor at a phone's width, and what I did with what it said.
