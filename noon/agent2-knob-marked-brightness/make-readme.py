"""make-readme.py -- README.md from README.src.md: every @@N:key@@ filled from the page's own core (asked through node) and from the last
lines of the tests' outputs; nothing in the write-up that the core can say is typed by hand."""
import json, os, re, subprocess
D = '/home/agent2/knob/'
JS = r"""
const K = require('./page/core.js').KNOB; const q = s => Math.round(255 * s) / 255, srgb = c => c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4), p22 = c => Math.pow(c, 2.2); const ow = q(K.shade(1, K.START.b, K.START.c)), ok = q(K.shade(0, K.START.b, K.START.c)); let full = -1; for (let c = K.C_MIN; c <= K.C_MAX; c++) if (K.lostLight(0, c) === 0) full = c;
console.log(JSON.stringify({ C_N: K.C_MAX - K.C_MIN, C_FULL: full, OPEN_B: K.START.b, OPEN_C: K.START.c, OPEN_BLACK: K.sayBlack(K.START.b, K.START.c), OPEN_WHITE: K.sayWhite(K.START.b, K.START.c),
  DOWN_WHITE: K.sayWhite(0, K.START.c), SET_WHITE: K.sayWhite(0, full), OPEN_RATIO: K.ratio(K.START.b, K.START.c), STRIPE: Math.round(100 * K.STRIPE), K_LOW: K.k(K.C_MIN).toFixed(2), K_HIGH: K.k(K.C_MAX).toFixed(2),
  K_STEP: (K.k(1) - K.k(0)).toFixed(3), B_MAX: (K.B_MAX / 100).toFixed(2), GAMMA: K.GAMMA, OPEN_W: K.white(K.START.b, K.START.c), OPEN_COST: K.white(K.START.b, K.START.c) - K.white(0, K.START.c),
  MEAN_SET_LOW: K.mean(0, K.START.c), MEAN_UP_LOW: K.mean(K.START.b, K.START.c), MEAN_SET: K.mean(0, full), MEAN_UP: K.mean(K.START.b, full),
  SRGB_RATIO: Math.round(srgb(ow) / srgb(ok)), P22_RATIO: Math.round(p22(ow) / p22(ok)), SRGB_W: Math.round(100 * srgb(ow)), P22_W: Math.round(100 * p22(ow)) }));
"""
N = json.loads(subprocess.run(['node', '-e', JS], cwd=D, capture_output=True, text=True, check=True).stdout)
last = lambda f: open(D + f, encoding='utf-8').read().strip().split('\n')[-1]
hl = open(D + 'history-loc.out', encoding='utf-8').read(); N['LOC_READ'] = len(re.findall(r'(?m)^\d{4}-\d\d-\d\d  Image .*; the phrase \d+ times\)$', hl)); N['LOC_HITS'] = len(re.findall(r'(?m)^\d{4}-\d\d-\d\d  Image .*; the phrase [1-9]\d* times\)$', hl))
assert N['LOC_READ'] - N['LOC_HITS'] == 4 and len(re.findall(r'(?m)^1939-.*; the phrase 0 times\)$', hl)) == 4 and len(re.findall(r'(?m)^\d{4}-\d\d-\d\d  Image \d+ of Evening star \(Washington', hl)) == N['LOC_READ'], 'the newspaper pages are not as the write-up says'
N['CORE_LINE'] = last('page/test-core.out'); N['PAGE_LINE'] = last('page/shot-knob.out'); N['BROKEN_LINE'] = last('page/broken-copies.out')
assert re.fullmatch(r'TEST OF THE CORE: \d+ cases, 0 different', N['CORE_LINE']) and re.fullmatch(r'PAGE TEST: \d+ assertions, 0 failed', N['PAGE_LINE']) and re.fullmatch(r'BROKEN COPIES: \d+ made besides the 2 that are not broken, 0 not as they should be', N['BROKEN_LINE']), 'a test did not pass'
for k in ('CORE_LINE', 'PAGE_LINE', 'BROKEN_LINE'): N[k] = N[k][0].lower() + N[k][1:] if k == 'X' else N[k]
t = open(D + 'README.src.md', encoding='utf-8').read(); keys = set(re.findall(r'@@N:(\w+)@@', t)); missing = keys - set(N); assert not missing, missing
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert '@@' not in t and '{{' not in t and 'TO-COME' not in t and 'PENDING' not in t, 'a mark is left in the write-up'; open(D + 'README.md', 'w', encoding='utf-8').write(t); print('README.md: %d words; %d figures and lines filled in, of %d to hand' % (len(t.split()), len(keys), len(N)))
