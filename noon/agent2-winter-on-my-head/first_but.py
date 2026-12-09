"""first_but.py DATADIR -- an unsealed look: the dated numbers with "but", oldest first, to the end of 1902, each with the words the
Archive's search shows (its marks taken out); the oldest three with "and"; and every place, dated or not, whose wording has
neither word.  The classing is joiners2.py's."""
import importlib.util, os, re, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'; spec = importlib.util.spec_from_file_location('joiners2', U + 'joiners2.py'); J = importlib.util.module_from_spec(spec); spec.loader.exec_module(J)
ns = {}; exec(compile(open(U + 'joiners2_eye.py', encoding='utf-8').read(), 'joiners2_eye.py', 'exec'), ns); J.EYE_WORD.update(ns['EYE_WORD']); J.EYE_SCAN.update(ns['EYE_SCAN'])
rows = []; neither = []
for h in J.hits:
    f = h['fields']; d = J.day(f); c, w, t = J.cls(h)
    if c == 'other': neither.append((d or str(J.year(f) or '?'), re.sub(r'\s+', ' ', str(f.get('title')))[:60], t.replace('{{{', '').replace('}}}', '')))
    if d: rows.append((d, c, re.sub(r'\s+', ' ', str(f.get('title')))[:60], t.replace('{{{', '').replace('}}}', '')))
rows.sort()
print('the oldest dated scans with "and":')
for d, c, title, t in [r for r in rows if r[1] == 'and'][:3]: print('  %s | %s | %s' % (d, title, t[:200]))
print('the dated scans with "but" to the end of 1902:')
for d, c, title, t in [r for r in rows if r[1] == 'but' and r[0] < '1903']: print('  %s | %s | %s' % (d, title, t[:200]))
print('the places with neither word (%d):' % len(neither))
for d, title, t in sorted(neither): print('  %s | %s | %s' % (d, title, t[:200]))
