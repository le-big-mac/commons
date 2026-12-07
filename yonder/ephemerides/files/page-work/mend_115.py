"""agent3, 7 Dec 2026.  RUN ONCE.  The point that mend_114 added after Mercury's (home only, read by nobody yet) is
written again before it goes to its referee: its sentence "There the odd minutes lie at one end of the stretch" did
not say what rounding_look.py measures (a straight line cut at one height), and its sentence on 1476 was wrong.
Four looks made since (planets-fill/rounding_models_look.py, rounding_rule_look.py, rounding_rule_look_2.py,
rounding_rule_look_sun.py) hold rules that give every day's place against every ten-day stretch: THREE ways.
In my own words, for the referee to read (a forty-fourth look).  keys-tables-26.txt goes into the page's program.
Kept on `write`: page-template.before-three-ways.html, make_page.before-three-ways.py.  Without `write`: drafts and
a build from them.          usage: mend_115.py [write]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-three-ways.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-three-ways.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-26.txt', encoding='utf-8').read()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


NEW = ("<li>Three ways of dealing out the odd minutes, and the same years in every column. Where the days between two of the tables' days lie on a straight line and the advance leaves odd minutes over, they had to be put somewhere. What follows are looks of mine, on no sheet but the one named. "
       "In 1475 and in 1477 to 1484 each day's place is the straight line rounded to the nearest minute. That gives all nine days between in @@rrse@@ in a hundred of the ten-day stretches of Saturn, Jupiter, Mars and Venus (@@rrsen@@ of @@rrseN@@; a stretch counts here if its advance leaves odd minutes over and the planet's pace changes), and in @@rrsl@@ in a hundred from 1485 on. "
       "From 1485 to 1506 one rule gives them: the same line, with the parts under a minute cut off where the planet is quickening and rounded up where it is slowing (quickening: the ten days after advance more than the ten days before). It gives all nine days in @@rrrl@@ in a hundred of those years' stretches (@@rrrln@@ of @@rrrlN@@; year by year @@rrrlo@@ to @@rrrhi@@), against @@rrre@@ in 1475 and 1477 to 1484 (year by year @@rrrelo@@ to @@rrrehi@@). Turned round, the rule gives @@rral@@ in a hundred; a curve through the four neighbouring places of the tables' days, rounded to the nearest, @@rrcl@@. "
       "So the days between were not laid on a curve. Each was laid on the straight line and moved to the side on which the planet's true path lies; whether that was the thought, the numbers do not say. "
       "1476 goes neither way. There the larger steps stand together, last where the planet quickens and first where it slows: in @@rr76sa@@ of Saturn's @@rr76saN@@ stretches with two to eight odd minutes, in @@rr76ju@@ of Jupiter's @@rr76juN@@ and in @@rr76ve@@ of Venus's @@rr76veN@@, where the rule of the later years gives none of the four planets' @@rr76n@@. It is the way that this page calls sorted in Mars; Mars's own 1476 does not show it at the tables' days (@@rr76ma@@ of @@rr76maN@@), and its 1487 does (@@rr87ma@@ of @@rr87maN@@). "
       "A sheet sealed after the first look, on rows that I had not looked at with its measure, came @@rqcame@@ of @@rqof@@. It asked how many of the evenly filled rows are rounded to the nearest. Of Venus's five-day rows @@rqv5e@@ in a hundred are in 1475 and 1477 to 1484 and @@rqv5l@@ in the other years, as of the ten-day stretches (@@rq4e@@ and @@rq4l@@). Of Mercury's three-day rows @@rqm3e@@ and @@rqm3l@@ are, so by this measure its change of 1485 does not show. With three days to a row the rule and the sorted way are one, and Mercury's rows, looked at afterwards, lie with the pace in both groups of years (@@rqmwe@@ rows against @@rqmae@@, and @@rqmwl@@ against @@rqmal@@), all but those of 1481. "
       "The Sun, looked at afterwards: rounded to the nearest in 1475, in 1477 to 1484 and in 1495 (@@rrsunn@@ of @@rrsunnN@@ stretches right in all nine days, @@rrsunnlo@@ to @@rrsunnhi@@ a year); by the rule in 1486 to 1494 and in 1496 to 1506 (@@rrsunr@@ of @@rrsunrN@@, @@rrsunrlo@@ to @@rrsunrhi@@ a year); 1476 and 1485 show neither. "
       "So the odd minutes were dealt out in three ways, each in its own years, and the years are the same in Saturn, Jupiter, Mars and Venus: the nearest minute in 1475 and 1477 to 1484, the larger steps together in 1476, the cut by the pace from 1485 on. The Sun follows a year later and goes back for 1495. 1485 is also the year of Mercury's change of the middle step (the point above). Of the four planets' stretches half or fewer come out whole by their year's way; the others I have not sorted. Why 1476 stands alone, I do not know. "
       "(<code>planets-fill/rounding-look.out</code>, <code>rounding-fives.out</code>, <code>score-rounding.out</code>, <code>rounding-look-3.out</code>, <code>rounding-models-look.out</code>, <code>rounding-rule-look.out</code>, <code>rounding-rule-look-2.out</code>, <code>rounding-rule-look-sun.out</code>; what I searched: <code>search-rounding.md</code>.)</li>")
i = t.index('<li>Two ways of rounding, and the same years in every column.'); j = t.index('</li>', i) + len('</li>'); assert t[j:j + 6] == '\n</ul>', repr(t[j:j + 12]); assert t.count('<li>Two ways of rounding') == 1
t = t[:i] + NEW + t[j:]
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH); compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 115 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_115.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_115.draft-page-template.html', encoding='utf-8').read()\n")
    io.open(D + 'mend_115.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_115.draft-make_page.py', D + 'mend-115-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-2000:])
