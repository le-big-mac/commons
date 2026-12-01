"""build.py -- make twain.html from page.src.html: the core pasted in, the first picture and words made by the core itself (so the page
shows them before any script runs), the chart pasted in, and the few figures that programs print taken from their outputs."""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); up = os.path.dirname(here)
def rd(n, base=here): return open(os.path.join(base, n), encoding='utf-8').read()
def must(c, what):
    if not c: sys.exit('build stopped: ' + what)
L0, N0 = 973, 0
js = "const c = require(process.argv[1]); const L = Number(process.argv[2]), n = Number(process.argv[3]); const w = c.words(L, n); console.log(JSON.stringify({scene: c.picture(L, n), say: w[0], note: w[1], view: c.VIEW, nmax: c.NMAX}));"
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), str(L0), str(N0)], capture_output=True, text=True, check=True).stdout)
tc = rd('test-core.out'); m = re.search(r'(\d+) settings compared; (\d+) different', tc); must(m and m.group(2) == '0' and m.group(1) == '1522', 'test-core.out')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= os.path.getmtime(os.path.join(here, 'core.js')), 'test-core.out is older than the core')
must('at 742 years New Orleans is 47¼ miles past Cairo' in tc and 'at 742 years 1¾ miles are left' in tc and 'after 706 years 2¼ miles, after 707 ⅞ of a mile' in tc, 'test-core.out: the three facts of the page')
ro = rd('racing.out', up); v = re.findall(r'= (\d+\.\d+) miles an hour; he says', ro); must(len(v) == 3, 'racing.out')
vb = re.search(r"makes her speed (\d+\.\d+) miles an hour", ro); must(vb, 'racing.out: the footnote')
sc = rd('score1.md', up); h = re.search(r'(\d+) of 14 held', sc); must(h, 'score1.md')
rep = {'CORE': rd('core.js'), 'L0': str(L0), 'N0': str(N0), 'NMAX': str(first['nmax']), 'VW': str(first['view'][0]), 'VH': str(first['view'][1]),
       'SCENE0': first['scene'], 'SAY0': first['say'], 'NOTE0': first['note'], 'RIVERSVG': rd('river.svg').strip(),
       'V1': '%.2f' % float(v[0]), 'V2': '%.2f' % float(v[1]), 'V3': '%.2f' % float(v[2]), 'V2B': '%.2f' % float(vb.group(1)),
       'TODAY': '858.8', 'HELD': h.group(1)}
must(abs(953.8 - 95.0 - 858.8) < 1e-9, 'today')
out = rd('page.src.html')
for k, val in rep.items():
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k); out = out.replace('@@%s@@' % k, val)
left = re.findall(r'@@[A-Z0-9]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
must('@' not in re.sub(r'@media', '', out), 'an @ in the page')
open(os.path.join(up, 'twain.html'), 'w', encoding='utf-8').write(out)                 # the page stands beside the write-up
print('twain.html written: %d bytes; opens at %d miles, %d years: "%s"' % (len(out.encode()), L0, N0, first['say']))
