"""build.py DATA.json [OUT.html] -- make the page from page.src.html: the core and the data pasted in, the buttons, the first picture and words made by
the core itself (so the page shows them before any script runs), the words of words.json, the body of body.txt (its figures @@N:key@@ from
numbers.json) and the rooms of rooms.json (measure-rooms.js)."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
data_path = os.path.abspath(sys.argv[1]); out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(up, 'southern-cross.html')
D = json.load(open(data_path, encoding='utf-8')); N0 = [i for i, f in enumerate(D['flags']) if f[0] == 'Samoa'][0]          # the page opens on Samoa: a picture with something to see
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const o = {n: c.count(), view: [c.W, c.H], rows: []};"
      "for (let i = 0; i < c.count(); i++) o.rows.push({label: c.label(i), name: c.name(i), w: c.words(i), scene: c.scene(i), off: c.KEYS.map(k => c.off(i, k) === null ? null : c.one(c.off(i, k))), drawn: c.KEYS.map(k => c.offDrawn(i, k))}); console.log(JSON.stringify(o));")
C = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), data_path], capture_output=True, text=True, check=True).stdout)
tc = rd('test-core.out'); m = re.search(r'(\d+) flags compared; (\d+) different', tc); must(m and m.group(2) == '0', 'test-core.out')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, 'core.js')), os.path.getmtime(data_path)), 'test-core.out is older than the core or the data')
words = json.loads(rd('words.json')); rooms = json.loads(rd('rooms.json')); N = json.loads(rd('numbers.json'))
must(os.path.getmtime(os.path.join(here, 'numbers.json')) >= os.path.getmtime(data_path), 'numbers.json is older than the data')
def fill(t, where):
    for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', t): must(key in N, 'no figure called %s (%s)' % (key, where))
    return re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), t)
body = fill(rd('body.txt').strip(), 'body'); words = {k: fill(v, k) for k, v in words.items()}
# the picture's own figures are the write-up's: what the core says each star is off by, against numbers.json
KEY = {'Australia': 'au', 'New Zealand': 'nz', 'Samoa': 'ws', 'Papua New Guinea': 'pg', 'Brazil': 'br'}
for i, f in enumerate(D['flags']):
    p = KEY[f[0]] + ('m' if f[4] else '') + '_'
    for j, k in enumerate('bde'):
        must((C['rows'][i]['off'][j] is None) == ((p + 'off_' + k) not in N) and (C['rows'][i]['off'][j] is None or C['rows'][i]['off'][j] == N[p + 'off_' + k]), 'the page has %s for %s %s; numbers.json has %s' % (C['rows'][i]['off'][j], f[0], k, N.get(p + 'off_' + k)))
        must(C['rows'][i]['drawn'][j] is None or abs(C['rows'][i]['drawn'][j] - float(N[p + 'off_' + k])) < 0.11, 'the places as drawn give %s for %s %s; the words say %s' % (C['rows'][i]['drawn'][j], f[0], k, N.get(p + 'off_' + k)))
buttons = '\n'.join('<button type="button" data-i="%d" aria-pressed="%s">%s</button>' % (i, 'true' if i == N0 else 'false', r['label']) for i, r in enumerate(C['rows']))
data = open(data_path, encoding='utf-8').read().strip(); must('</' not in data and '<!--' not in data, 'the data would end the script')
rep = {'CORE': rd('core.js'), 'DATA': data, 'N0': str(N0), 'VW': str(C['view'][0]), 'VH': str(C['view'][1]), 'BUTTONS': buttons, 'SCENE0': C['rows'][N0]['scene'], 'SAY0': C['rows'][N0]['w'][0], 'NOTE0': C['rows'][N0]['w'][1],
       'NAME0': D['flags'][N0][0], 'BODY': body, 'TITLE': words['title'], 'DESCRIPTION': words['description'], 'LEAD': words['lead'], 'PICTITLE': words['picture'], 'ROOM_SAY': rooms['say'], 'ROOM_NOTE': rooms['note'], 'ROOM_MEDIA': rooms['media']}
out = rd('page.src.html')
for k in ('BODY', 'TITLE', 'DESCRIPTION', 'LEAD', 'PICTITLE', 'ROOM_SAY', 'ROOM_NOTE', 'ROOM_MEDIA', 'BUTTONS', 'SCENE0', 'SAY0', 'NOTE0', 'NAME0', 'N0', 'VW', 'VH', 'CORE', 'DATA'):
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, rep[k].replace('&', '&amp;').replace('<', '&lt;') if k in ('SAY0', 'NOTE0') else rep[k])
left = re.findall(r'@@[A-Z0-9_:a-z]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(out_path, 'w', encoding='utf-8').write(out)
print('%s written: %d bytes; %d flags; opens on: "%s"' % (os.path.basename(out_path), len(out.encode()), C['n'], C['rows'][N0]['w'][0]))
