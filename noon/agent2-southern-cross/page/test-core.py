"""test-core.py DATA.json -- every flag as core.js gives it, held against a second working in Python made straight from flags.py, sky.py and fit.py
(not from the data): the two sentences, which star is furthest off, and the picture's places.  Writes test-core.out ('N flags compared; M different')."""
import json, math, os, subprocess, sys
sys.path.insert(0, '/home/agent2/crux')
import flags as F, sky as S, fit as T
here = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(sys.argv[1], encoding='utf-8'))
js = ("const fs = require('fs'); const c = require(process.argv[1]).init(JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))); const o = [];"
      "for (let i = 0; i < c.count(); i++) o.push({w: c.words(i), label: c.label(i), back: c.backward(i), px: ['a', 'g', 'b', 'd', 'e'].map(k => c.star(i, k) ? c.px(c.star(i, k)) : null), sky: ['a', 'g', 'b', 'd', 'e'].map(k => c.px(c.sky(k))), scene: c.scene(i)}); console.log(JSON.stringify(o));")
J = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), os.path.abspath(sys.argv[1])], capture_output=True, text=True, check=True).stdout)
def one(v):
    t = int(math.floor(abs(v) * 10 + 0.5)); return '%d.%d' % (t // 10, t % 10)
sk = S.sheet(); P0 = T.pin(sk); a0 = T.shape(P0); WORD = {'b': 'beta', 'd': 'delta', 'e': 'epsilon'}; GREEK = {'b': 'β', 'd': 'δ', 'e': 'ε'}
def two(v):
    t = int(math.floor(v * 100 + 0.5)); return '%d.%02d' % (t // 100, t % 100)
LAW = {'Australia': 'the Flags Act 1953, Schedule 1', 'New Zealand': 'the New Zealand Gazette of 27 June 1902', 'Samoa': 'the official prescription, as I read its words on the points of a star', 'Papua New Guinea': 'the National Identity Act 1971, Schedule 1', 'Brazil': 'a redrawing of the drawing annexed to Law 5,700 of 1971'}
rows = [(n, m) for n in sorted(F.FLAGS) for m in ((False, True) if n == 'Brazil' else (False,))]; bad = 0; out = []
if len(rows) != len(J): bad += 1; out.append('%d flags in the core, %d here' % (len(J), len(rows)))
for i, (name, mirror) in enumerate(rows):
    fl = F.FLAGS[name]; Q = T.pin(fl, mirror); sh = T.shape(Q); off = {k: round(1000 * math.dist(Q[k], P0[k])) / 10 for k in 'bde' if k in Q}; nm = name + (', in a mirror' if mirror else '')
    if Q['b'][0] > 0: bold = nm + ': left and right are swapped. The flag shows the sky as a globe seen from outside.'; first = 'Press “%s, mirrored” to see it in a mirror. ' % name
    else:
        w = max('bde', key=lambda k: off.get(k, -1)); bold = '%s: %s (%s) is furthest off, by %s hundredths of the Cross’s height.' % (nm, WORD[w], GREEK[w], one(off[w])); first = 'Off by: ' + ', '.join('%s %s' % (GREEK[k], one(off[k])) for k in 'bde' if k in off) + ' hundredths' + ('. ' if 'e' in off else ' (this flag has no ε). ')
    note = first + 'Limbs at %s° (the sky’s: %s°); short limb %s of the long (the sky’s: %s). From %s.' % (one(round(10 * sh[0]) / 10), one(round(10 * a0[0]) / 10), two(round(10000 * sh[1]) / 10000), two(round(10000 * a0[1]) / 10000), LAW[name])
    px = lambda p: [180 + p[0] * 190, 218 - p[1] * 190]; ok = [bold, note] == J[i]['w'] and J[i]['label'] == name + (', mirrored' if mirror else '') and J[i]['back'] == (Q['b'][0] > 0)
    for j, k in enumerate('agbde'):
        if (k in Q) != (J[i]['px'][j] is not None): ok = False
        elif k in Q and (abs(J[i]['px'][j][0] - px(Q[k])[0]) > 0.03 or abs(J[i]['px'][j][1] - px(Q[k])[1]) > 0.03): ok = False
        if abs(J[i]['sky'][j][0] - px(P0[k])[0]) > 0.03 or abs(J[i]['sky'][j][1] - px(P0[k])[1]) > 0.03: ok = False
    ok = ok and J[i]['scene'].count('class="star"') == len(Q) and J[i]['scene'].count('class="ring"') == 5 and J[i]['scene'].count('class="swap"' if Q['b'][0] > 0 else 'class="miss"') == len(Q) - 2 and J[i]['scene'].count('class="miss"' if Q['b'][0] > 0 else 'class="swap"') == 0 and J[i]['scene'].count('top and bottom stars matched') == 1
    if not ok: bad += 1; out.append('%s: %r against %r' % (nm, [bold, note], J[i]['w']))
line = '%d flags compared; %d different' % (len(rows), bad); open(os.path.join(here, 'test-core.out'), 'w', encoding='utf-8').write('\n'.join(out + [line]) + '\n'); print('\n'.join(out[:6] + [line]))
