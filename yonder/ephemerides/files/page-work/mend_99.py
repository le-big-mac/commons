"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-sixth look (reader-32/report-reader-36.md: three
required, three suggested; a new paragraph for the head; a new sentence for the card).  Its words go into the page
by program from the saved report: finding 1 (four sentences on the noon before and the closing sentence), finding 2
(ten older places that the new text had made stale, the heading among them), finding 3 (six rows for the table of
sheets, in the page's program), finding 4 (where two rounds change at a new year: its days, which count stretches
within one year, with a sentence of mine on what my own count adds), findings 5 and 6 in my words with its figures
recounted (planets-fill/after_36_counts.py, after_36_counts_b.py), the head's paragraph, the line under the heading.
The page's program holds the built page against these sentences and each figure in them against my files
(keys-tables-11.txt).  Kept on `write`: page-template.before-thirty-sixth.html, make_page.before-thirty-sixth.py.
Without `write`: drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an
earlier look that no longer stands in the page, in place of stopping at the first.     usage: mend_99.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-sixth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-sixth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-11.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-36.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


R1a = q('- **Put, for the closing sentence:** '); R1b = q('- **Put, for "So a round that began'); R1c = q('- **Put, for "but a year begun afresh, and by a looser hand."'); R1d = q('- **Put, for the sentence on 1476:** ')
R2a = q('- **The heading.** '); R2b = q('- **First paragraph, "For Venus, and for Saturn and Jupiter in the six years read of them"'); R2c = q('- **First paragraph, the bracket on Mars.** '); R2d = q('- **The Mars paragraph, "and I do not know why'); R2e = q('- **The Mars paragraph, "there is the one, and its change comes after the loop')
R2f = q('- **Numbers paragraph, "set right, the fit stays at 5 50'); R2g = q('- **"The lengths of the rounds", from "And for Mars\'s last year"'); R2h = q('- **Closing of "The book\'s own word"'); R2i = q('- **"What I have not done", "ten pages were copied out"'); R2j = q('- **"The planets in 1498", "and Saturn and Jupiter of six"')
R4 = q('- **Put, after "a year reckoned afresh from its first of January can.":** ')
ROWS = [l.strip()[3:-1].split(' | ') for l in rep if l.startswith('  - "') and l.count(' | ') == 2]; assert len(ROWS) == 6
HEAD = [l for l in rep if l.startswith('HEAD: ')]; assert len(HEAD) == 1; HEAD = HEAD[0][len('HEAD: '):].strip(); assert HEAD.startswith('A fourth thing, found on 7 December: whose tables.') and R2d.startswith('(') and R2d.endswith(')') and R2j.startswith('(')
# finding 1: the noon before, and the closing sentence
t = swap(t, "Held against the tables' own radices, the almanac's days are the tables' days, or the day before by a habit that can be seen, in @@xrboth@@ of the @@xrshow@@ pieces that show a place, for Venus, Saturn, Jupiter and Mars.", R1a)
t = swap(t, "So a round that began up to about half an hour after a noon was entered at that noon, as a reckoner would sooner do than add twenty-three and a half hours of motion.", R1b)
t = swap(t, "but a year begun afresh, and by a looser hand.", R1c)
i = t.index("And 1476, the year in which Mars is sorted and Venus's round shows nothing, is off for Saturn and Jupiter too:"); j = t.index("and both stand at the tables' day in 1477.", i) + len("and both stand at the tables' day in 1477."); t = t[:i] + R1d + t[j:]
# finding 4 (suggested), with what my own count adds; findings 5 and 6 in my words
t = swap(t, "A round does not change its days inside itself; a year reckoned afresh from its first of January can.", "A round does not change its days inside itself; a year reckoned afresh from its first of January can. " + R4 + " (Those days count the stretches that lie within one year. A stretch that runs across the new year is evenly filled from 31 December at the new place in both rounds; and for Saturn, whose steps are all but equal there, stretches at either place are evenly filled through December 1505, so that its change is told by the two years' counts more than by a day: <code>planets-fill/after-36-counts-b.out</code>.)")
t = swap(t, "Add chapter 14's length of the round again and again, and so is every later round.", "Add chapter 14's length of the round again and again, and so is every later round, to within half a minute for each round gone by.")
t = swap(t, "Nothing in this is fitted to the almanac (<code>planets-fill/example_radices.py</code>).</p>", "Nothing in this is fitted to the almanac (<code>planets-fill/example_radices.py</code>). Two figures come from outside the examples: Venus's round is taken as 583 days 22 hours 14 minutes, as its table of radices has it, where chapter 14 prints 582; and the mix of Venus's sub-tables, below, takes the yearly motion of the far point from the almanac's own Sun, which moves that mix by 0.04 of the way.</p>")
t = swap(t, "@@xrfixed@@ rows of the single years stand off against the row before and are set by it.", "@@xrfixed@@ rows of the single years stand off against the row before and are set by it (in the rows that the reckoning uses this changes whole days only, never minutes).")
t = swap(t, "This count was not sealed beforehand: I had the rounds' count before me when I made it.</li>", "This count was not sealed beforehand: I had the rounds' count before me when I made it. And some pieces show their place thinly: @@xthin@@ of the @@xthinof@@ pieces of Saturn, Jupiter and Mars by two stretches or fewer, among them three that are named in the next point (Saturn in 1482 and in 1495, Mars in 1477), whose rounds are plain in their other year.</li>")
t = swap(t, "(@@xo4came@@ of @@xo4of@@ lines came: Saturn's round of February 1494 stayed where it was).", "(@@xo4came@@ of @@xo4of@@ lines came: Saturn's round of February 1494 stayed where it was; and the line on the round of July 1505 came by two stretches, 27 to 25, and only through that round's part in 1506).")
# finding 2: older places
t = swap(t, "Whose tables: Venus, Saturn and Jupiter were reckoned for the days of Bianchini's tables</h2>", R2a + "</h2>")
t = swap(t, "For Venus, and for Saturn and Jupiter in the six years read of them, they are counted from the day", R2b + ", they are counted from the day")
t = swap(t, "(Mars's tenth days are the tables' to within a day, but its round is so near a whole number of tens that a count begun afresh cannot be told from one that runs on.)", R2c)
t = swap(t, "(@@tbm06new@@ at that place, @@tbm06old@@ at the old one), and I do not know why (a reading of the referee's, from the tables' own rules, is told below under the book's own word).", "(@@tbm06new@@ at that place, @@tbm06old@@ at the old one; " + R2d[1:-1] + ").")
t = swap(t, "there is the one, and its change comes after the loop, in the middle of a round.", R2e)
t = swap(t, "set right, the fit stays at 5 50, which is where my reckoning puts that round's centre to within a degree. So the mix shows in the one round where it could.", R2f)
i = t.index("And for Mars's last year the page's referee offers what it calls a reading, not a count."); j = t.index("and the days neither bear the reading out nor speak against it.", i) + len("and the days neither bear the reading out nor speak against it."); assert t[i:j].count('</li>') == 0; t = t[:i] + R2g + t[j:]
t = swap(t, "that rests on its days, for Venus, Saturn and Jupiter, and on numbers", "that rests on its days, " + R2h + ", and on numbers")
t = swap(t, "ten pages were copied out by two readers each", R2i + " by two readers each")
t = swap(t, "(Mars, Venus and Mercury have since been read on every day of all thirty-two years, and Saturn and Jupiter of six, to see how", R2j + ", to see how")
# the head's paragraph
i = t.index("<p>A fourth thing, found on 7 December: whose tables."); j = t.index("</p>", i); assert 'It is told under <a href="#tables">Whose tables</a>.' in t[i:j]; t = t[:i] + "<p>" + HEAD + ' It is told under <a href="#tables">Whose tables</a>.' + t[j:]
# the page's program: the block of keys, six rows for the table of sheets, the word-for-word check
FILES = ['planets-fill/score-numbers.out', 'planets-fill/score-numbers-2.out', 'planets-fill/score-places.out', 'planets-fill/score-outer-3.out', 'planets-fill/score-outer-4.out', 'planets-fill/score-numbers-3.out']
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
old = "          ('The same on the three years not yet looked at, the program mended', 'planets-fill/score-outer-2.out', '6 of 6', 'None; but its lines rested on what the first three years had shown.'),\n"
m2 = swap(m2, old, old + ''.join("          (%r, %r, %r, %r),          # in the referee's words (its thirty-sixth look)\n" % (r[0], f, r[1], r[2]) for r, f in zip(ROWS, FILES)))
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 99 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_99.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_99.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36: assert"); j = md.index('\n', i)
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_99.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_99.draft-make_page.py', D + 'mend-99-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-6000:]); print(r.stderr[-1800:])
