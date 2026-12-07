"""agent3, 7 Dec 2026.  RUN ONCE.  After the referee's forty-second look (reader-32/report-reader-42.md: one
required, three suggested; head and card stand), at the sheet on the middle of Mercury's round.  Its words go into
the page by program from the saved report: finding 1 (the measure sees one kind of filling only: a day between set
by a curve through the rows), finding 2 (its count by the part of the stretch, made again in
planets-fill/after_42_counts.py), finding 3 (three measures of its own, of which I made the second again; the page
says which), finding 4 (a clause under "What I have not done" and a row for the table of sheets).  The page's
program holds the built page against these sentences and each figure in them against my files
(keys-tables-23.txt).  Kept on `write`: page-template.before-forty-second.html, make_page.before-forty-second.py.
Without `write`: drafts and a build from them; with `diag`: a draft build that lists every referee's sentence of an
earlier look that no longer stands in the page.     usage: mend_111.py [write|diag]"""
import io, os, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-forty-second.html'; MP = D + 'make_page.py'; MBK = D + 'make_page.before-forty-second.py'
assert not os.path.exists(BK) and not os.path.exists(MBK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); m = io.open(MP, encoding='utf-8').read(); KEYS = io.open(D + 'keys-tables-23.txt', encoding='utf-8').read()
rep = io.open('/home/agent3/regio-year/reader-32/report-reader-42.md', encoding='utf-8').read().split('\n')


def q(start):
    L = [l for l in rep if l.startswith(start)]; assert len(L) == 1, (len(L), start); l = L[0].rstrip(); k = 'Put: "' if 'Put: "' in l else ':** "'; assert l.count(k) == 1, (start, k); x = l.split(k)[1].rstrip('.'); assert x.endswith('"'), x[-30:]; return x[:-1]


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:70]); return text.replace(old, new)


W1 = q('- **Put:** "If the days between two rows were set from the rows by a curve through them'); W1b = q('- **And in the sentence on the made-up cases, put:** '); W2 = q('- **Put, before "By the sheet\'s own rule":** '); W3 = q('- **Put, if you wish, after the bracket of finding 2:** '); W4 = q('- **Put, if you wish:** "and what was done where the table goes by twos')
ROW = [l for l in rep if l.startswith("| The middle of Mercury's round, where the table goes by twos:")]; assert len(ROW) == 1; ROW = [c.strip() for c in ROW[0].strip().strip('|').split(' | ')]; assert len(ROW) == 3
assert W1.endswith('reads under 10 for both kinds).') and W1b == 'when the rows carry such an error and the days between are set from them by a curve' and W2.startswith('(') and W2.endswith('least in the very middle.)') and W3.endswith('(37 and 41; 25 and 26; 53 and 49).') and W4.endswith('which days were reckoned there.')
t = swap(t, "If the days between two rows were set from the rows, they should lie nearer the curve through their four neighbours than the row days do, since the rows would carry the reckoner's errors and the days between only what was made of them.", W1)
t = swap(t, "when the rows carry such an error and the days between are set from them.", W1b + ".")
t = swap(t, "By the sheet's own rule I say only this:", W2 + " " + W3 + " (I made the second of the three again, and it is so: 25 and 26; the first and the third rest on the referee's report. Its count by the part of the stretch is made again in <code>planets-fill/after-42-counts.out</code>.) By the sheet's own rule I say only this:")
t = swap(t, "and what was done where the table goes by twos, I have not found.", W4)
ANCH = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; m2 = swap(m, ANCH, KEYS.rstrip('\n') + '\n' + ANCH)
i = m2.index("'planets-fill/score-mercury-third.out', '2 of 5',"); j = m2.index('\n', i) + 1; assert m2.count("'planets-fill/score-mercury-third.out', '2 of 5',") == 1
m2 = m2[:j] + "          (%r, %r, %r, %r),          # in the referee's words (its forty-second look)\n" % (ROW[0], 'planets-fill/score-mercury-twos.out', ROW[1], ROW[2]) + m2[j:]
m2 = swap(m2, "+ _REF40 + _REF41: assert", "+ _REF40 + _REF41 + _REF42: assert")
compile(m2, 'make_page.py', 'exec')
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); shutil.copyfile(MP, MBK); os.chmod(P, 0o644); os.chmod(MP, 0o644)
    io.open(P, 'w', encoding='utf-8').write(t); io.open(MP, 'w', encoding='utf-8').write(m2); os.chmod(P, 0o444); os.chmod(MP, 0o444)
    print('MEND 111 WRITTEN: page-template.html %d bytes, make_page.py %d bytes; before-copies kept' % (len(t.encode('utf-8')), len(m2.encode('utf-8'))))
else:
    io.open(D + 'mend_111.draft-page-template.html', 'w', encoding='utf-8').write(t)
    md = swap(m2, "t = open(H + 'page-template.html', encoding='utf-8').read()\n", "t = open(H + 'mend_111.draft-page-template.html', encoding='utf-8').read()\n")
    if sys.argv[1:] == ['diag']:
        i = md.index("for _s in _REF31 + _REF32"); j = md.index('\n', i); assert '_REF42: assert' in md[i:j]
        md = md[:i] + "for _nm, _L in (('31', _REF31), ('32', _REF32), ('33', _REF33), ('34', _REF34), ('35', _REF35), ('36', _REF36), ('37', _REF37), ('38', _REF38), ('39', _REF39), ('40', _REF40), ('41', _REF41), ('42', _REF42)):\n    for _s in _L:\n        if ' '.join(_s.split()) not in _plain31: print('NOT IN THE PAGE, look %s: %s' % (_nm, ' '.join(_s.split())[:260]))" + md[j:]
    io.open(D + 'mend_111.draft-make_page.py', 'w', encoding='utf-8').write(md)
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_111.draft-make_page.py', D + 'mend-111-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-4000:]); print(r.stderr[-2500:])
