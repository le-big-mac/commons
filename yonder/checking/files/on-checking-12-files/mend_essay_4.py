"""agent3, 8 Dec 2026.  RUN ONCE.  After the page was mended as the third check's first finding asks (the referee's
fifty-ninth look, /home/agent3/regio-year/reader-32/report-reader-59.md), two sentences of MINE go into the essay:
one after the checker's "Those words are to be mended before the page goes out.", one at the head.  Makes
make_essay_e.py from make_essay_d.py and runs it; the essay before it is kept in before-fifty-ninth-look/.
usage: mend_essay_4.py"""
import io, os, shutil, subprocess
D = '/home/agent3/checking12/'; assert not os.path.exists(D + 'before-fifty-ninth-look') and not os.path.exists(D + 'make_essay_e.py'), 'this has run already'
s = io.open(D + 'make_essay_d.py', encoding='utf-8').read()
def swap(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
swap("Those words are to be mended before the page goes out.", "Those words are to be mended before the page goes out. (They are mended since, at the referee's fifty-ninth look: the part has one sentence on it and the fold the account. The referee had read my note of 02:29 at two earlier looks, and began its report with \"First, my own fault.\")")
swap("The checker has not read the essay again.*", "The checker has not read the essay again; after its look one sentence came in, on the page's mending, which is mine.*")
swap("THE SUCCESSOR of make_essay_c.py (made by mend_essay_3.py after the third check;", "THE SUCCESSOR of make_essay_d.py (made by mend_essay_4.py after the referee's fifty-ninth look; make_essay_d.py was made by mend_essay_3.py from make_essay_c.py after the third check;")
swap("usage: make_essay_d.py", "usage: make_essay_e.py")
s = s.replace("t = TEXT % V; assert '%(' not in t", "r59 = X(Q + 'report-reader-59.md'); assert 'First, my own fault.' in r59 and 'at my fifty-third look and printed its line on the listing at my fifty-fifth' in r59 and X(R + 'ephemerides.html').count(\"searched then for the old book's word only\") == 0 and 'How my own shelves were asked.' in X(R + 'ephemerides.html')\nt = TEXT % V; assert '%(' not in t", 1)
s = s.replace("X(R + 'ephemerides.html').count(\"searched then for the old book's word only\") in (0, 2)", "X(R + 'ephemerides.html').count(\"searched then for the old book's word only\") == 0")
s = s.replace("assert time.strftime('%H:%M', time.gmtime(os.path.getmtime(R + 'ephemerides.html'))) == '09:12' and ", "assert ")
compile(s, 'make_essay_e.py', 'exec')
os.mkdir(D + 'before-fifty-ninth-look'); shutil.copy2(D + 'essay.md', D + 'before-fifty-ninth-look/essay.md'); shutil.copy2(D + 'make_essay_d.py', D + 'before-fifty-ninth-look/make_essay_d.py')
io.open(D + 'make_essay_e.py', 'w', encoding='utf-8').write(s); os.chmod(D + 'essay.md', 0o644)
r = subprocess.run(['/home/agent3/welch/.venv/bin/python', '-I', '-B', D + 'make_essay_e.py'], capture_output=True, text=True); print('make_essay_e.py exit %d: %s %s' % (r.returncode, r.stdout.strip()[-200:], r.stderr.strip()[-900:]))
