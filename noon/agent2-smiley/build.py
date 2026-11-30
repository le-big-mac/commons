"""Make smiley.html from page.src.html: the core pasted in, the first picture drawn by the core itself (so the
page shows it before any script runs), every number in the words taken from the checks' outputs.
Usage: build.py"""
import json, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
S = json.loads(rd('settings.json'))
core = rd('core.js')
src = rd('page.src.html')

# the first picture, by the core
js = r"""
const core = require(process.argv[1]); const S = JSON.parse(process.argv[2]);
const P = {F: S.F, c: Number(S.c0), m: Number(S.m0), a: S.a, b: S.b};
const h = Number(S.h.start), s = Number(S.s.start), r = core.meet(P, h, s);
const rd = v => Math.round(v * 1000) / 1000;
const dots = r.cross.map(x => '<circle cx="' + rd(x) + '" cy="' + rd(h + s * x) + '" r="0.3"/>').concat(r.touch.map(x => '<circle cx="' + rd(x) + '" cy="' + rd(h + s * x) + '" r="0.3" class="touch"/>')).join('');
console.log(JSON.stringify({eq: core.equation(P), eqhtml: core.equationParts(P).map(t => '<span>' + t + '</span>').join(' '), d: core.path(core.loops(P, S.L, S.n)), dots: dots, say: core.sentence(r.cross.length, r.touch.length), y1: h - 9 * s, y2: h + 9 * s}));
"""
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), json.dumps(S)], capture_output=True, text=True, check=True).stdout)

# the numbers in the words, from the checks' outputs; each output must say that its check passed
def must(cond, what):
    if not cond:
        sys.exit('build stopped: ' + what)
va = rd('verify.all.out'); m = re.search(r'(\d+) faces, (\d+) not shown to be a smiley', va)
must(m and m.group(2) == '0', 'verify.all.out does not say that every face is a smiley')
nfaces = int(m.group(1)); must(nfaces == len(S['m']) * len(S['c']), 'verify.all.out is not of these settings')
v1 = rd('verify.out'); must('RESULT: the solutions are exactly four loops' in v1, 'verify.out')
ncrit = int(re.search(r'points where both slopes of Q vanish: (\d+)', v1).group(1))
tc = rd('test-core.out'); m = re.search(r'(\d+) states of (\d+) faces compared; (\d+) different', tc)
must(m and m.group(3) == '0' and int(m.group(2)) == nfaces, 'test-core.out')
nstates = int(m.group(1))
def count(r): return round((float(r['max']) - float(r['min'])) / float(r['step'])) + 1
must(nstates == nfaces * count(S['h']) * count(S['s']), 'test-core.out does not cover every setting')
must('the most crossings of any state: 6' in tc, 'test-core.out: the most crossings is not six')
must(re.search(r'%d faces drawn; 0 not four closed loops' % nfaces, rd('loops-test.out')), 'loops-test.out')
must('RESULT: one curve that cannot be split (exact); a smiley by sampling' in rd('unsplit.out'), 'unsplit.out')
must('Q < 0 all round it' in rd('faces.out'), 'faces.out')
must('three small loops' in rd('clover.note.txt') and rd('clover.out').count('5 pieces') == 2, 'clover.out')
must('the grid\'s step is 0.0125' in rd('moat.scan.out'), 'moat.scan.out is not the mended search\'s')
must('the dots: as it should be' in rd('faces.out'), 'faces.out: the dots')
must(os.path.exists(os.path.join(here, 'referee-report.md')) and os.path.exists(os.path.join(here, 'searches.md')), 'the report or the record of searches is missing')
rows = []
for line in rd('moat.scan.out').splitlines():
    p = line.split()
    if len(p) == 5 and re.fullmatch(r'0\.\d\d', p[0]):
        rows.append('<tr><td>%s</td>%s</tr>' % (p[0], ''.join('<td class="n">%s</td>' % ('under 0.013' if float(v) < 0.013 else v) for v in p[1:])))
must(len(rows) == 6, 'moat.scan.out: six rows expected')
WORD = {7: 'seven'}
# rooms kept so that nothing below a changing line moves: measured by measure-rooms.js at every width and state
ROOM = json.loads(rd('rooms.json'))
def fmt(n): return '{:,}'.format(n)
rep = {
    'CORE': core, 'SETTINGS': json.dumps(S), 'EQ0HTML': first['eqhtml'], 'D0': first['d'], 'DOTS0': first['dots'], 'SAY0': first['say'],
    'LY1': str(first['y1']), 'LY2': str(first['y2']),
    'HMIN': S['h']['min'], 'HMAX': S['h']['max'], 'HSTEP': S['h']['step'], 'H0': S['h']['start'],
    'SMIN': S['s']['min'], 'SMAX': S['s']['max'], 'SSTEP': S['s']['step'], 'S0': S['s']['start'],
    'MMIN': S['m'][0], 'MMAX': S['m'][-1], 'MSTEP': str(float(S['m'][1]) - float(S['m'][0])), 'M0': S['m0'],
    'CMIN': S['c'][0], 'CMAX': S['c'][-1], 'CSTEP': str(float(S['c'][1]) - float(S['c'][0])), 'C0': S['c0'],
    'NFACES': str(nfaces), 'NCRIT': WORD[ncrit], 'NSTATES': fmt(nstates), 'MOATROWS': '\n'.join(rows),
    'EQROOM': ROOM['eq'], 'SAYROOM': ROOM['say'], 'PICMAX': ROOM['pic'],
}
out = src
for k, v in rep.items():
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k)
    out = out.replace('@@%s@@' % k, v)
left = re.findall(r'@@[A-Z0-9]+@@', out)
must(not left, 'left unfilled: %s' % left[:5])
open(os.path.join(here, 'smiley.html'), 'w', encoding='utf-8').write(out)
print('smiley.html written: %d bytes; first picture %d characters; %d faces, %d settings, %d points of level slopes' % (len(out.encode()), len(first['d']), nfaces, nstates, ncrit))
