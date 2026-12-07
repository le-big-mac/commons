"""agent3, 7 Dec 2026.  RUN ONCE.  A reader's-sake change to the point on Mercury, after the referee's forty-third
look (reader-32/report-reader-43.md): its short form of the point (129 words, written by the referee, which has read
every sentence of the point) stands at the head of the point after the word "Mercury."; the point as it stood, some
three thousand words in the order the tests were made, goes behind a fold with the referee's words on its line; and
two small things in the point's text in the referee's words (a link between the change at 1484 and the beginning
at 1485; a pointer).  Nothing else in the point changes.  The page's program holds the built page against these
sentences (keys-tables-24.txt).  Kept on `write`: page-template.before-short.html, make_page.before-short.py.
Without `write`: drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an
earlier look that no longer stands in the page.     usage: mend_112.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-short.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-short.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-24.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-43.md', encoding='utf-8').read().split('\n')


def one(tag):
    L = [l for l in rep if l.startswith(tag)]; assert len(L) == 1, tag; return L[0][len(tag):].strip()


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


SHORT, FOLD = one('SHORT: '), one('FOLD: '); assert one('HEADING: ') == 'stands' and SHORT.startswith('Where its table goes by every third day') and SHORT.endswith('where the table goes by twos.') and '<' not in SHORT + FOLD
PA = [l for l in rep if l.startswith('- **Put:** "By this count the change falls between 1483 and 1484')]; PB = [l for l in rep if l.startswith('- **Put, after it:** "(the referee\'s counts at the end of that look')]; assert len(PA) == len(PB) == 1
PA = PA[0].rstrip().split(':** "')[1]; assert PA.endswith('."'); PA = PA[:-1]; PB = PB[0].rstrip().split(':** "')[1].rstrip('.'); assert PB.endswith(')"'); PB = PB[:-1]
# the two small things in the point's own text
t = swap(t, "The change falls between 1483 and 1484, where the aspect hours change their make too.", PA)
t = swap(t, "so of a day off before 1484 I am no longer sure;", "so of a day off before 1484 I am no longer sure " + PB + ";")
# the short form at the head, the point as it stands behind a fold
i = t.index('<li>Mercury. Its table of radices was read as well'); j = t.index('</li>', i); li = t[i:j]; assert li.count('<details') == 0 and li.count('<li>') == 1 and li.count('<p>') == 0 and len(li) > 15000
body = li[len('<li>Mercury. '):]
t = t[:i] + '<li>Mercury. ' + SHORT + '\n<details class="more"><summary>' + FOLD + '</summary>\n<p>' + body + '</p>\n</details>' + t[j:]
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
m2 = swap(m2, "+ _REF41 + _REF42: assert", "+ _REF41 + _REF42 + _REF43: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 112 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_112.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_112.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF43: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_112.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_112.draft-make_page.py', D + 'mend-112-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
