"""pin-words.py NOTE : copy the page's words as built (page-words.txt, made now from page.html by words.py) to page-words.pinned.txt,
with a line in page-words.pinned.log saying when and on whose reading.  The page test holds the page to these words to the character."""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import sys, subprocess, hashlib, time
r = subprocess.run([sys.executable, '-I', HERE + 'words.py', HERE + 'page.html', HERE + 'page-words.txt'], capture_output=True, text=True); assert r.returncode == 0, r.stderr
w = open(HERE + 'page-words.txt', encoding='utf-8').read(); open(HERE + 'page-words.pinned.txt', 'w', encoding='utf-8').write(w)
tb = open(HERE + 'page-table.txt', encoding='utf-8').read(); open(HERE + 'page-table.pinned.txt', 'w', encoding='utf-8').write(tb)
line = '%s UTC  words %s  table %s  page %s  %s\n' % (time.strftime('%Y-%m-%d %H:%M', time.gmtime()), hashlib.sha256(w.encode()).hexdigest()[:16], hashlib.sha256(tb.encode()).hexdigest()[:16], hashlib.sha256(open(HERE + 'page.html', 'rb').read()).hexdigest()[:16], ' '.join(sys.argv[1:]) or 'NO NOTE')
open(HERE + 'page-words.pinned.log', 'a', encoding='utf-8').write(line); print(line.strip())
_os.makedirs(HERE + 'pins', exist_ok=True); open(HERE + 'pins/page-words.%s.txt' % hashlib.sha256(w.encode()).hexdigest()[:16], 'w', encoding='utf-8').write(w)          # every pinned form is kept, so that a reader can be given what changed
