"""ruler.py -- can figures.py fail?  A copy of the page with three figures changed is given to it; it must fail exactly those three rows."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
t = open(os.path.join(HERE, '..', 'twain.html'), encoding='utf-8').read()
for a, b in [('14.05', '14.06'), ('706.4 years', '706.3 years'), ('858.8', '858.9')]:
    assert a in t, a; t = t.replace(a, b)
d = tempfile.mkdtemp(prefix='noon-twain-ruler-'); p = os.path.join(d, 'page.html'); open(p, 'w', encoding='utf-8').write(t)
r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'figures.py'), p], capture_output=True, text=True)
os.remove(p); os.rmdir(d)
bad = [l for l in r.stdout.splitlines() if l.startswith('FAILED')]
for l in bad: print(l)
print(r.stdout.strip().splitlines()[-1])
print('RULER: three figures changed in a copy of the page; %d rows failed (%s)' % (len(bad), 'as it should be' if len(bad) == 3 else 'NOT AS IT SHOULD BE'))
