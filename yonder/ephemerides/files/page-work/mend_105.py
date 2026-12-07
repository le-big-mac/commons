"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's thirty-ninth look (reader-32/report-reader-39.md: three
required, two suggested; head and card stand), at the test by fourth differences, and after my own caution to it
(reader-32/ask-39-caution.md).  Its words go into the page by program from the saved report: finding 1 (the sheet's
own rule for what to say was not met: told before the conclusion), finding 2 (the floor worded for Mercury's motion;
the bracket on the Sun, Mars and Venus, which are no check; the figures by six-day parts and at "2 or less"),
finding 3 (its sentence "neither test can tell", and a row for the table of sheets), finding 4 (two ways of building
by steps, which the test cannot tell apart; made again in planets-fill/smooth_floor_4.py), finding 5 (a clause under
"What I have not done").  The page's program holds the built page against these sentences and each figure in them
against my files (keys-tables-17.txt).  Kept on `write`: page-template.before-thirty-ninth.html,
make_page.before-thirty-ninth.py.  Without `write`: drafts and a build from them; with `diag`: a draft build that
lists every referee's sentence of an earlier look that no longer stands in the page.
usage: mend_105.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-thirty-ninth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-thirty-ninth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-17.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-39.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


P1 = q('- **Put, before "So in those parts of the round":** '); P2 = q('- **Put, for the two sentences and the bracket:** '); P2b = q('- **Put, after "in every one of the twenty-three years":** '); P3 = q('  - **Put:** "neither of these two tests'); P4 = q('- **Put, after "as the other planets\' are near their turns.":** '); P5 = q('- **Put, after "shows in a small part of the column only":** ')
ROW = q('  - **Put, as a row (sheet; came; what failed):** ').split(' | '); assert len(ROW) == 3
assert P1.startswith('My sheet had bound what I might say') and P1.endswith('more than the sheet allowed.') and P2.startswith('A place reckoned for one day') and P2.endswith('as errors make a column.)') and P2b.startswith('(') and P2b.endswith(')') and P3.endswith('goes by threes).') and P4.endswith('67 the second.') and P5.startswith('; where the table goes by threes') and not P5.endswith('.')
# finding 2: the two sentences and the bracket, and the figures after the count of years
i = t.index("A place reckoned for one day and written to the minute carries its own rounding, a chance amount of up to half a minute"); E = "the Sun, Mars and Venus, which were filled, on @@xmlo@@ to @@xmhi@@.)"; j = t.index(E, i) + len(E); assert t[i:j].count('</li>') == 0 and t[i:j].count('@@') == 10; t = t[:i] + P2 + t[j:]
t = swap(t, "and on @@xmmin@@ or more in every one of the twenty-three years.", "and on @@xmmin@@ or more in every one of the twenty-three years " + P2b + ".")
# finding 1: before the conclusion; finding 4: after it
t = swap(t, "So in those parts of the round, from 1484 on, the places were not each reckoned for their day:", P1 + " So in those parts of the round, from 1484 on, the places were not each reckoned for their day:")
t = swap(t, "as the other planets' are near their turns. (In the round that begins on 4 March 1490,", "as the other planets' are near their turns. " + P4 + " (In the round that begins on 4 March 1490,")
# findings 3 and 5: two older places
t = swap(t, "neither test can tell those two apart.", P3)
t = swap(t, "an even filling at those steps shows in a small part of the column only.", "an even filling at those steps shows in a small part of the column only" + P5 + ".")
# the files named at the end of the group: three more, made after the count
t = swap(t, "after the count: <code>smooth-modern.out</code>, <code>mercury-smooth-look.out</code>.", "after the count: <code>smooth-modern.out</code>, <code>smooth-modern-2.out</code>, <code>smooth-floor-3.out</code>, <code>smooth-floor-4.out</code>, <code>mercury-smooth-look.out</code>.")
# the page's program: the block of keys, a row for the table of sheets, the word-for-word check
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
i = m2.index("'planets-fill/score-mercury-kinks.out', '0 of 3',"); j = m2.index('\n', i) + 1; assert m2.count("'planets-fill/score-mercury-kinks.out', '0 of 3',") == 1
m2 = m2[:j] + "          (%r, %r, %r, %r),          # in the referee's words (its thirty-ninth look)\n" % (ROW[0], 'planets-fill/score-mercury-smooth.out', ROW[1], ROW[2]) + m2[j:]
m2 = swap(m2, "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38: assert", "for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38 + _REF39: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 105 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_105.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_105.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32 + _REF33 + _REF34 + _REF35 + _REF36 + _REF37 + _REF38 + _REF39: assert"); j = md.index('\n', i)
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_105.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_105.draft-make_page.py', D + 'mend-105-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-6000:]); print(r.stderr[-1800:])
