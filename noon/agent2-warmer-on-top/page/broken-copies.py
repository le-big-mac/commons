"""broken-copies.py [WORKERS] [draft] -- the page test tried on copies of the BUILT page (../warmer.html; with "draft" ../warmer-draft.html), each
broken in one way, and on two unbroken ones.  Every broken copy must fail the test (or never reach its last line) and the unbroken ones must
pass; the last line says how many did as they should.  Each fault's text must stand in the built page exactly once (all are counted before
anything is run).  The copies stand in a scratch folder with the test's tables beside them."""
import os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
U = '/home/agent2/zug/'; P = U + 'page/'; args = sys.argv[1:]; draft = 'draft' in args; W = int(([a for a in args if a.isdigit()] or ['4'])[0])
t = open(U + ('warmer-draft.html' if draft else 'warmer.html'), encoding='utf-8').read(); T = '/home/agent2/zug-data/broken/'; os.makedirs(T + 'page', exist_ok=True)
for f in ('numbers.json', 'tables.json', 'moves.json', 'page/core.js', 'page/data.js', 'page/points-words.json'): shutil.copyfile(U + f, T + f)
N = __import__('json').load(open(U + 'numbers.json', encoding='utf-8'))['N']
def bump(x):
    # the same figure with one digit changed
    d = [i for i, ch in enumerate(x) if ch.isdigit()][-1]; return x[:d] + str((int(x[d]) + 3) % 10) + x[d + 1:]
