"""build.py [OUT.html] -- make the page from page.src.html: the core and the data pasted in; the first saying's two buttons, the picture of all
nineteen, the table and the picture's frame before a choice made by the core itself (so the page shows them before any script runs); the words of words.json; the body of body.txt
(its figures @@N:key@@ from ../numbers.json); the rooms of rooms.json (measure-rooms.js).  Stops if the core's test is older than the core or
the data, or did not pass, or if the figures file is older than the data."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
data_path = os.path.join(here, 'data.json'); out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(up, 'misquoted.html')
js = ("const fs = require('fs'); const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const c = require(process.argv[1]).init(d);"
      "console.log(JSON.stringify({view: [c.W, c.H], aview: [c.AW, c.allHeight()], b: c.buttons(d.seq[0]), where: c.place(0), all: c.all(), table: c.table(), blank: c.blank(process.argv[3], process.argv[4])}));")
W0 = json.loads(rd('words.json'))
C = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), data_path, W0['wait1'], W0['wait2']], capture_output=True, text=True, check=True).stdout)
if '--no-test' not in sys.argv:
    tc = rd('test-core.out'); must(re.search(r'TEST OF THE CORE: 0 different', tc), 'test-core.out does not say 0 different')
    must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, 'core.js')), os.path.getmtime(data_path)), 'test-core.out is older than the core or the data')
words = json.loads(rd('words.json')); rooms = json.loads(rd('rooms.json')); N = json.load(open(os.path.join(up, 'numbers.json'), encoding='utf-8'))
must(os.path.getmtime(os.path.join(up, 'numbers.json')) >= os.path.getmtime(os.path.join(up, 'books-mended.json')), 'numbers.json is older than the series')
def fill(t, where):
    for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', t): must(key in N, 'no figure called %s (%s)' % (key, where))
    return re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), t)
esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;')
table = '\n'.join('<tr><td>%s<span class="o">%s</span>%s</td>%s</tr>' % (esc(r[0]), esc(r[1]), ('<span class="m">%s</span>' % esc(r[4])) if r[4] else '', ''.join('<td class="n">%s</td>' % esc(v) for v in r[2:4])) for r in C['table'])
allpic = '<svg id="all" viewBox="0 0 %d %d" role="img" aria-labelledby="all-t"><title id="all-t">%s</title>%s</svg>' % (C['aview'][0], C['aview'][1], esc(words['allpicture']), C['all'])
body = fill(rd('body.txt').strip(), 'body')
for k, v in (('@@TABLE0@@', table), ('@@ALL0@@', allpic)): must(k in body, 'the body has no place for ' + k); body = body.replace(k, v)
words = {k: fill(v, k) for k, v in words.items()}
data = open(data_path, encoding='utf-8').read().strip(); must('</' not in data and '<!--' not in data, 'the data would end the script')
rep = {'CORE': rd('core.js'), 'DATA': data, 'VW': str(C['view'][0]), 'VH': str(C['view'][1]), 'SCENE0': C['blank'], 'WAIT1': words['wait1'], 'WAIT2': words['wait2'], 'B00': esc(C['b'][0]), 'B10': esc(C['b'][1]),
       'WHERE0': esc(C['where']) + ': which is the original wording?', 'BODY': body, 'TITLE': words['title'], 'DESCRIPTION': words['description'], 'LEAD': words['lead'], 'PICTITLE': words['picture'],
       'ROOM_ANS': rooms['ans'], 'ROOM_SAY': rooms['say'], 'ROOM_SAY2': rooms['say2'], 'ROOM_NOTE': rooms['note'], 'ROOM_MEDIA': rooms['media']}
out = rd('page.src.html')
for k in ('BODY', 'TITLE', 'DESCRIPTION', 'LEAD', 'PICTITLE', 'SCENE0', 'WAIT1', 'WAIT2', 'ROOM_SAY2', 'ROOM_SAY', 'ROOM_ANS', 'ROOM_NOTE', 'ROOM_MEDIA', 'WHERE0', 'B00', 'B10', 'VW', 'VH', 'CORE', 'DATA'):
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, rep[k])
left = re.findall(r'@@[A-Z0-9_:a-z]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(out_path, 'w', encoding='utf-8').write(out)
print('%s written: %d bytes; opens on: "%s" / "%s"' % (os.path.basename(out_path), len(out.encode()), C['b'][0], C['b'][1]))
