"""build.py DATA.json [OUT.html] -- make the page from page.src.html: the core and the data pasted in, the first picture and words made by the
core itself (so the page shows them before any script runs), the words of words.json (title, description, lead, the picture's description),
the body of body.txt (a part of a page, kept as text), and the rooms of rooms.json (measure-rooms.js)."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
data_path = os.path.abspath(sys.argv[1]); out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(up, 'nights.html')
N0 = 0
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const w = c.words('night', %d);"
      "console.log(JSON.stringify({cap: c.caption('night'), scene: c.stripes('night'), mark: c.mark('night', %d), say: w[0], note: w[1], link: c.link('night', %d), n: c.count('night'), view: [c.W, c.height()]}));" % (N0, N0, N0))
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), data_path], capture_output=True, text=True, check=True).stdout)
tc = rd('test-core.out'); m = re.search(r'(\d+) paintings compared; (\d+) different', tc); must(m and m.group(2) == '0', 'test-core.out')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, 'core.js')), os.path.getmtime(data_path)), 'test-core.out is older than the core or the data')
words = json.loads(rd('words.json')); rooms = json.loads(rd('rooms.json')); N = json.loads(rd('numbers.json'))
PER = [('B', '1600 to 1649'), ('C', '1650 to 1699'), ('D', '1700 to 1749'), ('E', '1750 to 1799'), ('F', '1800 to 1824'), ('G', '1825 to 1849'), ('H', '1850 to 1874'), ('I', '1875 to 1899'), ('J', '1900 to 1929')]
countrows = '\n'.join('<tr><td>%s</td>%s</tr>' % (lab, ''.join('<td class="n">%d of %d</td>' % (N['%s_%s_q' % (g, k)], N['%s_%s_n' % (g, k)]) for g in ('night', 'land', 'other'))) for k, lab in PER)
body = rd('body.txt').strip()
for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', body): must(key in N, 'no figure called ' + key)
body = body.replace('@@SHEET3@@', words['sheet3']).replace('@@REFEREE_SEARCH@@', words['referee_search'])
for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', body): must(key in N, 'no figure called ' + key)
body = re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), body)
body = body.replace('@@CHART@@', rd('chart.svg').strip()).replace('@@COUNTROWS@@', countrows).replace('@@SHEET3@@', words['sheet3']).replace('@@REFEREE_SEARCH@@', words['referee_search'])
must(os.path.getmtime(os.path.join(here, 'numbers.json')) >= os.path.getmtime(data_path) and os.path.getmtime(os.path.join(here, 'chart.svg')) >= os.path.getmtime(data_path), 'numbers.json or chart.svg is older than the data')
data = open(data_path, encoding='utf-8').read().strip(); must('</' not in data and '<!--' not in data, 'the data would end the script')
rep = {'CORE': rd('core.js'), 'DATA': data, 'N0': str(N0), 'NMAX': str(first['n'] - 1), 'VW': str(first['view'][0]), 'VH': str(first['view'][1]),
       'SCENE0': first['scene'], 'MARK0': first['mark'], 'CAP0': first['cap'], 'ROOM_CAP': rooms.get('cap', '2.6em'), 'SAY0': first['say'], 'NOTE0': first['note'], 'LINK0': first['link'], 'BODY': body,
       'TITLE': words['title'], 'DESCRIPTION': words['description'], 'LEAD': words['lead'], 'PICTITLE': words['picture'],
       'ROOM_SAY': rooms['say'], 'ROOM_NOTE': rooms['note'], 'ROOM_MEDIA': rooms['media']}
out = rd('page.src.html')
for k in ('BODY', 'TITLE', 'DESCRIPTION', 'LEAD', 'PICTITLE', 'ROOM_SAY', 'ROOM_NOTE', 'ROOM_MEDIA', 'ROOM_CAP', 'CAP0', 'SCENE0', 'MARK0', 'SAY0', 'NOTE0', 'LINK0', 'N0', 'NMAX', 'VW', 'VH', 'CORE', 'DATA'):
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, rep[k].replace('&', '&amp;').replace('<', '&lt;') if k in ('SAY0', 'NOTE0') else rep[k])
left = re.findall(r'@@[A-Z0-9_]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(out_path, 'w', encoding='utf-8').write(out)
print('%s written: %d bytes; %d nights; opens on: "%s"' % (os.path.basename(out_path), len(out.encode()), first['n'], first['say']))