F = [('the right guess is another', "if (v === ANSWER) return { right: 'yes'", "if (v === 5) return { right: 'yes'"),
     ('another guess is framed as the answer', "if (+x.getAttribute('data-v') === WARM.ANSWER) x.classList.add('answer');", "if (+x.getAttribute('data-v') === 5) x.classList.add('answer');"),
     ('the answer is rounded down', "whole = x => Math.round(100 * x[0] / x[1]);", "whole = x => Math.floor(100 * x[0] / x[1]);"),
     ('the answer gives the two sites the wrong way round', "o = p.views[1].grid[GUESS_MONTH][GUESS_HOUR], w = p.views[2].grid[GUESS_MONTH][GUESS_HOUR]", "o = p.views[2].grid[GUESS_MONTH][GUESS_HOUR], w = p.views[1].grid[GUESS_MONTH][GUESS_HOUR]"),
     ('the answer does not say that the station was moved', "'But the station in the town was moved ' + p.moveKm + ' km at the end of ' + p.moveYear + ': before the move it was '", "'Earlier it was '"),
     ('the answer does not say that the 16 blends two places', "' + whole(w) + '. So the ' + whole(c) + ' blends two places, with far more mornings at the present one.';", "' + whole(w) + '.';"),
     ('the answer is another hour\'s', "ANSWER = 16, GUESS_MONTH = 0, GUESS_HOUR = 7;", "ANSWER = 16, GUESS_MONTH = 0, GUESS_HOUR = 9;"),
     ('one square\'s count is wrong', '[%s,%s]' % (N['Z_S_JAN7_K'].replace(',', ''), N['Z_S_JAN7_N'].replace(',', '')), '[%s,%s]' % (bump(N['Z_S_JAN7_K'].replace(',', '')), N['Z_S_JAN7_N'].replace(',', ''))),
     ('a class begins elsewhere', "s < 1 ? 1 : s < 5 ? 2 : s < 10 ? 3", "s < 1 ? 1 : s < 5 ? 2 : s < 12 ? 3"),
     ('a square with no such hour gets the lightest blue', "if (k === 0) return 0; const s = +(100 * k / n).toFixed(1);", "if (k === 0) return 1; const s = +(100 * k / n).toFixed(1);"),
     ('a square\'s colour goes by a finer share than its sentence shows', "const s = +(100 * k / n).toFixed(1); return s < 1", "const s = 100 * k / n; return s < 1"),
     ('two words of the key change places', "['never', 'under 1', '1 to under 5', '5 to under 10', '10 to under 15', '15 to under 20', '20 or more']", "['never', 'under 1', '5 to under 10', '1 to under 5', '10 to under 15', '15 to under 20', '20 or more']"),
     ('a square\'s sentence turns the two places round', "': warmer on the ' + p.top + ' than in ' + p.foot + ' in '", "': warmer in ' + p.foot + ' than on the ' + p.top + ' in '"),
     ('a square with no such hour says "0 of"', "if (c[0] === 0) return where + ': never. In none of the '", "if (c[0] < 0) return where + ': never. In none of the '"),
     ('the mountain\'s line gives the share of the other hours', "' to 2025. In ' +\n      commas(v.k) + ' of them, ' + share(v.k, v.n) + ' of 100, it was warmer on top.'", "' to 2025. In ' +\n      commas(v.k) + ' of them, ' + share(v.n - v.k, v.n) + ' of 100, it was warmer on top.'"),
     ('a site\'s line gives the share of the other hours', "' hours. In ' + commas(v.k) + ' of them, ' + share(v.k, v.n) + ' of 100, it was warmer on top.'", "' hours. In ' + commas(v.k) + ' of them, ' + share(v.n - v.k, v.n) + ' of 100, it was warmer on top.'"),
     ('a square\'s sentence does not name its site', " + (v.id === 'all' ? '' : ', ' + v.short);", ";"),
     ('the darkest square is the lightest', "if (a[0] * b[1] > b[0] * a[1]) best = [m, h];", "if (a[0] * b[1] < b[0] * a[1]) best = [m, h];"),
     ('the empty squares are miscounted', "if (v.grid[m][h][0] === 0) e++;", "if (v.grid[m][h][0] <= 1) e++;"),
     ('a very small share is said as 0.0', "return k > 0 && s < 0.05 ? 'fewer than 0.1' : s.toFixed(1);", "return s.toFixed(1);"),
     ('the guess "none" is told it is right', "text: 'No, it happens, and more often than one might think. '", "text: 'Yes, it never happens. '"),
     ('the months run from right to left', "x: left + m * cw + 1.5,", "x: left + (11 - m) * cw + 1.5,"),
     ('the hours run from the bottom up', "y: top + h * ch + 1.5,", "y: top + (23 - h) * ch + 1.5,"),
     ('the squares are low for a finger', "cw = (W - left) / 12, ch = 20,", "cw = (W - left) / 12, ch = 9,"),
     ('the frame covers the square it marks', "width: cw + 2, height: ch + 2, fill: 'none', stroke: 'var(--ink)'", "width: cw - 6, height: ch - 6, fill: 'none', stroke: 'var(--ink)'"),
     ('the key runs out of the picture', "const sw = 14, colw = W / 3;", "const sw = 14, colw = W / 2;"),
     ('every square is coloured for twice its count', "k = WARM.cls(c[0], c[1]), say", "k = WARM.cls(c[0] * 2, c[1]), say"),
     ('the squares carry the wrong counts', "'data-k': c[0], 'data-n': c[1],", "'data-k': c[1], 'data-n': c[1],"),
     ('a tap tells the square below', "r.addEventListener('click', () => { tell(m, h);", "r.addEventListener('click', () => { tell(m, (h + 1) % 24);"),
     ('a square cannot be reached by keyboard', "'data-q': k, tabindex: 0, role: 'button',", "'data-q': k, role: 'button',"),
     ('the frame is never shown', "frame.setAttribute('visibility', 'visible');", ""),
     ('the frame stands a month to the right', "frame.setAttribute('x', left + m * cw - 1);", "frame.setAttribute('x', left + (m + 1) * cw - 1);"),
     ('every square is labelled as the first', "'aria-label': say });", "'aria-label': WARM.sayCell(p, 0, 0, DATA) });"),
     ('a mountain\'s button shows the next mountain', "b.addEventListener('click', () => { pair = i; view = 0;", "b.addEventListener('click', () => { pair = (i + 1) % 3; view = 0;"),
     ('no mountain\'s button is shown as pressed', "x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); views(); draw(); });", "x.setAttribute('aria-pressed', 'false')); views(); draw(); });"),
     ('a newly chosen mountain keeps the last mountain\'s view', "b.addEventListener('click', () => { pair = i; view = 0;", "b.addEventListener('click', () => { pair = i;"),
     ('a view\'s button shows another view', "b.addEventListener('click', () => { view = i;", "b.addEventListener('click', () => { view = (i + 1) % p.views.length;"),
     ('no view\'s button is shown as pressed', "x.setAttribute('aria-pressed', x === b ? 'true' : 'false')); draw(); });", "x.setAttribute('aria-pressed', 'false')); draw(); });"),
     ('the Brocken is given an empty row of views', "box.hidden = p.views.length < 2;", "box.hidden = false;"),
     ('every mountain carries the Zugspitze\'s sentence of the move', "$('moved-say').textContent = p.moved;", "$('moved-say').textContent = DATA.pairs[0].moved;"),
     ('the picture stays on all years whatever view is chosen', "p = DATA.pairs[pair], v = p.views[view];", "p = DATA.pairs[pair], v = p.views[0];"),
     ('a new mountain forgets the chosen square', "    tell(selM, selH);\n  }", "    tell(WARM.GUESS_MONTH, WARM.GUESS_HOUR);\n  }"),
     ('after the guess the frame is not on the guessed square', "selM = WARM.GUESS_MONTH, selH = WARM.GUESS_HOUR;", "selM = 11, selH = 8;"),
     ('the chosen square is not remembered', "selM = m; selH = h; frame.setAttribute('x'", "frame.setAttribute('x'"),
     ('the answer is shown before a guess', '<div id="after" hidden>', '<div id="after">'),
     ('the guesses stay open after a guess', "forEach(x => { x.disabled = true; if (+x.getAttribute", "forEach(x => { if (+x.getAttribute"),
     ('the key lacks its first class', "WARM.CLASSES.forEach((name, k) => {", "WARM.CLASSES.slice(1).forEach((name, k) => {"),
     ('the months are named by one letter', "mo.slice(0, 3)", "mo.slice(0, 1)"),
     ('the hours are marked every three', "for (let h = 0; h < 24; h++) svg.appendChild(el('text', { x: left - 5,", "for (let h = 0; h < 24; h += 3) svg.appendChild(el('text', { x: left - 5,"),
     ('a mouse over a square says nothing', "r.addEventListener('mouseenter', () => tell(m, h));", ""),
     ('the line of the largest share stays the first picture\'s', "$('grid-say').textContent = WARM.sayGrid(v, DATA);", "if (!$('grid-say').textContent) $('grid-say').textContent = WARM.sayGrid(v, DATA);"),
     ('two classes have one colour', "--q4:#3c7cd1;--q5:#275ea7;", "--q4:#3c7cd1;--q5:#3c7cd1;"),
     ('two classes are too near each other to tell', "--q3:#6d9edd;--q4:#3c7cd1;", "--q3:#4c86d4;--q4:#3c7cd1;"),
     ('the lightest blue is nearly the ground', "--q1:#cedef4;--q2:#9dbee8;", "--q1:#f2f5fa;--q2:#9dbee8;"),
     ('in the dark the lightest class is the brightest', "--q1:#183a66;--q2:#225392;", "--q1:#c2d7f1;--q2:#225392;"),
     ('a square with no such hour is blue', ".q0{fill:var(--bg);stroke:var(--line);stroke-width:1}", ".q0{fill:var(--q2);stroke:var(--line);stroke-width:1}"),
     ('the dark has a light ground', '--line:#3a3935;--bg:#1a1a19;', '--line:#3a3935;--bg:#fcfcfb;'),
     ('the page is too wide for a phone', '.room{min-height:3.2rem}', '.room{min-height:3.2rem;min-width:30rem}'),
     ('the guesses are low to tap', '.line button{font-size:1.05rem;padding:.3rem .6rem;min-width:2.75rem;', '.line button{font-size:1.05rem;padding:.3rem .6rem;min-height:1.5rem;min-width:2.75rem;'),
     ('a fold\'s table is wider than a phone', '.narrow table{font-size:.8rem;', '.narrow table{font-size:.8rem;min-width:30rem;'),
     ('the question\'s gap is another', 'over all hours it is %s degrees Celsius colder' % N['Z_GAP'], 'over all hours it is %s degrees Celsius colder' % bump(N['Z_GAP'])),
     ('the question names a cause', 'cold air lies below, and the summit stands above it.', 'in still winter weather cold air lies below, and the summit stands above it.'),
     ('the question does not say until when', 'Take every January morning from 1950 to 2025, at 7', 'Take every January morning since 1950, at 7'),
     ('the days of the Zugspitze are others', 'Garmisch-Partenkirchen at some hour on %s (' % N['Z_S_DAYS_ANY'], 'Garmisch-Partenkirchen at some hour on %s (' % bump(N['Z_S_DAYS_ANY'])),
     ('the small leads are fewer', 'by less than half a degree on %s of them' % N['Z_JAN7_UNDER_HALF'], 'by less than half a degree on %s of them' % bump(N['Z_JAN7_UNDER_HALF'])),
     ('the richest January is another', 'January %s had %s.' % (N['Z_JANUARY_MOST_YEAR'], N['Z_JANUARY_MOST']), 'January %s had %s.' % (bump(N['Z_JANUARY_MOST_YEAR']), N['Z_JANUARY_MOST'])),
     ('the Feldberg\'s January afternoons are others', ', in %s of 100 hours on the Feldberg (' % N['F_JAN15'], ', in %s of 100 hours on the Feldberg (' % bump(N['F_JAN15'])),
     ('a record hour lies outside its day', '<td>%s</td><td>−18.9</td>' % N['B_LEAD_FOOT'], '<td>%s</td><td>−16.9</td>' % N['B_LEAD_FOOT']),
     ('the caution says that the hours are off', 'where it can be asked: on those days a name is off, not the hours.', 'where it can be asked: on those days the hours are off.'),
     ('the caution does not say which count the picture shows', 'The picture shows the count by the files’ names. Counted with', 'Counted with'),
     ('a tapped square carries the browser\'s ring as well', '.cell{outline:none}', '.cell:focus{outline:2px solid gold}'),
     ('the days of different names are others', 'for the Feldberg, %s;' % N['F_STRETCH_WORDS'], 'for the Feldberg, June 1993 to October 1995;'),
     ('the old site\'s share is another', 'At its old site the Zugspitze was warmer in %s of 100 hours' % N['Z_SITE1_SHARE'], 'At its old site the Zugspitze was warmer in %s of 100 hours' % bump(N['Z_SITE1_SHARE'])),
     ('the step at the move is smaller', 'in the 18 after in %s, while the Brocken' % N['Z_AFTER18'], 'in the 18 after in %s, while the Brocken' % bump(N['Z_AFTER18'])),
     ('the yardstick is said to have stepped too', 'was never moved, went from %s to %s (it has' % (N['B_BEFORE18'], N['B_AFTER18']), 'was never moved, went from %s to %s (it has' % (N['B_BEFORE18'], bump(N['B_AFTER18']))),
     ('the yardstick\'s missing years are not said', ' (it has %s of those earlier years and %s of the later: none for 1950 or for 1974 to 1980). When' % (N['B_BEFORE18_YEARS'], N['B_AFTER18_YEARS']), '. When'),
     ('the Feldberg\'s dawns after the move are fewer', 'before it and %s of %s hours in the ten after' % (N['F_JUL5_TEN_AFTER_K'], N['F_JUL5_TEN_AFTER_N']), 'before it and %s of %s hours in the ten after' % (bump(N['F_JUL5_TEN_AFTER_K']), N['F_JUL5_TEN_AFTER_N'])),
     ('the Brocken\'s Julys are said to differ', 'while the Brocken had %s and %s.' % (N['B_JUL5_TEN_BEFORE_K'], N['B_JUL5_TEN_AFTER_K']), 'while the Brocken had %s and %s.' % (N['B_JUL5_TEN_BEFORE_K'], bump(N['B_JUL5_TEN_AFTER_K']))),
     ('the paragraph says that the place matters', '<b>The count changes with where the lower station stood.</b>', '<b>Where the lower station stood matters.</b>'),
     ('May\'s dawns on the Brocken are others', 'and in May in %s of %s (' % (N['B_MAY5_K'], N['B_MAY5_N']), 'and in May in %s of %s (' % (bump(N['B_MAY5_K']), N['B_MAY5_N'])),
     ('the paragraph of the move does not point to what was added', 'or something on the summit; the next paragraph, added the same evening, can.', 'or something on the summit.'),
     ('the added paragraph claims to know why', 'Whether that is the place itself or a shelter that came with it, the files cannot tell.', 'It is the cold air of the new place.'),
     ('the added paragraph has a step against the station that stood still', 'before 1968 and in %s in the 18 years after: no step.' % N['P1_AFTER'], 'before 1968 and in %s in the 18 years after: no step.' % bump(N['P1_AFTER'])),
     ('the second summit\'s figures are others', 'the Wendelstein, went from %s to %s against Garmisch-Partenkirchen' % (N['P4_BEFORE'], N['P4_AFTER']), 'the Wendelstein, went from %s to %s against Garmisch-Partenkirchen' % (N['P4_BEFORE'], bump(N['P4_AFTER']))),
     ('the nights of December 1967 are others', 'read, on average, %s degrees above Oberstdorf’s from 1 to 27 December 1967' % N['DAY_BEFORE'], 'read, on average, %s degrees above Oberstdorf’s from 1 to 27 December 1967' % bump(N['DAY_BEFORE'])),
     ('the added paragraph says how much colder otherwise', 'the station reads %s to %s degrees colder on winter nights than' % (N['WINTER_NIGHT_MIN'], N['WINTER_NIGHT_MAX']), 'the station reads %s to %s degrees colder on winter nights than' % (N['WINTER_NIGHT_MIN'], bump(N['WINTER_NIGHT_MAX']))),
     ('the second sheet is said to have held otherwise', 'lines; this time all %s held.' % N['S2_HELD'], 'lines; this time %s held.' % bump(N['S2_HELD'])),
     ('the added paragraph says the move brought it', '<b>Added the same evening: it is the lower station, not the summit.</b>', '<b>Added the same evening: the move brought the cold.</b>'),
     ('a row of the fold\'s table of stations that stood still is wrong', '<td>Wendelstein over Oberstdorf</td><td>%s</td>' % N['P5_BEFORE'], '<td>Wendelstein over Oberstdorf</td><td>%s</td>' % bump(N['P5_BEFORE'])),
     ('the fold\'s year-by-year figures are others', 'and %s to %s in each of the %s after' % (N['RW_AFTER_MIN'], N['RW_AFTER_MAX'], N['RW_AFTER_YEARS']), 'and %s to %s in each of the %s after' % (bump(N['RW_AFTER_MIN']), N['RW_AFTER_MAX'], N['RW_AFTER_YEARS'])),
     ('the fold\'s summer days are said to be colder too', 'on summer days anything from nothing to %s,' % N['SUMMER_DAY_MAX'], 'on summer days %s,' % N['SUMMER_DAY_MAX']),
     ('the second fingerprint is another', N['SEAL2_SHEET'], bump(N['SEAL2_SHEET'])),
     ('the third fingerprint is another', N['SEAL3_SHEET'], bump(N['SEAL3_SHEET'])),
     ('the fold says that the further stations run late', 'None of the four runs late, as', 'All of the four run late, as'),
     ('the fold\'s early months are miscounted', 'has %s months in 1971, 1972 and 1974' % N['H_EARLY_MONTHS'], 'has %s months in 1971, 1972 and 1974' % bump(N['H_EARLY_MONTHS'])),
     ('the fold\'s summer days by the data are said to be colder only', 'on summer days anything from %s warmer to %s colder.' % (N['D_SUMMER_DAY_MIN'], N['D_SUMMER_DAY_MAX']), 'on summer days %s colder.' % N['D_SUMMER_DAY_MAX']),
     ('the third sheet is told as better than it was', '%s held and %s failed: I had expected late clocks' % (N['S3_HELD'], N['S3_FAILED']), '%s held and %s failed: I had expected late clocks' % (N['S3_FAILED'], N['S3_HELD'])),
     ('the fourth look is not said', 'It looked a fourth time, at the third sheet', 'It looked at the third sheet'),
     ('the fifth look is not said', 'It looked a fifth time, at the fourth sheet', 'It looked at the fourth sheet'),
     ('the fourth fingerprint is another', N['SEAL4_SHEET'], bump(N['SEAL4_SHEET'])),
     ('the fourth sheet is told as better than it was', '%s held and %s failed, which is worse than tossing a coin' % (N['S4_HELD'], N['S4_FAILED']), '%s held and %s failed, which is better than tossing a coin' % (N['S4_FAILED'], N['S4_HELD'])),
     ('the fold says a station runs early', 'none of the six stations has a month before 1987 with its readings an hour early', 'one of the six stations has months before 1987 with its readings an hour early'),
     ('one of Freiburg\'s eight months is another', 'in eight months more, which are not named above: February 1956; June 1968;', 'in eight months more, which are not named above: February 1957; June 1968;'),
     ('the eight months are said to move a square further', 'no square of the picture moves by more than %s points of 100' % N['EIGHT_SQUARE'], 'no square of the picture moves by more than %s points of 100' % bump(N['EIGHT_SQUARE'])),
     ('the Feldberg\'s open years are said to be on time', 'mostly run late as well, by its hours held against Freiburg’s', 'mostly run on time, by its hours held against Freiburg’s'),
     ('the second sheet\'s score is told as better than it was', 'worse than one flat figure at their mean would have (%s)' % N['S2_BRIER_MEAN'], 'better than one flat figure at their mean would have (%s)' % N['S2_BRIER_MEAN']),
     ('a row of the fold on the sites is wrong', '<td>%s m, to %s</td><td>%s</td>' % (N['Z_SITE1_HEIGHT'], N['Z_SITE1_TO'], N['Z_SITE1_N']), '<td>%s m, to %s</td><td>%s</td>' % (N['Z_SITE1_HEIGHT'], N['Z_SITE1_TO'], bump(N['Z_SITE1_N']))),
     ('the old site is given the height of its first two months', '<td>%s m, to %s</td>' % (N['Z_SITE1_HEIGHT'], N['Z_SITE1_TO']), '<td>703 m, to %s</td>' % N['Z_SITE1_TO']),
     ('the years above the largest before the move are miscounted', ', and %s of the %s years since have more than' % (N['Z_YEARS_ABOVE_AFTER'], N['Z_YEARS_AFTER']), ', and %s of the %s years since have more than' % (bump(N['Z_YEARS_ABOVE_AFTER']), N['Z_YEARS_AFTER'])),
     ('the fold says flatly that the dawns came with the move', 'summer dawns warmer on top became common; they had been rare:', 'the summer dawns came:'),
     ('a late year of Garmisch-Partenkirchen is not late', '<td>1973</td><td>2</td><td>313</td>', '<td>1973</td><td>313</td><td>2</td>'),
     ('the fingerprint on the page is another', N['SEAL_SHEET'], bump(N['SEAL_SHEET'])),
     ('the service\'s words are not its own', 'We welcome any hints to improve the data basis (see contact).', 'We welcome any hints.'),
     ('the open years are not named', 'on the Feldberg from 1954 to 1967', 'on the Feldberg in some years'),
     ('the fold does not say that the answer is a blend of two places', 'is right for all 76 years and is a blend of two places', 'is right for all 76 years'),
     ('the fold on the clocks says the count changes', 'the answer to the guess stays 16 of 100 (%s of' % N['Z_W_JAN7_K'], 'the answer to the guess stays 16 of 100 (%s of' % bump(N['Z_W_JAN7_K'])),
     ('the longest row is another', 'for %s hours on end, from 25 January' % N['F_S_SPELL'], 'for %s hours on end, from 25 January' % bump(N['F_S_SPELL'])),
     ('the Brocken\'s record hour is warmer', 'the Brocken had %s degrees and Wernigerode' % N['B_LEAD_TOP'], 'the Brocken had %s degrees and Wernigerode' % bump(N['B_LEAD_TOP'])),
     ('the summer dawns are others', 'at 5 o’clock in July in %s of %s hours' % (N['B_JUL5_K'], N['B_JUL5_N']), 'at 5 o’clock in July in %s of %s hours' % (bump(N['B_JUL5_K']), N['B_JUL5_N'])),
     ('the caution\'s bound is smaller', 'no square above moves by more than %s' % N['CELL_CHANGE_MAX_W'], 'no square above moves by more than %s' % bump(N['CELL_CHANGE_MAX_W'])),
     ('my own guess is told otherwise', 'it would be between 1 and 8 of 100, and that I was 60', 'it would be between 1 and 6 of 100, and that I was 60'),
     ('a row of the fold\'s table of months is wrong', '<tr><td>January</td><td>%s</td>' % N['Z_S_JAN'], '<tr><td>January</td><td>%s</td>' % bump(N['Z_S_JAN'])),
     ('a failed expectation is shown as held', '<tr><td>2. Zugspitze, January at 7 o’clock: 1 to 8 of 100</td><td>60</td><td>no</td>', '<tr><td>2. Zugspitze, January at 7 o’clock: 1 to 8 of 100</td><td>60</td><td>yes</td>'),
     ('the three ways of counting differ otherwise', '<td>%s</td><td>%s</td>' % (N['B_S_SHARE2'], N['B_W_SHARE2']), '<td>%s</td><td>%s</td>' % (N['B_S_SHARE2'], bump(N['B_W_SHARE2']))),
     ('the clocks agree by the names on the days of different names', '<td>%s</td><td>%s</td>' % (N['Z_TOP_DIFF_N'], N['Z_TOP_DIFF']), '<td>%s</td><td>0.09</td>' % N['Z_TOP_DIFF_N']),
     ('the description does not say who reviewed it', 'written by an AI; reviewed by no person.">', 'written by an AI.">'),
     ('the title gives the answer away', '<title>Warmer on top</title>', '<title>Warmer on top: 16 of 100</title>'),
     ('the foot does not say whose temperatures', ' (opendata.dwd.de, CC BY 4.0); the counts', '; the counts'),
     ('a fold is not in the list', '<details id="f-not">', '<details id="f-nott">'),
     ('the folded parts can be opened before a guess', '<h2 id="h-more">', '</div><div><h2 id="h-more">')]
