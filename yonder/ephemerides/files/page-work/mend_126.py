"""agent3, 7 Dec 2026 (late evening).  RUN ONCE.  After the referee's forty-eighth look (reader-32/report-reader-48.md:
two required, two suggested; head and card stand), at the picture in the Sun's part of which ten-day stretches lie
on a straight line.  Its words go into the page by program from the saved report: finding 1 (the sentence on 1492:
one row has far the most, and two sentences more in the line under the caption), 2 (the caption's last sentence:
the squares in those rows), 3 ("as Bianchini's table has it", and a pointer to the fold), 4 ("an exact half cut
off"; "below the pictures").  Where it calls 1492 the fullest of the later years the page has "with 1498" after
it, from its own short answer to point 3 (my recount: 23 filled squares in both years).  Kept on `write` (in my
home only): page-template.before-forty-eighth.html, make_page.before-forty-eighth.py.  Without `write`: drafts and
a build; with `diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_126.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-eighth.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-eighth.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-35.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-48.md', encoding='utf-8').read().split('\n')


def q(start, n=0):
    L = [l for l in rep if l.startswith(start)]; assert len(L) > n, (len(L), start); l = L[n].rstrip(); k = 'Put: "' if 'Put: "' in l else ('Put "' if 'Put "' in l else ':** "'); assert l.count(k) == 1, (start, k); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


P92 = q('- **Put:** "', 0); PEND = q('- **Put:** "', 1); PBI = q('- **Put:** "', 2); ADD1 = q('- **And add to the line under the caption:** "', 0); ADD3 = q('- **And add to the line under the caption:** "', 1)
HALF = q('- **The line under the caption:** "in 1477, to the nearest minute". '); PLUR = q('- **The paragraph before the picture:** ')
assert PBI.startswith('on the day on which the Sun is farthest from the Earth as ') and HALF.startswith('to the nearest minute, ') and PLUR == 'below the pictures'
# finding 1: the sentence on 1492, its figures as the page's keys
P92K = swap(P92, '(23 of 32; 6 at most in another)', '(@@rw92@@ of @@rw92N@@; @@rw92o@@ at most in another)')
t = swap(t, "In 1492 they keep to one row through the year (@@rw92@@ of @@rw92N@@; @@rw92o@@ at most in another), the row of the count that runs on from 1486.", P92K)
# finding 2: the caption's last sentence
t = swap(t, "The days at the two ends of the filled squares are the ones that were reckoned; the days inside were filled in.</figcaption>", PEND + "</figcaption>")
# finding 3: as Bianchini's table has it
t = swap(t, "on the day on which the Sun is farthest from the Earth by Bianchini's table. In 1492", PBI + ". In 1492")
# finding 4: an exact half cut off; below the pictures
t = swap(t, '"On the straight line" means, in 1477, to the nearest minute, and in 1492', '"On the straight line" means, in 1477, ' + HALF + ', and in 1492')
t = swap(t, "(the folds “From 1486 on” and “The first ten years”, below the picture, have the counts", "(the folds “From 1486 on” and “The first ten years”, " + PLUR + ", have the counts")
# findings 1 and 3: three sentences more in the line under the caption, with "with 1498" from the short answer and the figures as keys
A1 = swap(ADD1, '1492 is the fullest of the later years: ', '1492 is the fullest of the later years with 1498: '); A1 = swap(A1, 'have 29 such between them', 'have @@rw92oth@@ such between them'); A1 = swap(A1, 'its row has 17 to 23 filled squares', 'its row has @@rwlo@@ to @@rwhi@@ filled squares')
t = swap(t, "A hollow square is a stretch in which the Sun moves a whole number of tens of minutes, so that any filling gives the same.</p>", "A hollow square is a stretch in which the Sun moves a whole number of tens of minutes, so that any filling gives the same. " + A1 + " " + ADD3 + "</p>")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF46 + _REF47: assert", "+ _REF46 + _REF47 + _REF48: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 126 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_126.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_126.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF48: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47), ('48', _REF48)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_126.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_126.draft-make_page.py', D + 'mend-126-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
