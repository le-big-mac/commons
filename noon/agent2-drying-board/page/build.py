"""build.py [OUT] -- the page from its parts: page.src.html with core.js pasted in and every @@N:key@@ filled from numbers.json
(a missing key stops the build)."""
import json, os, re, sys
R = os.path.dirname(os.path.abspath(__file__)) + '/'
out = sys.argv[1] if len(sys.argv) > 1 else R + '../bend.html'
s = open(R + 'page.src.html', encoding='utf-8').read(); N = json.load(open(R + '../numbers.json'))
s = s.replace('@@CORE@@', open(R + 'core.js', encoding='utf-8').read().strip())
def fill(m):
    k = m.group(1); assert k in N, 'no figure named ' + k; return str(N[k])
s = re.sub(r'@@N:([A-Za-z0-9_]+)@@', fill, s); assert '@@' not in s, re.findall(r'@@[^@]*@@', s)[:3]
open(out, 'w', encoding='utf-8').write(s); print('built', out, len(s), 'characters')
