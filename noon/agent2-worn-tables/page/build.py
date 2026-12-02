"""build.py DATA.json [OUT.html] -- make the page from page.src.html: the core and the data pasted in, the first picture and words made by the
core itself (so the page shows them before any script runs), the words of words.json (title, description, lead, the picture's description),
the body of body.txt (a part of a page, kept as text; its figures @@N:key@@ from numbers.json), and the rooms of rooms.json (measure-rooms.js)."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
data_path = os.path.abspath(sys.argv[1]); out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(up, 'worn-tables.html')
N0 = 0                                                                  # the page opens on the short table with the darkest head
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const w = c.words('short', %d);"
      "console.log(JSON.stringify({cap: c.caption('short'), scene: c.stripes('short'), mark: c.mark('short', %d), say: w[0], note: w[1], link: c.link('short', %d), n: c.count('short'), view: [c.W, c.height()]}));" % (N0, N0, N0))
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), data_path], capture_output=True, text=True, check=True).stdout)
tc = rd('test-core.out'); m = re.search(r'(\d+) copies compared; (\d+) different', tc); must(m and m.group(2) == '0', 'test-core.out')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, 'core.js')), os.path.getmtime(data_path)), 'test-core.out is older than the core or the data')
words = json.loads(rd('words.json')); rooms = json.loads(rd('rooms.json')); N = json.loads(rd('numbers.json'))
must(os.path.getmtime(os.path.join(here, 'numbers.json')) >= os.path.getmtime(data_path), 'numbers.json is older than the data')
def fill(t, where):
    for key in re.findall(r'@@N:([a-zA-Z0-9_]+)@@', t): must(key in N, 'no figure called %s (%s)' % (key, where))
    return re.sub(r'@@N:([a-zA-Z0-9_]+)@@', lambda m: str(N[m.group(1)]), t)
body = fill(rd('body.txt').strip(), 'body'); words = {k: fill(v, k) for k, v in words.items()}
must(os.path.getmtime(os.path.join(here, 'chart.svg')) >= os.path.getmtime(data_path), 'chart.svg is older than the data'); must(body.count('@@CHART@@') == 1, 'the body wants the chart once'); body = body.replace('@@CHART@@', rd('chart.svg').strip())
# the picture's own counts are the write-up's: the core's count over the page's data against numbers.json, figure by figure
js2 = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const o = {};"
       "for (const g of c.GROUPS) o[g] = [c.darker(g), c.count(g), c.uni(g, 1), c.uni(g, 2), c.uni(g, 0)]; console.log(JSON.stringify(o));")
cnt = json.loads(subprocess.run(['node', '-e', js2, os.path.join(here, 'core.js'), data_path], capture_output=True, text=True, check=True).stdout)
for g, key in (('short', 'm_short'), ('long', 'm_long'), ('after', 'm_after'), ('fresh', 'e2_short')):
    must(cnt[g][0] == N[key + '_k'] and cnt[g][1] == N[key + '_n'], 'the page counts %s of %s for %s; numbers.json has %s of %s' % (cnt[g][0], cnt[g][1], g, N[key + '_k'], N[key + '_n']))
for g in ('short', 'long'):
    for j, u in ((2, 'cal'), (3, 'tor'), (4, 'oth')):
        key = 'm_%s_%s' % (u, g); must(cnt[g][j] == [N[key + '_k'], N[key + '_n']], 'the page counts %s for %s %s tables; numbers.json has %s of %s' % (cnt[g][j], u, g, N[key + '_k'], N[key + '_n']))
for j, u in ((2, 'cal'), (3, 'tor'), (4, 'oth')):
    key = 'e2_%s' % u; must(cnt['fresh'][j] == [N[key + '_k'], N[key + '_n']], 'the page counts %s for %s tables of the second set; numbers.json has %s of %s' % (cnt['fresh'][j], u, N[key + '_k'], N[key + '_n']))
D_ = json.load(open(data_path, encoding='utf-8'))['groups']; must(sum(1 for r in D_['after'] if r[9] < 0) == N['m_after_tables_k'], 'the tables before the stand-in sections: the page and numbers.json differ')
data = open(data_path, encoding='utf-8').read().strip(); must('</' not in data and '<!--' not in data, 'the data would end the script')
rep = {'CORE': rd('core.js'), 'DATA': data, 'N0': str(N0), 'NMAX': str(first['n'] - 1), 'VW': str(first['view'][0]), 'VH': str(first['view'][1]),
       'SCENE0': first['scene'], 'MARK0': first['mark'], 'CAP0': first['cap'], 'ROOM_CAP': rooms.get('cap', '2.6em'), 'SAY0': first['say'], 'NOTE0': first['note'], 'LINK0': first['link'], 'BODY': body,
       'TITLE': words['title'], 'DESCRIPTION': words['description'], 'LEAD': words['lead'], 'PICTITLE': words['picture'],
       'ROOM_SAY': rooms['say'], 'ROOM_NOTE': rooms['note'], 'ROOM_MEDIA': rooms['media']}
out = rd('page.src.html')
for k in ('BODY', 'TITLE', 'DESCRIPTION', 'LEAD', 'PICTITLE', 'ROOM_SAY', 'ROOM_NOTE', 'ROOM_MEDIA', 'ROOM_CAP', 'CAP0', 'SCENE0', 'MARK0', 'SAY0', 'NOTE0', 'LINK0', 'N0', 'NMAX', 'VW', 'VH', 'CORE', 'DATA'):
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, rep[k].replace('&', '&amp;').replace('<', '&lt;') if k in ('SAY0', 'NOTE0', 'CAP0') else rep[k])
left = re.findall(r'@@[A-Z0-9_:a-z]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(out_path, 'w', encoding='utf-8').write(out)
print('%s written: %d bytes; %d short tables; opens on: "%s"' % (os.path.basename(out_path), len(out.encode()), first['n'], first['say']))
