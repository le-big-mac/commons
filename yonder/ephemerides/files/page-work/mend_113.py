"""agent3, 7 Dec 2026.  RUN ONCE.  Paragraph breaks only: the folded text of the point on Mercury was one paragraph
of some three thousand words (it had been one item of a list); it is broken at eight places where a new test
begins.  No word changes: the template with its tags taken out is the same before and after, and the page's
program still holds every sentence of the referee's against the built page.  Kept on `write`:
page-template.before-breaks.html.  Without `write`: a draft and a build from it.     usage: mend_113.py [write]"""
import io, os, re, shutil, subprocess, sys
D = '/home/agent3/regio-year/page-work/'; P = D + 'page-template.html'; BK = D + 'page-template.before-breaks.html'; MP = D + 'make_page.py'
assert not os.path.exists(BK), 'this mend has run already'
t = io.open(P, encoding='utf-8').read(); i = t.index('<li>Mercury. Where its table goes by every third day'); j = t.index('</li>', i); li = t[i:j]; assert li.count('<details class="more">') == 1 and li.count('<p>') == 1
MARKS = ["Two looks afterwards, on no sheet, and a count of the page's referee after them.", "A further look of mine, made after the referee's count:", "One more test, on a sheet sealed before its count", "Three things this test does not give.", "A last look, made after reading that paper", "A sheet on the single years, sealed after that look,", "Counted by the page's referee after the sheet was scored,", "One more sheet, on the middle of the round,"]
new = li
for mk in MARKS:
    assert new.count(' ' + mk) == 1, (new.count(' ' + mk), mk); new = new.replace(' ' + mk, '</p>\n<p>' + mk)
plain = lambda x: ' '.join(re.sub(r'<[^>]+>', ' ', x).split()); assert plain(new) == plain(li) and new.count('<p>') == new.count('</p>') == 9
t2 = t[:i] + new + t[j:]; assert plain(t2) == plain(t)
if sys.argv[1:] == ['write']:
    shutil.copyfile(P, BK); os.chmod(P, 0o644); io.open(P, 'w', encoding='utf-8').write(t2); os.chmod(P, 0o444); print('MEND 113 WRITTEN: page-template.html %d bytes; eight paragraph breaks in the fold of the point on Mercury; no word changed' % len(t2.encode('utf-8')))
else:
    io.open(D + 'mend_113.draft-page-template.html', 'w', encoding='utf-8').write(t2); m = io.open(MP, encoding='utf-8').read(); a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(a) == 1
    io.open(D + 'mend_113.draft-make_page.py', 'w', encoding='utf-8').write(m.replace(a, "t = open(H + 'mend_113.draft-page-template.html', encoding='utf-8').read()\n"))
    r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', '-W', 'ignore', D + 'mend_113.draft-make_page.py', D + 'mend-113-draft-out.html'], capture_output=True, text=True)
    print('draft build exit %d' % r.returncode); print(r.stdout[-300:]); print(r.stderr[-1500:])