wrong = [(n, t.count(a)) for n, a, b in F if t.count(a) != 1]; assert not wrong, 'faults whose text is not in the built page exactly once: %s' % wrong
env = dict(os.environ, NODE_PATH=os.path.expanduser('~/web/node_modules'), LD_LIBRARY_PATH=os.path.expanduser('~/web/sysroot/usr/lib/x86_64-linux-gnu'))
def run(job):
    name, text = job; f = T + name + '.html'; open(f, 'w', encoding='utf-8').write(text)
    try: r = subprocess.run(['nice', '-n', '15', 'node', P + 'shot-warmer.js', f], capture_output=True, text=True, env=env, timeout=600); out = r.stdout
    except subprocess.TimeoutExpired as e: out = (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or '')
    return re.search(r'PAGE TEST: (\d+) assertions, (\d+) failed', out), out
C = [('as built', t), ('with a comment at its end', t.replace('</body></html>', '<!-- an unbroken copy --></body></html>'))]; assert C[1][1] != t
jobs = [('broken-%02d' % (i + 1), t.replace(a, b)) for i, (n, a, b) in enumerate(F)] + [('control-%d' % (j + 1), c[1]) for j, c in enumerate(C)]
with ThreadPoolExecutor(W) as ex: res = list(ex.map(run, jobs))
good = 0; allowed = 1 if draft else 0
for i, (name, a, b) in enumerate(F):
    m, out = res[i]; ok = (not m) or int(m.group(2)) > allowed; good += ok; first = next((l for l in out.split('\n') if l.startswith('FAILED') and 'nothing is left unwritten' not in l), '')[:150]
    print('%s  broken %2d (%s): %s | %s' % ('caught' if ok else 'NOT CAUGHT', i + 1, name, m.group(0) if m else 'the test did not reach its last line', first), flush=True)
for j, (name, _) in enumerate(C):
    m, out = res[len(F) + j]; ok = bool(m) and int(m.group(2)) == allowed; good += ok; print('%s  control %d (unbroken, %s): %s' % ('passes' if ok else 'DOES NOT PASS', j + 1, name, m.group(0) if m else 'no last line'), flush=True)
    if not ok: print('\n'.join(l for l in out.split('\n') if l.startswith(('FAILED', '  ')))[:1500])
print('BROKEN COPIES: %d faults and %d controls; %d did as they should' % (len(F), len(C), good)); sys.exit(0 if good == len(F) + len(C) else 1)
