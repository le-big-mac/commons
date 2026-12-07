"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-second look (reader-32/report-reader-32.md: four
required, five suggested, the sentence for the line under the heading).  Its words go in by program from the saved
report: the dated note before the long paragraph on the planets (1); its own reading of the neighbouring lists (2);
four rows in the table of sheets (3); the five-day sentence (4); and of the suggested: 5, 6, 7 (the third paragraph
at the page's head), 8, and the two sentences of 9 (Kremer's chapter of 2023; Copernicus).  The line under the
part's heading becomes its sentence, with one of mine after it.  The page's program holds the built page against
these sentences too (keys-tables-3.txt).  Kept on `write`: page-template.before-thirty-second.html,
make_page.before-thirty-second.py.  Without `write`: drafts and a build from them.     usage: mend_91.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-second.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-second.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-3.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-32.md', encoding='utf-8').read().split('\n')


def line(start, lead='- **Put:** '):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0][len(lead):].strip(); assert l.startswith('"') and l.endswith('"'), l[:40]; return l[1:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


G1 = line('- **Put:** "Added on 7 December 2026. What follows on the planets'); G2 = line('- **Put:** "The page\'s referee read parts of the two neighbouring lists'); G4 = line('- **Put:** "A count made after, on no sheet and on all thirty-two years')
G5 = line('- **Put:** "(More nearly it is 779.936 days'); G6 = line('- **Put:** "and so Jupiter in 1484, the one year in which'); G7 = line('- **Put:** "Mars and Venus are filled in likewise: Mars between'); G8 = line('- **Put:** "the first chapter of the volume in which Kremer')
i = rep.index('- **Put, as four rows (sheet; came; what failed):**'); ROWS = [l.strip()[2:].strip() for l in rep[i + 1:i + 5]]; assert all(r.startswith('"') and r.endswith('"') and r.count(' | ') == 2 for r in ROWS); ROWS = [tuple(x.strip() for x in r[1:-1].split(' | ')) for r in ROWS]
assert [r[1] for r in ROWS] == ['6 of 9', '2 of 6', '5 of 7', '6 of 6']
# (1) the dated note: its text, with the figures put in by the page's program where they were
for a, b in (('(so in 6 of the 12 approaches', '(so in @@tbbreaksin@@ of the @@tbbreaks@@ approaches'), ('in the others 20 to 82 days before)', 'in the others @@tbbreaklo@@ to @@tbbreakhi@@ days before)'), ('tried on 10 more rounds, of which 9 came)', 'tried on @@tbnewof@@ more rounds, of which @@tbnewcome@@ came)')):
    assert G1.count(a) == 1, a; G1 = G1.replace(a, b)
assert G1.count('The part Whose tables has the whole book.') == 1; G1 = G1.replace('The part Whose tables has the whole book.', 'The part <a href="#tables">Whose tables</a> has the whole book.')
i = t.index('<p class="secondary">Added on 7 December 2026. What follows on the planets'); j = t.index('</p>', i); t = t[:i] + '<p class="secondary">' + G1 + t[j:]
# (2)
t = swap(t, "The page's referee read the neighbouring lists of Venus on three more pictures (349, 353 and 354) and found the same border in them.", G2)
# (4)
i = t.index('A count made after, on no sheet and on all thirty-two years:'); j = t.index('</li>', i); t = t[:i] + G4 + t[j:]
# (5), (6)
t = swap(t, "(More nearly it is 779.94 days: a count begun afresh would fall back one day once in some @@tbmarsyears@@ years.)", swap(G5, 'once in some thirty-three years.)', 'once in some @@tbmarsyears@@ years.)'))
t = swap(t, "and so Jupiter in 1484, the one year of the two that I looked at step by step; Saturn in that year only in part.", G6)
# (7) the third paragraph at the head
t = swap(t, "Mars and Venus are filled in likewise in the twelve years I had read for them: Mars between every tenth day of a count of its own, one day before the Sun's and already there in 1483, though round some of its loops the rows show no count; Venus between tenth days whose count looks begun afresh with each of its rounds of 584 days, a reading that was tried on four unread years and came each time, once narrowly.", G7)
# (8)
assert G8.count('“Peurbach’s planetary tables”') == 1
t = swap(t, "a volume in my folder speaks of “@@qpeur@@”, and what days those go by I do not know.", G8.replace('“Peurbach’s planetary tables”', '“@@qpeur@@”'))
# (9)
t = swap(t, "is where the page's referee would look first, from its memory and unchecked.", "is where the page's referee would look first, from its memory and unchecked. Kremer's chapter of 2023 on this printing, named above as unread, may bear on it too; its abstract says nothing of the reckoning.")
t = swap(t, "closer than half a degree this cannot be pressed, since it holds a place at even pace against a true one.", "closer than half a degree this cannot be pressed, since it holds a place at even pace against a true one. (Copernicus's note, told under What was known, has the same sense for Saturn and nearly the size; it stands here on a search's reading of a garbled extract.)")
# (3) four rows in the table of sheets, and the keys
FILES = ['planets-fill/score-whole.out', 'planets-fill/score-bianchini.out', 'planets-fill/score-outer.out', 'planets-fill/score-outer-2.out']
A3 = "          ('The search for what is in print', 'search/score-search.out', '1 of 5',"
NEWROWS = ''.join("          (%r, %r, %r, %r),\n" % (r[0], f, r[1], r[2]) for r, f in zip(ROWS, FILES))
m2 = swap(m, A3, NEWROWS + A3)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m2, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "V['tbmark'] = _mark31 + ' Its nine required mends and most of what it suggested are in the text as it stands, which it has not yet read again.'\n", "")
m2 = swap(m2, "for _s in _REF31: assert", "for _s in _REF31 + _REF32: assert")
m2 = swap(m2, "assert '%.2f' % _per == '779.94' and 33 <= _yrs < 34", "assert '%.3f' % _per == '779.936' and 33 <= _yrs < 34")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 91 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_91.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()", "t = open(H + 'mend_91.draft-page-template.html', encoding='utf-8').read()")
    io.open(D + 'mend_91.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_91.draft-make_page.py', D + 'mend-91-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-400:]); print(r.stderr[-1800:])
