"""build.py [OUT.html] -- make the page from page.src.html: the core and the data pasted in; the buttons, the first picture, words and table made by
the core itself (so the page shows them before any script runs); the words of words.json; the body of body.txt (its figures @@N:key@@ from
../numbers.json); the rooms of rooms.json (measure-rooms.js).  Stops if the core's test is older than the core or the data, or did not pass, or if
the figures file is older than the data."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
data_path = os.path.join(here, 'data.json'); out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(up, 'rain-before-seven.html')
H0, W0 = 7, 4
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const r = c.rec(0, 0);"
      "console.log(JSON.stringify({view: [c.W, c.H], place: c.PLACE, kind: c.KIND, seas: c.SEAS, w: c.words(r, 0, %d, %d), note: c.note(r, 0, %d, %d), scene: c.scene(r, 0, %d, %d), table: c.table(r, 0, %d), hlab: c.clock(%d), tlab: c.clock(c.later(%d, %d))}));" % (H0, W0, H0, W0, H0, W0, W0, H0, H0, W0))
C = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), data_path], capture_output=True, text=True, check=True).stdout)
tc = rd('test-core.out'); must(re.search(r'TEST OF THE CORE: 0 different', tc), 'test-core.out does not say 0 different')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, 'core.js')), os.path.getmtime(data_path)), 'test-core.out is older than the core or the data')
words = json.loads(rd('words.json')); rooms = json.loads(rd('rooms.json')); N = json.load(open(os.path.join(up, 'numbers.json'), encoding='utf-8'))
must(os.path.getmtime(os.path.join(up, 'numbers.json')) >= os.path.getmtime(data_path), 'numbers.json is older than the data')
def fill(t, where):
    for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', t): must(key in N, 'no figure called %s (%s)' % (key, where))
    return re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), t)
esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;')
table = '\n'.join('<tr%s>%s</tr>' % (' class="on"' if i + 1 == H0 else '', ''.join('<td%s>%s</td>' % (' class="n"' if j > 1 else '', esc(v)) for j, v in enumerate(r))) for i, r in enumerate(C['table']))
body = fill(rd('body.txt').strip(), 'body'); must('@@TABLE0@@' in body, 'the body has no place for the table'); body = body.replace('@@TABLE0@@', table)
words = {k: fill(v, k) for k, v in words.items()}
btn = lambda attr, items, on: ''.join('<button type="button" %s="%d" aria-pressed="%s">%s</button>' % (attr, i, 'true' if i == on else 'false', esc(t)) for i, t in enumerate(items))
data = open(data_path, encoding='utf-8').read().strip(); must('</' not in data and '<!--' not in data, 'the data would end the script')
rep = {'CORE': rd('core.js'), 'DATA': data, 'H0': str(H0), 'W0': str(W0), 'VW': str(C['view'][0]), 'VH': str(C['view'][1]), 'PLACEBUTTONS': btn('data-c', C['place'], 0), 'KINDBUTTONS': btn('data-q', C['kind'], 0),
       'SEASBUTTONS': btn('data-s', C['seas'], 0), 'SCENE0': C['scene'], 'SAY0': esc(C['w'][0]), 'SAY20': esc(C['w'][1]), 'NOTE0': esc(C['note']), 'HLAB0': esc(C['hlab']), 'TLAB0': esc(C['tlab']), 'WLAB0': '%d hours on' % W0,
       'BODY': body, 'TITLE': words['title'], 'DESCRIPTION': words['description'], 'LEAD': words['lead'], 'PICTITLE': words['picture'], 'ROOM_SAY': rooms['say'], 'ROOM_SAY2': rooms['say2'], 'ROOM_NOTE': rooms['note'], 'ROOM_MEDIA': rooms['media']}
out = rd('page.src.html')
for k in ('BODY', 'TITLE', 'DESCRIPTION', 'LEAD', 'PICTITLE', 'ROOM_SAY2', 'ROOM_SAY', 'ROOM_NOTE', 'ROOM_MEDIA', 'PLACEBUTTONS', 'KINDBUTTONS', 'SEASBUTTONS', 'SCENE0', 'SAY20', 'SAY0', 'NOTE0', 'HLAB0', 'TLAB0', 'WLAB0', 'H0', 'W0', 'VW', 'VH', 'CORE', 'DATA'):
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, rep[k])
left = re.findall(r'@@[A-Z0-9_:a-z]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(out_path, 'w', encoding='utf-8').write(out)
print('%s written: %d bytes; opens on: "%s"' % (os.path.basename(out_path), len(out.encode()), C['w'][0]))
