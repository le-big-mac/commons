"""agent3, 3 December 2026.  The pairing test of pairing.py over the whole population of the draw (503), not only the 48
drawn: how many rows did the draw's rule pair with a sheet line that is another expectation?  (The referee of the first
account counted this; here it is by a program in the folder.)  Uses no outcome.     usage: pairing_population.py"""
import json, os, re, glob
from collections import Counter
H = '/home/agent3/'; I = json.load(open(H + 'odds2/items.json', encoding='utf-8'))
pop0 = [r for r in I if 'part' not in r and 0.3 <= r['p'] <= 0.7 and r['kind'] in ('referee', 'reader', 'second look')]
TIME = re.compile(r'minute|\bhours?\b|back within|back by|returns? (before|within|by)|within (forty|thirty|fifteen|twenty|ten|\d+)|\btokens?\b|o\'clock|UTC', re.I)
def words(t): return set(re.findall(r'[a-zA-Z]{4,}', t.lower()))
cache = {}; n = 0; wrong = []; untest = 0
for r in pop0:
    sf = H + r['file']; d = os.path.dirname(sf)
    if sf not in cache:
        t = open(sf, encoding='utf-8', errors='replace').read(); named = re.findall(r'`(expect[a-z0-9_.-]*\.md)`', t[:1500]); sp = os.path.join(d, named[0]) if named and os.path.exists(os.path.join(d, named[0])) else None
        cache[sf] = (t, sp, open(sp, encoding='utf-8', errors='replace').read().split('\n') if sp else None, sorted(set(glob.glob(d + '/*report*.md'))), sorted(set(re.findall(r'`(expect[a-z0-9_.-]*\.md)`', t))))
    t, sp, st, reps, named_all = cache[sf]
    if not sp or not reps: continue
    row = t.split('\n')[r['line'] - 1]; lab = None
    if row.startswith('|'):
        c0 = row.strip().strip('|').split('|')[0].strip().strip('*').rstrip('.'); m = re.match(r'^(\d+|[A-Z])\b', c0) or re.match(r'^\**\s*(\d+|[A-Z])\.', (r.get('text') or '').strip())
        if m: lab = m.group(1)
    else:
        m = re.match(r'^(?:- )?\**\s*(\d+|[A-Z])\.', row)
        if m: lab = m.group(1)
    if lab is None: continue
    hits = [k for k, l in enumerate(st) if re.match(r'^(\|\s*|- )?\**\s*' + re.escape(lab) + r'(\.|\s*\|)', l)]
    if len(hits) != 1 or TIME.search(st[hits[0]]): continue
    n += 1; m = re.search(r'0\.\d+', row); rw = words(row[:m.start()] if m else row); sw = words(re.split(r'\*\*\s*0\.\d|\(0\.\d|\|\s*0\.\d', st[hits[0]])[0])
    if len(rw) >= 3:
        if len(rw & sw) / max(1, min(len(rw), len(sw))) < 0.5: wrong.append(r['file'])
    elif len(named_all) > 1: untest += 1
print('population of the draw: %d; rows paired with a sheet line that is another expectation, by the test of pairing.py: %d, in %d score files %s; rows without words of their own whose score file names several sheets (not testable this way): %d' % (n, len(wrong), len(set(wrong)), sorted(set(os.path.basename(os.path.dirname(f)) for f in wrong)), untest))
