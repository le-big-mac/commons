"""Make weave.html from page.src.html: the core pasted in, the first picture drawn by the core itself (so that the page shows it
before any script runs), every number in the words taken from the checks' outputs.
Usage: build.py"""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(cond, what):
    if not cond: sys.exit('build stopped: ' + what)
core = rd('core.js'); src = rd('page.src.html'); ROOM = json.loads(rd('rooms.json'))
START = {'disguise': 1, 'double': 1, 'plain': 0, 'twill': 0, 'satin': 0, 'three': 1, 'loose': 0}
js = r"""
const W = require(process.argv[1]); const START = JSON.parse(process.argv[2]);
const P = W.preset('disguise');
const opts = Object.keys(W.PRESETS).map(k => '<option value="' + k + '">' + W.PRESETS[k].name + '</option>').join('');
console.log(JSON.stringify({draw: W.draw(P, {mark: START.disguise, mode: 'flat'}), opts: opts, keys: Object.keys(W.PRESETS),
  flat: W.flatWords(P), lift: W.liftWords(P, START.disguise, true), press: W.liftWords(P, START.disguise, false), verdict: W.verdict(P)}));
"""
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), json.dumps(START)], capture_output=True, text=True, check=True).stdout)
must(sorted(first['keys']) == sorted(START), 'a pattern without a starting thread')
# the page's first paragraph rests on these three sentences of the core
must(first['lift'] == 'Lifted, it takes all 15 other threads.' and first['press'] == 'Pressed down, it takes 7 of the other 15 threads.' and first['verdict'] == 'It falls apart: two cloths.', 'the first pattern does not do what the page says: %s' % first)
must(rd('core.js').count("'#####.#.', '#.....#.', '#.#####.', '#.#.....', '#.#.####', '..#.#...', '###.#.##', '....#.#.'") == 1 and ''.join(l for l in rd('read-figure.out').splitlines()[1:9]) == '#####.#.#.....#.#.#####.#.#.....#.#.####..#.#...###.#.##....#.#.', 'the page\'s first pattern is not the pattern read from the note\'s figure')
co = rd('count.out'); tc = rd('test-core.out'); ge = rd('griswold-example.out')
must('0 sizes differ' in co, 'count.out')
m = re.search(r'(\d+) patterns compared; 0 different', tc); must(m and 'instead of opposite things: 0' in tc and 'the same' in tc and 'NOT AS' not in tc, 'test-core.out'); npat = int(m.group(1))
must('{:,}'.format(npat) in src, 'the page names another number of patterns than test-core.out (%d)' % npat)
rows = {}
for line in co.splitlines():
    mm = re.match(r'\s+n =\s*(\d+): (\d+) of 2\^(\d+)\s+\(([0-9.]+) of all\)', line)
    if mm: rows[int(mm.group(1))] = (int(mm.group(2)), int(mm.group(3)), float(mm.group(4)))
must(set(range(1, 13)) <= set(rows), 'count.out: rows 1 to 12')
must(rows[3][0] == 102 and rows[4][0] == 22730 and round(rows[5][2] * 100) == 52 and round(rows[8][2] * 100) == 88, 'the counts named in the page\'s words are not count.out\'s')
def share(f): return ('%.1f in 100' % (100 * f)) if f < 0.995 else ('%.2f in 100' % (100 * f))
countrows = '\n'.join('<tr><td>%d</td><td>%s</td><td>%s</td></tr>' % (n, '{:,}'.format(rows[n][0]), share(rows[n][2])) for n in range(2, 13))
mg = re.search(r'(\d+) of (\d+) starting threads give the wrong verdict', ge); must(mg and 'read from the picture' in rd('griswold-example.py') and rd('read-figure.out').count('#') == 32, 'griswold-example.out or the reading of the figure')
ht = rd('half-test.out'); m4 = re.search(r'4 by 4: 65536 patterns, (\d+) fall apart; lifting alone is wrong from some thread on (\d+) of them', ht); n4 = re.search(r'with no row or column of one colour: 22874 patterns, of which (\d+) fall apart; on (\d+) of those', ht)
must(m4 and n4 and n4.group(1) == n4.group(2) == '144' and 'with no row or column of one colour: 102 patterns, of which 0 fall apart' in ht, 'half-test.out')
must(os.path.exists(os.path.join(here, 'referee-report.md')), 'the referee\'s report is missing')
rep = {'CORE': core, 'DRAW0': first['draw'], 'SAY0': first['flat'], 'OPTIONS': first['opts'], 'START': json.dumps(START),
       'H4': '{:,}'.format(rows[4][0]), 'T4': '{:,}'.format(2 ** 16), 'S8': str(round(rows[8][2] * 100)), 'COUNTROWS': countrows,
       'GWRONG': mg.group(1), 'GALL': mg.group(2), 'A4': '{:,}'.format(int(m4.group(1))), 'W4': '{:,}'.format(int(m4.group(2))), 'N4': n4.group(1), 'PICMAX': ROOM['pic'], 'SAYROOM': ROOM['say'], 'TRUTHROOM': ROOM['truth']}
out = src
for k, v in rep.items():
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, v)
left = re.findall(r'@@[A-Z0-9]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
open(os.path.join(here, 'weave.html'), 'w', encoding='utf-8').write(out)
print('weave.html written: %d bytes; %d patterns in the menu' % (len(out.encode()), len(first['keys'])))
