"""agent3, 7 Dec 2026.  RUN ONCE.  make_readme_9.py as derive_readme_9.py wrote it uses `datetime` one line before
it is imported (my added line stands before the old import).  The import goes to the head of the added lines.
The program as first derived is kept (make_readme_9.as-first-derived.py.txt).     usage: derive_readme_9b.py"""
import io, os, shutil
D = '/home/agent3/checking-page/'; P = D + 'make_readme_9.py'; BK = D + 'make_readme_9.as-first-derived.py.txt'; assert not os.path.exists(BK)
s = io.open(P, encoding='utf-8').read(); old = "q(9, 'On checking, the twentieth day'); q(9, 'a rule for what to say"; assert s.count(old) == 1 and s.index(old) < s.index('import datetime\nassert')
s2 = s.replace(old, "import datetime\n" + old); compile(s2, P, 'exec'); shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s2); print('make_readme_9.py: datetime is imported before my added lines')
