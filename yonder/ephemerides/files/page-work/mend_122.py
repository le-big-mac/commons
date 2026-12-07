"""agent3, 7 Dec 2026.  RUN ONCE.  A paragraph more at the end of the fold "The first ten years" of the Sun's part:
what 1476 and 1485 are in the Sun (on its rows the second half of 1476 is 1480 less two minutes; in both years the
days between the rows follow the Sun's curve: looks, a sheet that came 6 of 6, and looks after it at a rival
making), with three pointers to it: a bracket after "differs from round to round" in the paragraph before (to van
der Werf's half-years, which the page has in the fold on the Sun's circle), a sentence in brackets at the end of the point on three ways's paragraph on the Sun
(after "1476 and 1485 show neither"), and a bracket after the fold's older sentence that 1480 is no copy of 1476.  In my
own words, for the referee to read (a forty-seventh look).  keys-tables-32.txt goes into the page's program.
Kept on `write` (in my home only): page-template.before-sun-bow.html, make_page.before-sun-bow.py.  Without
`write`: drafts and a build; with `diag`: a draft build that lists every referee's sentence that no longer stands.
usage: mend_122.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-sun-bow.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-sun-bow.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-32.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<p>What 1476 and 1485 are in the Sun (7 December; looks, and a sheet that came). The year 1476 has the rows too: from June to December its Sun on the tenth days of that count is the Sun of the same dates of 1480 less two minutes on @@sbwr2@@ rows of @@sbwrN@@, where over all the days of those months the difference changes @@sbwch@@ times. What differs is how the days between were filled. "
       "Between two rows ten days apart the Sun's true path bows away from the straight line, by up to half a minute; a column filled by straight lines does not follow the bow, and one reckoned for every day does. The measure is the slope of the almanac's departure from the straight line against the bow's own, the bow reckoned from Bianchini's table made even: near 0 for straight lines, near 1 for a column that follows the curve (made-up columns of the two kinds, on the same rows, read @@sbwmllo@@ to @@sbwmlhi@@ and @@sbwmdlo@@ to @@sbwmdhi@@). "
       "Looks first, on four half-years: June to December 1476 reads @@sbw76b@@ (standard error @@sbw76bse@@), the same months of 1475, 1477 and 1480 read @@sbw75b@@, @@sbw77b@@ and @@sbw80b@@. Then a sheet, sealed before the other half-years were counted, which came @@sbwcame@@ of @@sbwof@@: January to June 1476 reads @@sbw76a@@ (@@sbw76ase@@), with @@sbwup@@ days on the bow's side of the line and @@sbwdn@@ on the other, where a column whose fractions had been cut off would lie below the line in both halves of a year; January to June 1485 reads @@sbw85a@@ and June to December 1485 @@sbw85b@@; the control, January to June of 1477 and of 1480, @@sbw77a@@ and @@sbw80a@@. "
       "So in 1476 the days between the Sun's rows follow the Sun's own curve between them, in both halves of the year, where the neighbouring years lie on straight lines; this count does not tell whether those days were each reckoned for themselves or filled along a curve. 1485 reads as 1476 does by this measure, which rows on other days would give as well. "
       "Looked at afterwards, on no sheet. Straight lines between rows five days apart would read the same by that measure (a made-up column of the kind reads @@sbwf10lo@@ to @@sbwf10hi@@); but in the four half-years of 1476 and 1485 the five-day stretches are whole no oftener at the count's fifth days than at the four other places (@@sbwf5n@@ of @@sbwf5N@@ against @@sbwf5on@@ of @@sbwf5oN@@; in June to December 1477, a half-year of straight lines, @@sbwf577n@@ of @@sbwf577N@@), and inside them the days still follow the curve (slope @@sbwf5@@, standard error @@sbwf5se@@, over the four half-years together, where five half-years of straight lines read @@sbwf5c@@, standard error @@sbwf5cse@@). "
       "No straight line and no parabola or cubic through the neighbouring rows gives the days of June to December 1476 (@@sbwcv@@ of @@sbwcvN@@ stretches at most), and Bianchini's table taken day by day with one constant for the half-year fits the days of these two years no better than it fits the years of straight lines (@@sbwdwn@@ of @@sbwdwN@@ days against @@sbwdwcn@@ of @@sbwdwcN@@). How the days of these two years were made I have not found. "
       "(<code>planets-fill/sun-1476-rows-look.out</code>, <code>sun-bow-look-2-even.out</code>, <code>expectations-sun-bow.md</code>, <code>test-sun-bow/made-up.out</code>, <code>sun-bow.out</code>, <code>score-sun-bow.out</code>, <code>sun-bow-fives-look.out</code>, <code>sun-bow-page-counts.out</code>, <code>sun-daily-window-look.out</code>.)</p>\n")
ANCH_T = "what I searched: <code>search-sun-bianchini.md</code>.)</p>\n"; t = swap(t, ANCH_T, ANCH_T + NEW)
t = swap(t, " by an amount that differs from round to round. The second asked whether", " by an amount that differs from round to round (its like is in print for some of the book's years, in van der Werf's fits of 2019, as a best meridian that differs between a year's two halves: the fold on the Sun's circle). The second asked whether")
t = swap(t, "1476 and 1485 show neither, and 1495 leans back to the nearest minute (8 of 30, the rule 3).</p>", "1476 and 1485 show neither, and 1495 leans back to the nearest minute (8 of 30, the rule 3). (What the Sun's 1476 and 1485 are is told at the end of the fold on its first ten years.)</p>")          # after the referee's sentence, which stays whole
t = swap(t, "nor 1480 of 1476 (@@fd80ch@@). The first two years of the book stand apart from every other.", "nor 1480 of 1476 (@@fd80ch@@). The first two years of the book stand apart from every other. (That count took every day. On the rows alone the second half of 1476 goes with that of 1480: the last paragraph of this fold.)")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 122 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_122.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_122.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF46: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_122.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_122.draft-make_page.py', D + 'mend-122-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
