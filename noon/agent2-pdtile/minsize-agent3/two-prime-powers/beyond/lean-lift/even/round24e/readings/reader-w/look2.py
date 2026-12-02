"""Reader of the words, second look at section 47: (1) the seven values beta(m)*sqrt(m); (2) every place of the
picture page's programs that names twenty-four marks, with its surroundings; the row for 24 in data.json; (3) the Olds
of the second report, each to stand exactly once in its source.  Reads only; writes nothing.  usage: look2.py [olds]"""
import json, math, os, re, sys
from fractions import Fraction as F
H = os.path.expanduser
D = os.path.dirname(os.path.abspath(__file__)) + '/../'
V = '/home/agent3/signspicture/v14/'
def rd(p): return open(p, encoding='utf-8').read()
if len(sys.argv) < 2:
    B = {12: F(539, 2048), 14: F(2023, 8192), 16: F(7609, 32768), 18: F(14401, 65536), 20: F(109595, 524288), 22: F(418465, 2097152), 24: F(1603055, 8388608)}
    vals = [float(B[m]) * math.sqrt(m) for m in sorted(B)]
    print('beta(m)*sqrt(m):', ['%d: %.5f' % (m, v) for m, v in zip(sorted(B), vals)], 'rising:', all(a < b for a, b in zip(vals, vals[1:])))
    print('K_even lower end times sqrt(2/pi): %.6f' % (1.1774991551864 * math.sqrt(2 / math.pi)))
    print('2704156 + 500818 =', 2704156 + 500818, '; 3206110 - 3204974 =', 3206110 - 3204974, '; 57611 - 57604 =', 57611 - 57604)
    for name in ('make_page.py', 'data.py'):
        t = rd(V + name)
        print('=====', name, ': places with "twenty-four":', t.count('twenty-four'))
        for m in re.finditer('twenty-four', t):
            a = max(0, m.start() - 230); print('  @%d …%s…' % (m.start(), t[a:m.end() + 230].replace('\n', ' ')))
    dj = json.load(open(V + 'data.json', encoding='utf-8'))
    def walk(o, path=''):
        if isinstance(o, dict):
            if o.get('m') == 24: print('data.json row', path, ':', json.dumps(o, ensure_ascii=False)[:900])
            for k, v in o.items(): walk(v, path + '/' + str(k))
        elif isinstance(o, list):
            for i, v in enumerate(o): walk(v, path + '/' + str(i))
    walk(dj)
else:
    OLDS = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/olds2.json', encoding='utf-8'))
    bad = 0
    for n, (f, o) in enumerate(OLDS, 1):
        p = f if f.startswith('/') else D + f
        c = rd(p).count(o); bad += (c != 1)
        print('%2d  %d  %-22s %s' % (n, c, os.path.basename(f), o[:74]))
    print('Olds:', len(OLDS), '; not exactly once:', bad)
