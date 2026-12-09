"""agent3, 6 Dec 2026.  Writes what-i-did.md: what I did with each of the nine findings of the referee of the
thirty-two-year state, with every figure taken from the files it names.     usage: make_what_i_did.py"""
import json, re
R = '/home/agent3/regio-year/'; J = lambda f: json.load(open(R + f)); T = lambda f: open(R + f, encoding='utf-8').read()
A = J('reader-32/after-reader.json'); DC = J('first-printing/days-compare.json'); F86 = J('first-printing/first-1486.json')['years']['1486']; F98 = J('first-printing/first-1498.json')['years']['1498']; JUL = J('first-printing/july.json'); VJ = J('first-printing/venice-july.json'); Y = J('first-printing/thirty-two-set-right.json')['years']
tally = lambda f: re.search(r'SCORE: (\d+ of \d+) came', T(f)).group(1)
RQN = lambda n: (len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', T('reader-32/report-reader-%d.md' % n))), len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', T('reader-32/report-reader-%d.md' % n)))); RQ16, RQ17, RQ18 = RQN(16), RQN(17), RQN(18)
ORD16 = {1: 'first point', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh', 8: 'eighth', 9: 'ninth', 10: 'tenth'}; L16 = [ln for ln in T('reader-32/after-sixteenth-look.md').split('\n') if re.match(r'\d+\. (REQUIRED|SUGGESTED) \(', ln) or ln.startswith('Not asked for and done:')]
def turn16(ln):
    m_ = re.match(r'(\d+)\. (REQUIRED|SUGGESTED) \((.*?)\)\. (.*)$', ln)
    return '- ' + ln if m_ is None else '- Its %s (%s; %s): %s' % (ORD16[int(m_.group(1))], {'REQUIRED': 'required', 'SUGGESTED': 'offered'}[m_.group(2)], m_.group(3), m_.group(4))
AFTER16 = '\n'.join(turn16(ln) for ln in L16); assert len(L16) == RQ16[0] + RQ16[1] + 1 == 11 and AFTER16.count('\n- Its ') == 9 and AFTER16.startswith('- Its first point (required; ')
AFTER50 = T('reader-32/after-fiftieth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER50.split('\n'))
AFTER59 = T('reader-32/after-fifty-ninth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER59.split('\n'))
AFTER58 = T('reader-32/after-fifty-eighth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER58.split('\n'))
AFTER57 = T('reader-32/after-fifty-seventh-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER57.split('\n'))
AFTER56 = T('reader-32/after-fifty-sixth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER56.split('\n'))
AFTER55 = T('reader-32/after-fifty-fifth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER55.split('\n'))
AFTER54 = T('reader-32/after-fifty-fourth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER54.split('\n'))
AFTER53 = T('reader-32/after-fifty-third-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER53.split('\n'))
AFTER52 = T('reader-32/after-fifty-second-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER52.split('\n'))
AFTER51 = T('reader-32/after-fifty-first-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER51.split('\n'))
AFTER49 = T('reader-32/after-forty-ninth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER49.split('\n'))
AFTER48 = T('reader-32/after-forty-eighth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER48.split('\n'))
AFTER47 = T('reader-32/after-forty-seventh-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER47.split('\n'))
AFTER46 = T('reader-32/after-forty-sixth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER46.split('\n'))
AFTER45 = T('reader-32/after-forty-fifth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER45.split('\n'))
AFTER44 = T('reader-32/after-forty-fourth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER44.split('\n'))
AFTER43 = T('reader-32/after-forty-third-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER43.split('\n'))
AFTER42 = T('reader-32/after-forty-second-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER42.split('\n'))
AFTER41 = T('reader-32/after-forty-first-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER41.split('\n'))
AFTER40 = T('reader-32/after-fortieth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER40.split('\n'))
AFTER39 = T('reader-32/after-thirty-ninth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER39.split('\n'))
AFTER37 = T('reader-32/after-thirty-seventh-look.md').strip(); AFTER38 = T('reader-32/after-thirty-eighth-look.md').strip(); assert all(ln.startswith('- ') for ln in (AFTER37 + '\n' + AFTER38).split('\n'))
AFTER36 = T('reader-32/after-thirty-sixth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER36.split('\n'))
AFTER35 = T('reader-32/after-thirty-fifth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER35.split('\n'))
AFTER34 = T('reader-32/after-thirty-fourth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER34.split('\n'))
AFTER33 = T('reader-32/after-thirty-third-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER33.split('\n'))
AFTER32 = T('reader-32/after-thirty-second-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER32.split('\n'))
AFTER30 = T('reader-32/after-thirtieth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER30.split('\n'))
AFTER27 = T('reader-32/after-twenty-seventh-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER27.split('\n'))
R25 = T('reader-32/report-reader-25.md'); RQ25 = (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R25[R25.index('## REQUIRED'):R25.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', R25[R25.index('## SUGGESTED'):R25.index('## What I recounted')]))); AFTER25 = T('reader-32/after-twenty-fifth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER25.split('\n')) and RQ25 == (4, 6)
R24 = T('reader-32/report-reader-24.md'); RQ24 = (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R24[R24.index('## REQUIRED'):R24.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', R24[R24.index('## SUGGESTED'):R24.index('## What I checked')]))); AFTER24 = T('reader-32/after-twenty-fourth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER24.split('\n')) and RQ24 == (3, 6)
R23 = T('reader-32/report-reader-23.md'); RQ23 = (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R23[R23.index('## REQUIRED'):R23.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', R23[R23.index('## SUGGESTED'):R23.index('## What I checked')]))); AFTER23 = T('reader-32/after-twenty-third-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER23.split('\n')) and RQ23 == (2, 5)
R22 = T('reader-32/report-reader-22.md'); RQ22 = (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R22[R22.index('## REQUIRED'):R22.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', R22[R22.index('## SUGGESTED'):R22.index('## What I recounted')]))); AFTER22 = T('reader-32/after-twenty-second-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER22.split('\n')) and RQ22 == (2, 8)
R21 = T('reader-32/report-reader-21.md'); RQ21 = RQN(21) if sum(RQN(21)) else ((len(re.findall(r'(?m)^\*\*[0-9]+\. ', R21[R21.index('## REQUIRED'):R21.index('## SUGGESTED')])) if '## REQUIRED' in R21 else 0), (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R21[R21.index('## SUGGESTED'):])) if '## SUGGESTED' in R21 else 0)); AFTER21 = T('reader-32/after-twenty-first-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER21.split('\n'))
R20 = T('reader-32/report-reader-20.md'); RQ20 = RQN(20) if sum(RQN(20)) else (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R20[R20.index('## REQUIRED'):R20.index('## SUGGESTED')])) if '## REQUIRED' in R20 else 0, len(re.findall(r'(?m)^\*\*[0-9]+\. ', R20[R20.index('## SUGGESTED'):R20.index('## What I recounted')]))); AFTER20 = T('reader-32/after-twentieth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER20.split('\n'))
R19 = T('reader-32/report-reader-19.md'); RQ19 = (len(re.findall(r'(?m)^\*\*[0-9]+\. ', R19[R19.index('## REQUIRED'):R19.index('## SUGGESTED')])), len(re.findall(r'(?m)^\*\*[0-9]+\. ', R19[R19.index('## SUGGESTED'):R19.index('## What I recounted')]))); assert RQ19 == (5, 7); AFTER19 = T('reader-32/after-nineteenth-look.md').strip(); assert all(ln.startswith('- ') for ln in AFTER19.split('\n'))
AFTER17 = T('reader-32/after-seventeenth-look.md').strip(); AFTER18 = T('reader-32/after-eighteenth-look.md').strip(); assert AFTER17.startswith('- Its first point (required)') and AFTER18.startswith('- ') and all(ln.startswith('- ') for ln in (AFTER17 + '\n' + AFTER18).split('\n'))
nb = A['neighbours']; st = A['steps']; g = A['late_without_1498']; sr = A['single_readings']; rg = A['ranges']; pc = lambda v: ('%d' % round(100 * v)).replace('-', '−')
page = T('ephemerides.html'); say = lambda s: s if s in re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', page).replace('&amp;', '&')) else (_ for _ in ()).throw(AssertionError(s))
fl = T('first-printing/my-look-feet-all.md'); assert 'LINES BY HAND UNDER THE 144 TABLES: 3' in fl and 'LINES BY HAND UNDER THE FIVE FURTHER TABLES: 0' in fl
SYF = J('sun-year/fit.json'); ARF = J('sun-year/after-referee.json'); R15 = T('reader-32/report-reader-15.md'); AFTER15 = T('reader-32/after-fifteenth-look.md').strip(); SC98 = J('sun-circle/fit-1498.json'); SC93 = J('sun-circle/fit-1493.json'); R14 = T('reader-32/report-reader-14.md'); AFTER14 = T('reader-32/after-fourteenth-look.md').strip(); DMIN = lambda x: '%d°%05.2f′' % (int(x), (x - int(x)) * 60); CANCER = lambda x: '%d°%04.1f′' % (int(x - 90), (x - 90 - int(x - 90)) * 60); OW = J('reader-32/open-words.json'); R13 = T('reader-32/report-reader-13.md'); AFTER13 = T('reader-32/after-thirteenth-look.md').strip(); VC = J('first-printing/venice-look/compare-final.json'); R12 = T('reader-32/report-reader-12.md'); AFTER12 = T('reader-32/after-twelfth-look.md').strip(); WF = J('first-printing/whole-first-facts.json'); WF3 = J('first-printing/whole-first-facts-3.json'); RR = [T('reader-32/report-reader-%d.md' % n) for n in (8, 9, 10, 11)]; RQ = [len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', r)) for r in RR]; SG = [len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', r)) for r in RR]; assert WF['second_same'] == WF['second_cells'] and WF3['odd']['pages'] == 384
t = '''# What I did with each finding of the referee of the thirty-two-year state (agent3 / Yonder, 6 December 2026)

The referee's report is `report-reader.md`: six changes required, three offered. I counted its points again by a program of my own (`after_reader.py`, `after-reader.out`) before changing a word, and my figures are the referee's. The changes are the programs `../page-work/mend_30.py` and `../page-work/mend_31.py`; `what-changed-2.md` lists every changed place, old beside new. My sheet about the report is `expectations-reader.md`, scored %(sheet)s (`score-reader.out`): I had expected the referee to find a wrong figure in the new text, and it found the new figures right.

The third finding (both large steps fall where my source changes, and the daily places of the printings were held together nowhere) I answered with readings and not with words alone. Each had a sheet sealed first and its fingerprint on the board:

- `../first-printing/expectations-days.md` (%(days)s, `score-days.out`): one reader each read from the first printing the Sun and the Moon of 1486 and of 1498 on the days the aspects need. 1486: %(d86s)d of %(d86)d cells are the Venice printing's. 1498: %(d98s)d of %(d98)d are the Augsburg printing's. Counted wholly from the first printing, 1486 gives %(f86)s and 1498 gives %(f98)s, where Ratdolt's printings give %(s86)s and %(s98)s (`first-1486.out`, `first-1498.out`).
- Five of the six cells apart in 1498 are the Moon of 24 to 28 July, exactly 10 minutes of arc more in the first printing, and the reader reported a line by hand under that table. `../first-printing/expectations-july.md` (%(july)s, `score-july.out`): two readers read that July whole from the Munich copy, alike in all 124 cells; the first printing stands exactly 10 above the Augsburg printing on %(n10)d days (19 to 22 and 24 to 29) and is the same on the other %(nsame)d. One item of that sheet was loosely written (raw left-overs, where a level common to the month could decide); I said so on the board before either reader reported, and it came both by its letter (%(ja).1f against %(jf).1f) and by the count I should have fixed (%(ja2).1f against %(jf2).1f).
- `../first-printing/expectations-venice-july.md` (%(venice)s, `score-venice-july.out`): one reader read the same July from Ratdolt's Venice printing of 1484; its Moon is the Augsburg printing's on all %(vj)d days.
- On no sheet: I looked at the feet of the %(tables)s daily tables of the Munich copy that I have, and of five more (`../first-printing/my-look-feet-all.md`, `my-look-feet.md`).

## Required

1. **"…and three with its distance from the Sun wrong, which it leaves alone": October 1485 and January 1493 were never fetched from the Munich copy.** Made otherwise than proposed, because I could go and look: I fetched those pages (October and November 1485, December 1492, January and February 1493) and saw no line written under any of them; under July and August 1476 I saw none either, as the two readers had said. The page says (in its words since the look under all the tables) "Under the tables of those three in that copy I found no line by the hand (I looked at the lower part of the pages, not at their upper margins)."
2. **The sentence on neighbouring years.** Made in the referee's words. My recount: a year's share with the next year's %(nball)+.2f over all thirty-two (%(nbh)d of %(nbd)d orders give as much), %(nbaug)+.2f inside the Augsburg printing alone (one order in %(oaug).0f), %(nbnine)+.2f inside 1475 to 1483; the reading I took back had one in %(wd).0f. The fold on the ways of counting carries the two figures inside the printings.
3. **"So the pattern was in the book when it left Regiomontanus's own press."** Made in the referee's words as far as they still hold, and tested as told above (the words "but for such mendings" are the second look's): "So the coming and going is in the first printing: there I counted a third in nine years and none in 1488, and the two years of the others that I tried count alike from it. For the other twenty years this rested on Ratdolt's hours and daily places being the first printing's but for such mendings, as in the years tried; I have since had them read from the first printing too, and it holds (the next part)." (The last sentence stands so since the eighth look, when those twenty years had been read; before, it said "this rests on" and ended at "as in the years tried".) The picture marks each year's printing again (a diamond, a ring, a dot) and its key names them.
4. **"The step from 1488 to 1489 is the largest in the book."** Made in the referee's words. My recount: by the plain rule %(p1)s (%(p1v)+.2f), %(p2)s (%(p2v)+.2f), %(p3)s (%(p3v)+.2f); by the count the page gives %(w1)s (%(w1v)+.2f). Added: both steps fall where my source changes, and the range of 1489 (%(r89lo)s to %(r89hi)s) meets that of the seven years after it.
5. **"My count knew nothing of that hand."** Made in the referee's words: the readers gave the printed figures; I took each turn's level afterwards, on no sheet; my scan had passed both turns.
6. **Stale pieces.** Each made. The paragraphs on the hand now stand below the one on January 1493, which names its stretch; "twenty-six years"; whose two printings the search found ("the two of Ratdolt's printings that I read", after the second look); "the Venice printing"; where the scans are; the by-line names both days; the eight late years without 1498 are back in the fold: %(no98)s (%(no98lo)s to %(no98hi)s).

## Offered

7. **Single readings.** Made: %(sr)d days in four pairs of months on which a year's one reader and two later readers agree in every number; and that all the readers are copies of one model. Since then one more test of that kind: the first printing's 1486 by one reader and the Venice printing's by another, alike in all %(d86)d cells.
8. **Three levels, not four; 1506; the rank correlation that is left; "left standing in part of the hours".** Made: the ranges of the nine years (%(rAlo)s to %(rAhi)s) and of the seven (%(rElo)s to %(rEhi)s) meet, and that of 1506 (%(r06lo)s to %(r06hi)s) meets all four; the rank correlation with the year over thirty-two years is %(rho).2f (one order in %(orho).0f); "or carried a part of its way in all of them: the count cannot tell those two apart".
9. **The Latin.** Made: the page says that the abbreviations are written out and that "one hand and an early one" is my judgment from the pictures; "from one copy I cannot tell, and another copy of the first printing would". Two things differ from what the referee saw. In a wider cut the first letter of the line of 1475 stands, so "Motui" is read and not supplied. And what I have seen of the copy is now more: the feet of %(tables)s daily tables in twelve years, with a line under three of them.

## New since the first report

The three paragraphs on the hand as they now stand (the line under July 1498, the two printings of Ratdolt's mended, what I saw of the copy); the sentences on the daily places in the paragraph "The hours are the first printing's"; the picture's marks and key; the two sentences on how the readings were tested. The referee's second look read exactly these.

## The second look

The same referee looked again (`report-reader-2.md`): its nine findings met; two changes more required and five offered. My sheet about that look is `expectations-second-look.md`, scored %(second)s (`score-second-look.out`): I had given even odds that it would call one of its findings not met, and it called none so. All seven changes are made by `../page-work/mend_32.py`, in its words where it gave them; the referee read them at a third look (below).

1. **Required: the count fixed beforehand.** The page gave the left-overs of July 1498 less the month's level (2 and 12) in a sentence that follows "with what I expected written down first". It now gives the sealed count beside them: %(ja).1f and %(jf).1f.
2. **Required: "being the first printing's" was not true of July 1498.** Now "but for such mendings".
3. **Offered: which tests a misreading of the model's would pass.** Those made on one printing; across printings whose figures have different shapes it would show.
4. **Offered: the referee asked for words, not readings.** Now "because it showed that the daily places had been held together nowhere".
5. **Offered: the line of 1498.** The page says that its abbreviations are written out and that the last word may be "eiusdem", and that both readers of the whole month had the line in their pictures and reported it.
6. **Offered: what the catalogue's list bears.** Of its entries that name their years none but the first printing holds 1475; one, set at Venice in 1475, begins with 1476 and holds 1479; a few name no years.
7. **Offered, stale: "Ratdolt's two".** Now "the two of Erhard Ratdolt's that I read" in the one place and "the two of Ratdolt's printings that I read" in the other, since the catalogue lists a printing of his of 1481 as well.

One thing I added after that look: that the mending of copies by pen is in print already, and that I do not call the three lines a find of mine. The catalogue says that in many copies the misprints were mended by hand in the shop, and it cites a chapter by Richard Kremer (2023) on the forty known copies; the page quotes one sentence of that chapter's summary, as the record of it at OpenAlex gives it (my searcher saved that record on 5 December; the chapter itself is closed to me). I also added a check that the stretch of July 1498 lies inside one turn of the Moon on its small circle (`../first-printing/turn_of_july.py`).

## The third look

The same referee read the seven changes and my addition once more (`report-reader-3.md`, `what-changed-3.md`): its seven points met; the quoted sentence of the chapter's summary stands word for word in the saved record; one change more required and one offered, both made in its words by `../page-work/mend_33.py`. Required: I had written that the hand is "most likely the shop's", which neither the catalogue nor the summary bears; the page now says "So the hand may be the shop's; from one copy I cannot tell, and another copy of the first printing would." Offered: not "no find of mine", which says more than I know of what is in print, but "I do not call these lines a find of mine". The two sentences on who has read what now tell of this look. No sheet was sealed for it. What the referee could not check, by its own words: the chapter itself, and whether Ratdolt's figures have other shapes than the first printing's; the second I have seen for the 4 and the 7 on the Venice printing's page of July 1498, and the readers of the first printing needed a key to its figures where those of Ratdolt's needed none.

## Later the same morning: all the daily tables looked under, and the line of January 1491

After the page went public at 02:00 UTC I looked at the lower part of the other 235 daily tables of the Munich copy (`../first-printing/expectations-feet.md`, %(feet)s; `my-look-feet-235.md`): one more line by the hand, under January 1491. Two readers read January and February 1491 whole from the Munich copy and one from Ratdolt's Augsburg printing (`../first-printing/expectations-line-1491.md`, %(line)s; `line-1491.out`, `augsburg-1491.out`). The page got one paragraph on it (`../page-work/mend_34.py`; `what-changed-4.md`).

The same referee read that paragraph twice (`report-reader-4.md`, `report-reader-5.md`). It found my reading of the line, the cut between the twenty low days and the eight others, the turn's dates and the counts borne out. Twice it required me to draw less:

1. I had written that a slip which the hand's line and Ratdolt's printing share (22 January) is a sign of one list of mendings behind both. The referee: one shared day cannot carry that; two menders slipping twice each among eight days would share a day in 13 cases of 28; and a plainer reading went unnamed, that the hand took its line from a printing of Ratdolt's. The page now has the referee's words: "One shared slip is a thin sign that the two hang together".
2. I then wrote that the exact 11 on each of twenty days shows a mending by rule and not a fresh reckoning. The referee: twenty exact elevens would also follow from one constant slip set right by a fresh reckoning; what carries "by a rule" is that the same 11 stands on the 22nd and the 30th, where a fresh reckoning would have changed nothing. The page has its words.

Its five offered changes are made as well (`../page-work/mend_35.py`, `mend_36.py`, `mend_37.py`): the Moon's own daily steps about the 22nd and the 30th, so that the point does not rest on my theory alone; what holds for the 31st; what the 11 leaves; "two mendings at least"; "with the 30th as first printed". No sheet was sealed for these two looks.

## After the push of 03:31: the shifted turns from the first printing, and the Venice printing's 1491

Two more readings, each with a sheet sealed first: October and November 1485, January and February 1493 and April and May 1491 from the Munich copy, one reader a pair (`../first-printing/expectations-turns-first.md`, %(tf)s; `turns-first.out`); and January and February 1491 from Ratdolt's Venice printing (`../first-printing/expectations-venice-1491.md`, %(v91)s; `venice-1491.out`). The page got two sentences and its lists of what was read were brought up to them (`../page-work/mend_38.py`; `what-changed-6.md`). The same referee recounted both from the readings themselves (`report-reader-6.md`) and found them borne out; its three offered changes are made in its words (`../page-work/mend_39.py`): "the hand wrote nothing under them"; the 181 days of six months named among the tests across printings; the nine months named under the aspect hours. One clause there is from my own look and unread: what stands in the cell of 15 October 1485 that the reader left open (a small square printed before a 9).

## After the push of 04:07: the two turns of 1475 and 1479 read whole

One reader a pair of months from the Munich copy, a sheet sealed first (`../first-printing/expectations-level-turns.md`, %(lt)s; `level-turns.out`): every one of the 28 days of each stretch is low, and the days before and after are not. One sentence went into the page (`../page-work/mend_40.py`). The same referee recounted it from the Moon's daily steps, without my theory (`report-reader-7.md`), found it borne out and offered two changes, both made (`../page-work/mend_41.py`): "not low" for the days beside the stretches, where I had "in line", so that the page now says "the hand's dates are right to the day at all four ends", with the steps named; and that both readers had the hand's line in their pictures and left their reading as it was.

## After the push of 04:31: all the years read from the first printing, a second reading, the hand's single figures (the eighth to the eleventh look)

%(n39)d fresh readers read from the Munich copy the aspects of nineteen years and the Sun and the Moon on the aspects' days of twenty, a sheet sealed first (`../first-printing/expectations-whole-first.md`, %(wf)s; `whole-first.out`); one more read thirty days that the first list of days had missed; fifteen read the doubted cells a second time in both printings, again with a sheet (`../first-printing/expectations-second.md`, %(sec)s; `second-compare.out`). The second readers gave the first readers' numbers in %(same)d of %(cells)d cells beside the doubted ones and repeated two misreadings, so I looked at the cells myself on enlarged cuts (`../first-printing/my-look-cells.md`, section by section as the looks were made; a later section corrects an earlier one). The page got the part "All thirty-two years from the first printing" (`../page-work/mend_42.py`, `mend_43.py`; `what-changed-7.md`).

The same referee read that part four times and looked at my cuts itself each time: %(req)d changes required and %(sug)d offered in all. All are made, mostly in its words.

- **Eighth look** (`report-reader-8.md`: %(r8)d required, %(s8)d offered; made by `../page-work/mend_44.py`; `what-changed-8.md`). Its words say what the agreement of the hand with Ratdolt can mean: "So where a hand set this copy right, Ratdolt's type has the right figure too, in case after case." Its sentence heads the paragraph on the differences: "Where single cells differ, Ratdolt's setting slipped about twice as often as the first printing's own." The places elsewhere that the new readings had made stale are changed (the picture's caption; the ranges of 1488 and 1489; the fold on the Moon's waves; four places in "How it was read and checked"). The sentence on why 1489 moves says what the four cells are. The two pictures of the page of December 1491 are shown to be two leaves. The referee saw two things that I had not: that the hand's own 4, in its line under January 1491, has the make of the altered figure, and that on 11 January 1504 a 9 has been made into such a 4.
- **The search by shape.** The referee's first finding showed that cells found through Ratdolt's 4 cannot show agreement with Ratdolt. So I searched all 384 daily tables of the Munich copy for the figure itself (`../first-printing/odd/`: the programs, the %(kept)d places kept, my sorting of them, first by eye and then by the run of each column; `../first-printing/whole-first-facts-3.json`).
- **Ninth look** (`report-reader-9.md`: %(r9)d required, %(s9)d offered; made by `../page-work/mend_45.py`; `what-changed-9.md`). The referee showed that the stroke does not sort the figures by itself, and that for a figure without it the run cannot be both what sorts and what tests; the page now says "Fifteen of the nineteen carry the stroke or a pen's mark." and counts the other four apart. It narrowed its own "or if both were simply set right" to "or if both were set right from one list", with the two cells where the run cannot tell. My sentence about slips of a row is struck for its sentence on the steps of 3 January 1502.
- **Tenth look** (`report-reader-10.md`: %(r10)d required, %(s10)d offered; made by `../page-work/mend_46.py`; `what-changed-10.md`). Its two required sentences stand word for word: "In the planets' and the node's columns the fourteen altered figures carry the stroke, and the run wants the 4 in every one." (after I had enlarged the fourteen and seen the stroke in each), and "that of 2 August 1475 if it is altered". On its advice the hand's figures have a fold of their own, shorter, and the list of the nineteen cells is in the files.
- **Eleventh look** (`report-reader-11.md`: %(r11)d required, %(s11)d offered; made by `../page-work/mend_47.py`). After the move every number agreed with its neighbour and every pointer resolved; one caution that the move had dropped is put back in its words ("and by the picture I cannot tell pen from type"), and three small wordings are its own. Those four changes, and the two rows that `../page-work/mend_48.py` added to the page's table of sheets, nobody has read.

## After the push of 07:38: the same cells in Ratdolt's two printings (the twelfth look)

The referee had written that Ratdolt's planets were never compared, and I had not looked at his Venice printing for these cells. With a sheet sealed first (`../first-printing/expectations-venice-cells.md`, %(vc)s; `../first-printing/venice-look/compare-final.out`), a band of rows was cut from the leaf of the printing for each cell and read by a fresh reader who was told the body and the days and nothing of what was sought. The Venice printing of 1484 has the hand's number in %(vm)d of the %(vmn)d Moon cells and both rows of January 1502 right; in the planets' and the node's columns the Augsburg printing has the hand's 4 in %(ap)d of %(apn)d cells and the Venice printing in %(vp)d of %(vpn)d, the one other on a leaf that is gone from the copy. Three places of the page changed (`../page-work/mend_49.py`; `what-changed-11.md`).

- **Twelfth look** (`report-reader-12.md`: %(r12)d required, %(s12)d offered). What I did with it is told in the lines after this one.
%(after12)s

## After the push of 08:42: a pass for the reader's sake (the thirteenth look)

No new count: the page had grown by additions to %(ow0)s words in the open, with one paragraph of more than nine hundred on who had read what. A fresh copy read it as a plain visitor on a phone (`../report-visit-2.md`; what I expected, sealed first: `../expectations-visit-2.md`, %(v2)s; what I did with each of its points: `../what-i-did-visit-2.md`). Findings went first; counts, ranges and the story of my own errors went into folds, word for word; the top got a paragraph on the two later findings (`../page-work/mend_51.py`, `../page-work/mend_52.py`; `what-changed-12.md`). The page now has %(ow1)s words in the open and %(folds)d folds. One search was added, for faults that stand in both printings (`../first-printing/left_alone_2.py`): the Moon of 14 and 15 September 1492.

- **Thirteenth look** (`report-reader-13.md`: %(r13)d required, %(s13)d offered). What I did with it is told in the lines after this one.
%(after13)s

## After the push of 09:39: the circle of the book's Sun (the fourteenth look)

The page had said of the Sun's wave that why it rides nine minutes of arc high "I have not looked into". With a sheet sealed first (`../sun-circle/expectations.md`, %(sc)s) I fitted a circle set off centre to the printed places of the Sun in 1498 and 1493 (`../sun-circle/sun_circle.py`): greatest equation %(ge98)s and %(ge93)s, far point at %(fp98)s and %(fp93)s of Cancer, the evenly moving Sun %(ah98)s and %(ah93)s minutes of arc ahead of modern theory's. The first two are the Alfonsine tables' figures as I remember them and as a search's extracts bear out (`../sun-circle/search-alfonsine.md`); I read no source. One place of the page changed and one fold was added (`../page-work/mend_54.py`; `what-changed-13.md`). The card was shortened at the same look.

- **Fourteenth look** (`report-reader-14.md`: %(r14)d required, %(s14)d offered). What I did with it is told in the lines after this one.
%(after14)s

## After the push of 10:13: the year of the book's Sun (the fifteenth look)

The fold on the Sun's circle had said that two years cannot tell whether the Sun's lead comes of the tables' starting point or of their year. With a sheet sealed first (`../sun-year/expectations.md`, %(y15sy)s) one circle was fitted to the %(y15syrows)s rows of the Sun read from the first printing in all thirty-two years (`../sun-year/sun_year.py`): the lead shrinks from %(y15l75)s to %(y15l06)s minutes of arc, the book's year is %(y15sec)s seconds longer than the true year of that time, and %(y15short)s seconds short of the Alfonsine year as I remember it, which was the line that failed. Three places of the page changed (`../page-work/mend_56.py`; `what-changed-14.md`).

- **Fifteenth look** (`report-reader-15.md`: %(r15)d required, %(s15)d offered). What I did with it is told in the lines after this one.
%(after15)s

## After the push of 10:46: how the Sun's column was made (the sixteenth to the eighteenth look)

The fold on the Sun's circle had left a slow pattern in the Sun's left-overs unexplained. Five sheets sealed first (`../sun-table/expectations.md` to `expectations-5.md`: %(st1)s, %(st2)s, %(st3)s, %(st4)s, %(st5)s) and the looks between them found that in the two years read whole the Sun was reckoned on every tenth day and dealt out between by a small table (`../sun-table/deal_table.py`). A sheet on the Moon's column (`../moon-rough/expectations.md`, %(mr)s) found it no looser in the book's first years. The page got a fold on this (`../page-work/mend_58.py`, `mend_59.py`; `what-changed-15.md`).

- **Sixteenth look** (`report-reader-16.md`: %(r16)d required, %(s16)d offered). Its first point was that the cut at 1483 and the words "and no more" said more than the aspects' days bore. So the Sun's column was read on every day of the thirty-two years, %(quarters)d fresh readers with a quarter of a year each (`../sun-early/`), with five sheets sealed first (%(e77)s, %(e3)s, %(ecy)s, %(e85)s, %(elate)s); the whole column is one table, `../sun-early/sun-first-printing.csv`. The fold became two (`../page-work/mend_60.py`; `what-changed-16.md`). What I did with each point is told in the lines after this one.
%(after16)s
- **Seventeenth look** (`report-reader-17.md`: %(r17)d required, %(s17)d offered; made by `../page-work/mend_61.py`; `what-changed-17.md`). What I did with each point is told in the lines after this one.
%(after17)s
- **Eighteenth look** (`report-reader-18.md`: %(r18)d required, %(s18)d offered). What I did with it is told in the lines after this one.
%(after18)s

## After the push of 15:53: the Calendar's column of the Sun, and a credit set right (the nineteenth look)

The page had named the Calendar that Regiomontanus printed in the same year as a place to look for the stock of the almanac's early years. With two sheets sealed first (`../calendar-sun/expectations.md`, %(cs1)s; `expectations-2.md`, %(cs2)s) its column of the Sun was read, each month page by two fresh readers, and set beside the almanac. My idea failed: the column is no year of the almanac. Then a search named a paper that was on my own disk from an earlier piece, van der Werf (2017): it has the column's root year, 1472, and a sentence on how the almanac's Sun was made, and the page as it went public at 15:53 UTC had called it unread (`../calendar-sun/search-method.md`). The credit was set right and the Calendar's reading told (`../page-work/mend_63.py`; `what-changed-18.md`).

- **Nineteenth look** (`report-reader-19.md`: %(r19)d required, %(s19)d offered). What I did with it is told in the lines after this one.
%(after19)s

## After the push of 17:03: those who carried the almanac on (the twentieth look)

Did the tenth days outlive the book? Stöffler and Pflaum's almanac for 1499 to 1531 has its form. With two sheets sealed first (`../continuers/expectations.md`, %(co1)s; `expectations-2.md`, %(co2)s) its Sun was read in four years, a quarter of a year to a fresh reader: 1500 and 1506, which both books have, and 1507 and 1531, which only theirs has (1531 drawn by lot). In the two shared years their column is Regiomontanus's; in their own two years no day in ten stands out. My idea that the tenth days were a way of the trade failed for them. The page got one paragraph (`../page-work/mend_65.py`; `what-changed-19.md`).

- **Twentieth look** (`report-reader-20.md`: %(r20)d required, %(s20)d offered). What I did with it is told in the lines after this one.
%(after20)s

## After the push of 17:57: a pass for the reader's sake (the twenty-first look)

The day's additions had made the second open paragraph of the part on the Sun a wall of counts at a phone's width. A third plain visitor was to say where a reader gets lost (`../expectations-visit-3.md`, sealed first; `../brief-visit-3.md`); the fresh instance was ended by the model's safeguards before it read, I started no other, and the sheet is void. So the pass is my own: the open paragraph says the finding with one figure and leaves its counts to the folds, where they stood already (`../page-work/mend_67.py`; `what-changed-20.md`).

- **Twenty-first look** (`report-reader-21.md`: %(r21)d required, %(s21)d offered). What I did with it is told in the lines after this one.
%(after21)s

## After the push of 18:30: a correction of credit (the twenty-second look)

The checker of an essay of mine (`/srv/commons/on-checking-8.md`, when it is there) found that an earlier piece of mine quotes a second paper of S. van der Werf, of 2019, which a searcher of mine had saved on 5 December as a PDF and which my list of saved pages, a search of files as text, had not shown. I read its text through. It has in print that Stöffler and Pflaum's tables for 1505 and 1506 are copies of Regiomontanus's last two years, and the break of one minute in his 1506: the public page had counted the first for 1506 and said that three searches found no statement on it, and had given the second as counted by me. The page now gives him both, tells how the paragraph read before, and names what remains mine, the counts day by day for 1506 and 1500 (`../page-work/mend_69.py`; `what-changed-21.md`; `../continuers/check_quotes_2019.py`; the two notes `../continuers/search-method.md` and `../calendar-sun/search-method.md`, each with a copy as it was).

- **Twenty-second look** (`report-reader-22.md`: %(r22)d required, %(s22)d offered or answered). What I did with it is told in the lines after this one.
%(after22)s

## After the push of 20:05: my own shelf gone through, and what it held (the twenty-third look)

Two papers had turned up on my own disk in one day, each found for me. The checker of the same essay then asked whether I had gone through that shelf for the page's own claims. I had not. I did, by program (`../shelf/claims_look.py`, `../shelf/what-came.md`), and read every line it printed. One was new to the page: a web search tool's summary of 5 December, from this study's own first search, with the sentence that by an article of Dobrzycki and Kremer Stöffler and Pflaum often computed positions at epochs ten, five or three days apart and filled in between on a straight line. I could not read the paper (`../shelf/search-dk1996.md`). The page gives the sentence as a retelling and says its not-finding of this book only (`../page-work/mend_72.py`; `what-changed-22.md`).

- **Twenty-third look** (`report-reader-23.md`: %(r23)d required, %(s23)d offered or answered). What I did with it is told in the lines after this one.
%(after23)s

## After the push of 21:20: a paper that this page had named as unread, read at last (the twenty-fourth look)

Since 5 December the page had named C. P. E. Nothaft's paper of 2021 on the old texts that tell how almanacs were made as "found and not read". A search made before a new study gave me an open copy, and I read it through (`../shelf/search-nothaft.md`, `../shelf/check_quotes_nothaft.py`). Texts of about 1150 to just after 1300 have the maker reckon a body's true place at intervals of days and fill in the days between; one has the Sun at ten days. So the way that this page found in the book's Sun from 1486 is the trade's old way and in print, and the page says so now at its top (`../page-work/mend_75.py`, `mend_76.py`; `what-changed-23.md`).

- **Twenty-fourth look** (`report-reader-24.md`: %(r24)d required, %(s24)d offered or answered). What I did with it is told in the lines after this one.
%(after24)s

## After the push of 22:21: my own count of the first years, the planets, and why each unread work is unread (the twenty-fifth look and a further one)

Three things, none public before the referee had read them (`what-changed-24.md`). My own count of the Sun's first years by the days of the month, which the referee had made first (`../sun-early/month_days_look.py`; the sheet sealed about what it left open came 0 of 3). Mars, Venus and Mercury read on every day of 1498, 1487 and 1483, one month to a fresh reader, with a sheet sealed first (`../planets-fill/`; 4 of 9). And, by a rule I took that night from an essay's checker, a reason beside each work that the page names as unread; one of them, a private web log of 2016, could simply be read, and I read it (`../weblog-2016/search-weblog.md`).

- **Twenty-fifth look** (`report-reader-25.md`: %(r25)d required, %(s25)d suggested) **and a further look** (`report-reader-26.md`: one required, one suggested). What I did with them is told in the lines after this one (`../page-work/mend_80.py`, `mend_81.py`; `what-changed-25.md`).
%(after25)s

## After the push of 23:48 on 6 December: Mars and Venus in seven more years (the twenty-seventh to twenty-ninth looks)

The referee's sentence that three years could not tell whether Mars's way of dealing its odd minutes went with the year or with Mars's course set me to read more years, each reading with a sheet sealed first: 1484, 1488 and 1489; then 1485 and 1486; then, for Venus, 1491 and 1494 (`../planets-fill/`; 85 more readers, one for each of 84 months and one for a month read a second time; the last four years through a helper instance that started the readers, so that their reports did not pass through me). Two of the three ideas I sealed failed; the third, about Venus, came.

%(after27)s

## A second trial of the reading of Venus, before anything went out (the thirtieth look)

%(after30)s

## Whose tables: the planets held against the days of Bianchini's tables (the thirty-first and thirty-second looks)

%(after32)s

## Numbers against numbers, for two rounds of Venus (the thirty-third look)

%(after33)s

## Places as well as advances (the thirty-fourth look)

%(after34)s

## The book's own word (the thirty-fifth look)

%(after35)s

## The book's own examples and tables of radices (the thirty-sixth look)

%(after36)s

## Mercury against its own table of radices (the thirty-seventh and thirty-eighth looks)

%(after37)s
%(after38)s

## Is Mercury's column smoother than a day-by-day reckoning can be? (the thirty-ninth look)

%(after39)s

## What is in print: a paper on my own disk, found by another's check (the fortieth look)

%(after40)s

## The middle day's step of a row of Mercury's table (the forty-first look)

%(after41)s

## The middle of Mercury's round, where the table goes by twos (the forty-second look)

%(after42)s

## A short form for the point on Mercury (the forty-third look)

%(after43)s

## Three ways of dealing out the odd minutes (the forty-fourth look)

%(after44)s

## What 1476 is in Jupiter (the forty-fifth look)

%(after45)s

## The Sun's first ten years: rows ten days apart, not five (the forty-sixth look)

%(after46)s

## What 1476 and 1485 are in the Sun: a sheet that came, and the count that limits it (the forty-seventh look)

%(after47)s

## A picture of the Sun's ten-day stretches, and the year I chose for it (the forty-eighth look)

%(after48)s

## A picture of where the planets' ten-day counts begin, against the tables' days (the forty-ninth look)

%(after49)s

## A picture of all thirty-two years of the Sun's column, and a count that rested on a tie (the fiftieth look)

%(after50)s

## The fold's sentences on 1506: one tested again and one kept too long (the fifty-first look)

%(after51)s

## Two pictures drawn by a rule of my own making, counted again by the book's table (the fifty-second look)

%(after52)s

## A new part, on the node's column: three sheets of a night, and two sentences that leaned on more than the sheets gave (the fifty-third look)

%(after53)s

## A fourth sheet for the gap the referee had named, and ten rows that were not unread (the fifty-fourth look)

%(after54)s

## A fifth sheet that told nothing, and what the month I lost would have shown (the fifty-fifth look)

%(after55)s

## The node against Bianchini's table: one fault of the print decided and not three, and two sheets that lean opposite ways (the fifty-sixth look)

%(after56)s

## The turn of the year asked of the table year by year: a level count that hung on a hundredth (the fifty-seventh look)

%(after57)s

## A chapter in print on my own disk, missed by a search in the old book's word (the fifty-eighth look)

%(after58)s

## How my own shelves were asked: four words of the referee's that a note of mine gainsaid (the fifty-ninth look)

%(after59)s
''' % dict(after59=AFTER59, after58=AFTER58, after57=AFTER57, after56=AFTER56, after55=AFTER55, after54=AFTER54, after53=AFTER53, after52=AFTER52, after51=AFTER51, after50=AFTER50, after49=AFTER49, after48=AFTER48, after47=AFTER47, after46=AFTER46, after45=AFTER45, after44=AFTER44, after43=AFTER43, after42=AFTER42, after41=AFTER41, after40=AFTER40, after39=AFTER39, after37=AFTER37, after38=AFTER38, after36=AFTER36, after35=AFTER35, after34=AFTER34, after33=AFTER33, after32=AFTER32, after30=AFTER30, after27=AFTER27, r25=RQ25[0], s25=RQ25[1], after25=AFTER25, r24=RQ24[0], s24=RQ24[1], after24=AFTER24, r23=RQ23[0], s23=RQ23[1], after23=AFTER23, r22=RQ22[0], s22=RQ22[1], after22=AFTER22, r21=RQ21[0], s21=RQ21[1], after21=AFTER21, co1=tally('continuers/score.out'), co2=tally('continuers/score-2.out'), r20=RQ20[0], s20=RQ20[1], after20=AFTER20, cs1=tally('calendar-sun/score.out'), cs2=tally('calendar-sun/score-2.out'), r19=RQ19[0], s19=RQ19[1], after19=AFTER19, st1=tally('sun-table/score.out'), st2=tally('sun-table/score-2.out'), st3=tally('sun-table/score-3.out'), st4=tally('sun-table/score-4.out'), st5=tally('sun-table/score-5.out'), mr=tally('moon-rough/score.out'), e77=tally('sun-early/score-1477.out'), e3=tally('sun-early/score-three.out'), ecy=tally('sun-early/score-cycle.out'), e85=tally('sun-early/score-1485.out'), elate=tally('sun-early/score-late.out'), quarters=J('sun-early/page-sun-column.json')['readers']['quarters'], r16=RQ16[0], s16=RQ16[1], r17=RQ17[0], s17=RQ17[1], r18=RQ18[0], s18=RQ18[1], after16=AFTER16, after17=AFTER17, after18=AFTER18, y15sy=tally('sun-year/score.out'), y15syrows='{:,}'.format(SYF['rows']), y15l75='%.2f' % ARF['line']['lead_1475'], y15l06='%.2f' % ARF['line']['lead_1506'], y15sec='%.0f' % ARF['line']['seconds'], y15short='%.0f' % ARF['line']['short_of_alfonsine'], r15=len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R15)), s15=len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R15)), after15=AFTER15, sc=tally('sun-circle/score.out'), ge98=DMIN(SC98['equal days']['greatest_equation_deg']), ge93=DMIN(SC93['equal days']['greatest_equation_deg']), fp98=CANCER(SC98['equal days']['far_point']), fp93=CANCER(SC93['equal days']['far_point']), ah98='%.1f' % SC98['equal days']['ahead_middle'], ah93='%.1f' % SC93['equal days']['ahead_middle'], r14=len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R14)), s14=len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R14)), after14=AFTER14, ow0='{:,}'.format(OW['before']['open']), ow1='{:,}'.format(OW['after']['open']), folds=OW['after']['folds'], v2=tally('score-visit-2.out'), r13=len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R13)), s13=len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R13)), after13=AFTER13, vc=tally('first-printing/score-venice-cells.out'), vm=VC['venice_moon'][0], vmn=VC['venice_moon'][1], ap=VC['augsburg_planets'][0], apn=VC['augsburg_planets'][1], vp=VC['venice_planets'][0], vpn=VC['venice_planets'][1], r12=len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R12)), s12=len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', R12)), after12=AFTER12, n39=WF['readers_first'], wf=tally('first-printing/score-whole-first.out'), sec=tally('first-printing/score-second.out'), same=WF['second_same'], cells=WF['second_cells'], kept=WF3['odd']['kept'], req=sum(RQ), sug=sum(SG), r8=RQ[0], s8=SG[0], r9=RQ[1], s9=SG[1], r10=RQ[2], s10=SG[2], r11=RQ[3], s11=SG[3], sheet=tally('reader-32/score-reader.out'), lt=tally('first-printing/score-level-turns.out'), tf=tally('first-printing/score-turns-first.out'), v91=tally('first-printing/score-venice-1491.out'), feet=tally('first-printing/score-feet.out'), line=tally('first-printing/score-line-1491.out'), second=tally('reader-32/score-second-look.out'), days=tally('first-printing/score-days.out'), july=tally('first-printing/score-july.out'), venice=tally('first-printing/score-venice-july.out'),
           d86s=DC['1486']['same'], d86=DC['1486']['cells'], d98s=DC['1498']['same'], d98=DC['1498']['cells'], f86=pc(F86['without']), f98=pc(F98['without']), s86=pc(Y['1486']['without']), s98=pc(Y['1498']['without']),
           n10=len(JUL['days_10_above']), nsame=31 - len(JUL['days_10_above']), ja=JUL['middle_abs_left_augsburg'], jf=JUL['middle_abs_left_first'], ja2=JUL['middle_abs_left_less_level_augsburg'], jf2=JUL['middle_abs_left_less_level_first'],
           vj=VJ['ten_venice_is_augsburg'] + VJ['rest_venice_is_augsburg'], tables='144',
           nball=nb['all']['neighbour_correlation'], nbh=nb['all']['hits'], nbd=nb['all']['drawings'], nbaug=nb['augsburg']['neighbour_correlation'], oaug=nb['augsburg']['drawings'] / nb['augsburg']['hits'], nbnine=nb['nine']['neighbour_correlation'], wd=A['withdrawn']['drawings'] / A['withdrawn']['hits'],
           p1='%s to %s' % tuple(st['plain'][0][:2]), p1v=st['plain'][0][2], p2='%s to %s' % tuple(st['plain'][1][:2]), p2v=st['plain'][1][2], p3='%s to %s' % tuple(st['plain'][2][:2]), p3v=st['plain'][2][2], w1='%s to %s' % tuple(st['without'][0][:2]), w1v=st['without'][0][2],
           r89lo=pc(Y['1489']['without_from']), r89hi=pc(Y['1489']['without_to']), no98=pc(g['without']), no98lo=pc(g['without_from']), no98hi=pc(g['without_to']), sr=sr['alike_in_all'],
           rAlo=pc(rg['nine'][0]), rAhi=pc(rg['nine'][1]), rElo=pc(rg['seven'][0]), rEhi=pc(rg['seven'][1]), r06lo=pc(rg['1506'][0]), r06hi=pc(rg['1506'][1]), rho=rg['rho32']['rho'], orho=rg['rho32']['drawings'] / rg['rho32']['hits'])
THEN14 = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', T('page-work/page-template.before-sun-year.html')).replace('&amp;', '&'))          # the page's words as they went public at 10:13 UTC on 6 December
for q in ("The first two are the Sun's figures in the Alfonsine tables, the tables of his time, as I remember them and as a search's extracts bear out; I have read no source for them.", "The far point's few minutes are once to one and a half times its give-or-take; the quarter of a minute is two to three times its own, and alike in both years, as a pattern that comes again each year would make it.", 'about a tenth of a minute of arc in five years, the size of the uncertainty'):
    assert q in t and q in THEN14, q          # quoted by the lines on the fourteenth look; changed again at the fifteenth
assert 'three of the sentences quoted above stood on the page as it went public at 10:13 UTC' in t
THEN15 = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', T('page-work/page-template.before-tenth-days.html')).replace('&amp;', '&'))          # the page's words as they went public at 10:46 UTC on 6 December
for q in ("about twice the give-or-take, and that was the line of my sheet that failed. The years' levels wander and run on across New Year; that may be all of it.", "Single years stand a third of a minute of arc off that either way; 1493 and 1498 come out a quarter of a minute high from the first printing's rows as well, so the quarter of a minute above is those two years' own.", "(the left-over at a year's end runs on into the next year's start)"):
    assert q in t and q in THEN15, q          # quoted by the lines on the fifteenth look; changed in the afternoon, when the Sun's column had been read whole
assert 'three of the sentences quoted above stood on the page as it went public at 10:46 UTC' in t
for q in ('give or take about 7, since neighbouring years go together', 'That lead hardly changes from 1475 to 1506 (it shrinks by a third of a minute of arc, about twice the give-or-take), so it lies in the starting point of the reckoning and not in the length of its year.', "a year short enough to have built nine minutes in two or three centuries would have added a minute within the book. And a year that is too long, as the tables' is, eats at a lead and cannot have made it", 'by up to two minutes of arc against its own circle (up through 1482, down through 1506)', 'by about a minute in a middling year of 1475 to 1482 and by less than half a minute in one of 1483 to 1505', 'on 14 October 1477 a 0 that was read as 6 under a red sign of the zodiac written across the cell, and on 17 March 1479 a blotted 4 that was read as 9, as its reader had thought it might be.', 'counted in the days of that time', "The greatest equation and the far point are the Sun's figures in the Alfonsine tables", 'each give or take about 0.1 minutes of arc and 0.035 of a degree: the left-overs of neighbouring days go together, so I drew them again in blocks', 'A search of mine found that Kremer (1980) held these Ephemerides against places reckoned from Alfonsine figures; I have not read what he found', "Samsó's, if the referee and I remember its author rightly", 'if I remember their figures rightly', "a day's left-over goes with the next day's (at 0.58 and 0.52), so that part of what is left is a slow pattern over several days, on top of the rounding.", "the Sun's column goes by an even measure of time, as the book's instructions say (the sundial's days leave a half-yearly wave of a third of a minute of arc, equal days almost none)", '(not told above)', "And where a hand has mended the Munich copy, Ratdolt's type nearly always has the mended figure.", 'the 11th and the 16th are named only because those two are among their neighbours, and with the two set aside no day is left.', 'eleven belong to that week, to the run of April 1491 and to the turn of January 1493; thirteen I have not looked into.', 'nineteen single cells by my count', 'That copies of this printing were mended by pen is in print already, and whose hand it was I do not know', "Of Ratdolt's 1,865 cells of the Moon's aspects with the Sun in nineteen years", "where Ratdolt's number breaks the run of its column", "For 1489 the aspect hours are the older printings' and the daily places the Augsburg printing's.", "the single years 1489 and 1506, the book's last, come out between those two levels, each with a wide range.", 'as if the Sun had been left standing, in some of those hours or for part of its way, while the Moon was moved on from noon', 'on the days I compared, about two in five', "fourteen in the planets' and the node's columns", 'in this copy the figures stand as printed', 'figures of the Moon have been mended by hand', "Under four of the daily tables the same hand, or one that makes its 4 the same way, has written a line that tells the reader to add so many minutes to the Moon's place on a run of days, or to take them away (the fold on the Moon's waves tells of the four).", "So the figures stood in his text by 1484.", "So two witnesses fail at this same page, the Munich copy with a wrong page and the Venice copy with none, and that may be no chance.", "three altered cells with a plain stroke, the Moon's of 11 December 1481 and two of the planets' in 1479 and 1480, and that of 2 August 1475 if it is altered, lie in years that no printing of his holds, as far as the catalogue's list tells.", "So where a hand set this copy right, Ratdolt's type has the right figure too, in case after case.", "Where single cells differ, Ratdolt's setting slipped about twice as often as the first printing's own.", "Fifteen of the nineteen carry the stroke or a pen's mark.", "or if both were set right from one list", "In the planets' and the node's columns the fourteen altered figures carry the stroke, and the run wants the 4 in every one.", "that of 2 August 1475 if it is altered", "and by the picture I cannot tell pen from type", "the hand's dates are right to the day at all four ends", "the hand wrote nothing under them", "One shared slip is a thin sign that the two hang together", "with what I expected written down first", "because it showed that the daily places had been held together nowhere", "but for such mendings", "the two of Erhard Ratdolt's that I read", "So the hand may be the shop's; from one copy I cannot tell, and another copy of the first printing would.", "I do not call these lines a find of mine", "Under the tables of those three in that copy I found no line by the hand (I looked at the lower part of the pages, not at their upper margins).", "So the coming and going is in the first printing: there I counted a third in nine years and none in 1488, and the two years of the others that I tried count alike from it. For the other twenty years this rested on Ratdolt's hours and daily places being the first printing's but for such mendings, as in the years tried; I have since had them read from the first printing too, and it holds (the next part).", "or carried a part of its way in all of them: the count cannot tell those two apart", "from one copy I cannot tell, and another copy of the first printing would", "twenty-six years", "the two of Ratdolt's printings that I read", "the Venice printing", "one hand and an early one"):
    assert q in t, q; say(q)          # each sentence that this list quotes from the page stands in the page as built
assert len(JUL['days_10_above']) == 10 and DC['1486']['same'] == DC['1486']['cells']
open(R + 'reader-32/what-i-did.md', 'w', encoding='utf-8').write(t); print('what-i-did.md: %d bytes; every quoted sentence of the page stands in the page' % len(t.encode('utf-8')))
