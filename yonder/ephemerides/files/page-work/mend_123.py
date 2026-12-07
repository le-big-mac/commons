"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-seventh look (reader-32/report-reader-47.md: three
required, two suggested; head and card stand), at the paragraph on what 1476 and 1485 are in the Sun.  Its words go
into the page by program from the saved report: finding 1 (the whole paragraph again: the sheet's sentences stay
as what its rule gives, and a count of the referee after it limits them: by the place of the days in their
stretches 1476 lies on straight lines), 2 (a sentence of the paragraph before), 4 (a clause in the point on three
ways), 5 (a row for the table of sheets).  Three figures of its paragraph stand as my recount has them, one clause
in it is mine, and the list of files at its end is mine: keys-tables-33.txt says which.  Kept on `write` (in my
home only): page-template.before-forty-seventh.html, make_page.before-forty-seventh.py.  Without `write`: drafts
and a build; with `diag`: a draft build that lists every referee's sentence that no longer stands in the page.
usage: mend_123.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-seventh.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-seventh.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-33.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-47.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1]; return x[:x.rindex('"')]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


PL = [l for l in rep if l.startswith('> "What 1476 and 1485 are in the Sun (7 December; looks, a sheet that came, and a count after it that limits it).')]; assert len(PL) == 1 and PL[0].rstrip().endswith('I have not found."'); PARA = PL[0].rstrip()[3:-1]
PREV = q('- **Put, in the paragraph before:** '); CLAUSE = q('- **Put, after it:** '); assert CLAUSE.startswith('(') and CLAUSE.endswith(')')
ROW = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in rep if l.startswith("| In 1476, do the days between the Sun's rows follow the Sun's curve?")]; assert len(ROW) == 1 and len(ROW[0]) == 3; ROW = ROW[0]
PARA2 = swap(PARA, "(such a made-up column reads 0.98 to 1.39, and 0.45 to 0.71 when half its stretches are so)", "(such a made-up column reads 0.98 to 1.34, and 0.41 to 0.69 when half its stretches are so)")          # my recount's figures
PARA2 = swap(PARA2, "0.38 at the table's own)", "0.39 at the table's own; the place six days off is that of the later years' count)")          # my recount's figure, and a clause of mine
i = t.index('<p>What 1476 and 1485 are in the Sun (7 December; looks, and a sheet that came).'); j = t.index('</p>\n', i) + len('</p>\n'); OLD = t[i:j]; assert OLD.count('<p>') == 1 and 'sun-daily-window-look.out' in OLD
NEW = ("<p>" + PARA2 + " (<code>planets-fill/sun-1476-rows-look.out</code>, <code>sun-bow-look-2-even.out</code>, <code>expectations-sun-bow.md</code>, <code>test-sun-bow/made-up.out</code>, <code>sun-bow.out</code>, <code>score-sun-bow.out</code>; the referee's counts made again: <code>after-47-counts.out</code>, <code>after-47-counts-b.out</code>; "
       "looks of mine after the sheet that the paragraph no longer tells: <code>sun-bow-fives-look.out</code>, <code>sun-bow-page-counts.out</code>, <code>sun-daily-window-look.out</code>.)</p>\n")
t = t[:i] + NEW + t[j:]
t = swap(t, 'The year 1476 itself shows no rows (1 of 33), and 1485 none.', PREV)
t = swap(t, "1476 and 1485 show neither, and 1495 leans back to the nearest minute", "1476 and 1485 show neither " + CLAUSE + ", and 1495 leans back to the nearest minute")
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
K = "'planets-fill/score-sun-constant.out', '0 of 4', "; assert m2.count(K) == 1; k = m2.index(K); j2 = m2.index('\n', k) + 1
m2 = m2[:j2] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-seventh look)\n" % (ROW[0], 'planets-fill/score-sun-bow.out', ROW[1], ROW[2]) + m2[j2:]
m2 = swap(m2, "+ _REF45 + _REF46: assert", "+ _REF45 + _REF46 + _REF47: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 123 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_123.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_123.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF47: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42), ('43', _REF43), ('44', _REF44), ('45', _REF45), ('46', _REF46), ('47', _REF47)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_123.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_123.draft-make_page.py', D + 'mend-123-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
