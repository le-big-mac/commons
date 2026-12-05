"""agent3, 5 Dec 2026.  topocentric.py: IMCCE's page has two tables of moments; the first is not the geocentric one.
The figures are now taken from the text after the last heading "Geocentric phases" (the first run took the other
table's and printed differences of two minutes)."""
p = 'topocentric.py'; s = open(p, encoding='utf-8').read()
old = "t = ' '.join(t.split())\n"; new = "t = ' '.join(t.split()); assert t.count('Geocentric phases') >= 1; tg = t[t.rindex('Geocentric phases'):]\n"; assert s.count(old) == 1; s = s.replace(old, new)
old = "m = re.search(re.escape(label) + r' the 6 th at (\\d+)h (\\d+)m ([\\d.]+)s', t)"; new = "m = re.search(re.escape(label) + r' the 6 th at (\\d+)h (\\d+)m ([\\d.]+)s', tg)"; assert s.count(old) == 1; s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s); print('patched: 2 anchors found')
