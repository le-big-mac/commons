"""build.py [OUT] -- the page from its parts: page.src.html with core.js and the data pasted in and every @@N:key@@ filled from
numbers.json (a missing key stops the build).  The sentence on the eye check comes from part-eye.txt once the check is done;
until then the page says DRAFT there, and the publishing program refuses a page with DRAFT in it."""
import json, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
out = sys.argv[1] if len(sys.argv) > 1 else R + '../old-michaelmas.html'
s = open(R + 'page.src.html', encoding='utf-8').read(); N = json.load(open(R + '../numbers.json'))
s = s.replace('@@CORE@@', open(R + 'core.js', encoding='utf-8').read().strip())
s = s.replace('@@DATA@@', json.dumps(json.load(open(R + '../page-data.json')), separators=(',', ':')))
s = s.replace('@@EYE@@', open(R + 'part-eye.txt', encoding='utf-8').read().strip() if os.path.exists(R + 'part-eye.txt') else 'DRAFT: the eye check.')
import csv, html
mv = list(csv.DictReader(open(R + '../moves.csv', encoding='utf-8'))); assert len(mv) == N['T_great_plus1'], len(mv)
OLD_OF = {'Feb. 13': 'Old Candlemas', 'April 5': 'Old Lady Day', 'May 12': 'Old May Day', 'July 5': 'Old Midsummer', 'Aug. 12': 'Old Lammas', 'Oct. 10': 'Old Michaelmas', 'Nov. 22': 'Old Martinmas'}
def old_of(x):
    k = [n for d, n in OLD_OF.items() if x.endswith(d)]; assert len(k) == 1, x; return k[0]
s = s.replace('@@MOVES@@', '\n'.join('<tr><td>%s, %s<span class="o">%s</span></td><td>%s</td><td>%s</td></tr>' % (html.escape(r['place']), html.escape(r['county']), old_of(r['in_1792']), html.escape(r['in_1792']), html.escape(r['in_1816'])) for r in mv))
def fill(m):
    k = m.group(1); assert k in N, 'no figure named ' + k; return str(N[k])
s = re.sub(r'@@N:([A-Za-z0-9_]+)@@', fill, s); assert '@@' not in s, re.findall(r'@@[^@]*@@', s)[:3]
open(out, 'w', encoding='utf-8').write(s); print('built', out, len(s), 'characters')
