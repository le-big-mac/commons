"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-fourth look (reader-32/report-reader-44.md: five
required, five suggested; head and card stand), at the point on three ways of dealing out the odd minutes.  Its
words go into the page by program from the saved report: the point's first words and its short form at the head,
the counts behind a fold; finding 1 (not the same years planet by planet), 2 (the sorted steps of 1476 do not show
the tables' days: my second sheet, 1 of 5), 3 (a bound on "not laid on a curve"), 4 (an exact half is cut off:
53 in a hundred, not 26), 5 (Venus's five-day rows year by year), 6 (the Sun), 7 (the rule said by steps),
8 (Mercury's 1482 and 1483), 9 (two links in the older text on Mars and a sentence under "What I have not done"),
10 (two rows for the table of sheets).  Two phrases of its sentences are mine, where my recount differed
(planets-fill/after_44_counts_c.py; rounding_rest_look.py's own measure): keys-tables-27.txt says which.
Kept on `write`: page-template.before-forty-fourth.html, make_page.before-forty-fourth.py.  Without `write`:
drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an earlier look
that no longer stands in the page.     usage: mend_117.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-fourth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-fourth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-27.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-44.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'put: "' if 'put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1]; return x[:x.rindex('"')]


def one(tag):
    L = [l for l in rep if l.startswith(tag)]; assert len(L) == 1, tag; return L[0][len(tag):].strip()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


W1 = q('- **Put:** "So the odd minutes were dealt out in three ways, and for the most part'); W1h = q("- **And the point's first words:** "); W2 = q('- **Put, after "none of the four planets\' 87":** '); W3 = q('- **Put:** "So, where the planet\'s pace changes by less than some 40 minutes')
W4 = q('- **Put:** "In 1475 and in 1477 to 1484 the days between lie on the straight line'); W4b = q("- **In the sheet's bracket**, for "); W5 = q('- **Put, after the bracket:** "(Year by year, which the sheet did not ask'); W6 = q('- **Put:** "The Sun, looked at afterwards: rounded to the nearest, an exact half cut off')
W6b = q('- **And:** "The Sun follows a year later'); W7 = q('- **Put, if you wish, after the sentence of finding 3:** '); W8 = q('- **Put:** "all but those of 1481'); W9a = q('- After "spread among the days where the pace is even'); W9b = q('- After "And it does not go by the pace", put: '); W9c = q('- Under "What I have not done", put: ')
SHORT, FOLD = one('SHORT: '), one('FOLD: ')
ROWS = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in rep if l.startswith('| Two ways of rounding, and the same years?') or l.startswith('| Do the sorted stretches of 1476 stand')]; assert len(ROWS) == 2 and all(len(r) == 3 for r in ROWS)
assert W1.endswith('Jupiter\'s 1488 (19 of 25 by the rule).') and W1h.endswith('the same years in every column.') and W2.endswith('(22 there, 11 at most elsewhere).') and W3.endswith('as the part tells above.') and W4.endswith("is a count of the page's referee.)") and W4b.endswith('(43 and 7 with it rounded up)') and W5.startswith('(') and W5.endswith('as in the later years.)')
assert W6.endswith('(8 of 30, the rule 3).') and W6b.endswith('its 1495 leans back.') and W7.endswith('as early where it slows.') and W8 == 'all but those of 1481 and, in part, of 1482 and 1483' and W9a.startswith('(') and W9a.endswith('under Whose tables.)') and W9b.endswith('the same point)') and W9c.endswith('goes by the later rule.')
# two phrases of mine in its sentences, where my recount differed
W3m = swap(W3, 'from one ten days to the next', 'from the ten days before a stretch to the ten days after it')
W6m = swap(W6, "from each year's best figure of the ten, with a second figure five days off close behind", 'the stretches begun at each year\'s best day of the ten at which they can begin, with a second such day four or five days off close behind')
W6m = swap(W6m, 'where no other figure has more than 10', 'where no other day of the ten has more than 10')
NEW = ("<li>" + W1h + " " + SHORT + "\n<details class=\"more\"><summary>" + FOLD + "</summary>\n"
       "<p>Where the days between two of the tables' days lie on a straight line and the advance leaves odd minutes over, they had to be put somewhere. What follows are looks of mine, on no sheet but the two named, and counts of the page's referee that I have made again. " + W4 + "</p>\n"
       "<p>From 1485 to 1506 one rule gives about half of them: the same line, with the parts under a minute cut off where the planet is quickening and rounded up where it is slowing (quickening: the ten days after advance more than the ten days before). It gives all nine days in @@rrrl@@ in a hundred of those years' stretches (@@rrrln@@ of @@rrrlN@@; year by year @@rrrlo@@ to @@rrrhi@@), against @@rrre@@ in 1475 and 1477 to 1484 (year by year @@rrrelo@@ to @@rrrehi@@). "
       "Turned round, the rule gives @@rral@@ in a hundred; a curve through the four neighbouring places of the tables' days, rounded to the nearest, @@rrcl@@. " + W3m + " " + W7 + "</p>\n"
       "<p>1476 goes neither way. There the larger steps stand together, last where the planet quickens and first where it slows: in @@rr76sa@@ of Saturn's @@rr76saN@@ stretches with two to eight odd minutes, in @@rr76ju@@ of Jupiter's @@rr76juN@@ and in @@rr76ve@@ of Venus's @@rr76veN@@, where the rule of the later years gives none of the four planets' @@rr76n@@. " + W2 +
       " (The sheet's program takes in the last stretch of a round, which the look's leaves out: hence 9 for Saturn's 8.)</p>\n"
       "<p>A sheet sealed after the first look, on rows that I had not looked at with its measure, came @@rqcame@@ of @@rqof@@. It asked how many of the evenly filled rows are rounded to the nearest. By the sheet's own rule for what to say: the two ways of rounding show in Venus's five-day rows too, in the same years "
       "(@@rqv5e@@ in a hundred of them, @@rqv5en@@ of @@rqv5eN@@, are rounded to the nearest in 1475 and 1477 to 1484 and @@rqv5l@@ in a hundred, @@rqv5ln@@ of @@rqv5lN@@, in the other years; " + W4b + "). " + W5 + " "
       "And by the same rule: Mercury's evenly filled three-day rows are cut at an end in both groups of years, that is, cut off or rounded up (@@rqm3e@@ and @@rqm3l@@ in a hundred are rounded to the nearest), so that by this measure its change of 1485 does not show, and it is of the middle step only. "
       "With three days to a row the rule and the sorted way are one, and Mercury's rows, looked at afterwards, lie with the pace in both groups of years (@@rqmwe@@ rows against @@rqmae@@, and @@rqmwl@@ against @@rqmal@@), " + W8 + ".</p>\n"
       "<p>" + W6m + "</p>\n"
       "<p>" + W1 + " " + W6b + " 1485 is also the year of Mercury's change of the middle step (the point above). Of the four planets' stretches about half come out whole by their year's way; the others I have not sorted. Why 1476 goes neither way, I do not know. "
       "(<code>planets-fill/rounding-look.out</code>, <code>rounding-fives.out</code>, <code>score-rounding.out</code>, <code>rounding-look-3.out</code>, <code>rounding-models-look.out</code>, <code>rounding-rule-look.out</code>, <code>rounding-rule-look-2.out</code>, <code>rounding-rule-look-sun.out</code>, <code>rounding-rest-look.out</code>, "
       "<code>sorted-shift.out</code>, <code>score-sorted-shift.out</code>; the referee's counts made again: <code>after-44-counts.out</code>, <code>after-44-counts-b.out</code>, <code>after-44-counts-c.out</code>; what I searched: <code>search-rounding.md</code>.)</p>\n</details></li>")
i = t.index('<li>Three ways of dealing out the odd minutes, and the same years in every column.'); j = t.index('</li>', i) + len('</li>'); assert t[j:j + 6] == '\n</ul>', repr(t[j:j + 12]); assert t.count('<li>Three ways of dealing out') == 1 and '<details' not in t[i:j]
t = t[:i] + NEW + t[j:]
t = swap(t, 'spread among the days where the pace is even, the slower steps first where it quickens.', 'spread among the days where the pace is even, the slower steps first where it quickens. ' + W9a)
t = swap(t, 'And it does not go by the pace:', 'And it does not go by the pace ' + W9b + ':')
t = swap(t, 'a measure tried on a sealed sheet does not tell which days were reckoned there.', 'a measure tried on a sealed sheet does not tell which days were reckoned there. ' + W9c)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
k = m2.index("'planets-fill/score-mercury-twos.out', '0 of 5',"); j2 = m2.index('\n', k) + 1; assert m2.count("'planets-fill/score-mercury-twos.out', '0 of 5',") == 1
m2 = m2[:j2] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-fourth look)\n" % (ROWS[0][0], 'planets-fill/score-rounding.out', ROWS[0][1], ROWS[0][2]) + "          (%r, %r, %r, %r),          # in the referee's words (its forty-fourth look)\n" % (ROWS[1][0], 'planets-fill/score-sorted-shift.out', ROWS[1][1], ROWS[1][2]) + m2[j2:]
m2 = swap(m2, "+ _REF42 + _REF43: assert", "+ _REF42 + _REF43 + _REF44: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 117 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_117.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_117.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF44: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_117.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_117.draft-make_page.py', D + 'mend-117-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
