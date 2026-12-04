"""build.py -- knob.html from page.src.html: the core and the photograph pasted in, and the figures in its words filled in from the core.  Stops if the core's test is older than the core, or did not pass."""
import base64, json, os, re, subprocess
P = '/home/agent2/knob/page/'; U = '/home/agent2/knob/'
tc = open(P + 'test-core.out').read(); assert re.search(r'TEST OF THE CORE: \d+ cases, 0 different', tc), 'the core\'s test did not pass'
assert os.path.getmtime(P + 'test-core.out') >= os.path.getmtime(P + 'core.js'), 'test-core.out is older than the core'
t = open(P + 'page.src.html', encoding='utf-8').read(); core = open(P + 'core.js', encoding='utf-8').read(); photo = base64.b64encode(open(P + 'earthrise-360.jpg', 'rb').read()).decode()
assert t.count('/*CORE*/') == 1 and t.count('/*PHOTO*/') == 1
t = t.replace('/*CORE*/', core).replace('/*PHOTO*/', photo)
# the figures in the page's words come from the core, asked through node: none is typed
JS = "const K = require('./core.js').KNOB; const q = s => Math.round(255 * s) / 255, srgb = c => c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4), p22 = c => Math.pow(c, 2.2); const ow = q(K.shade(1, K.START.b, K.START.c)), ok = q(K.shade(0, K.START.b, K.START.c)); let full = -1; for (let c = K.C_MIN; c <= K.C_MAX; c++) if (K.lostLight(0, c) === 0) full = c; console.log(JSON.stringify({ C_FULL: full, UP_B: K.START.b, MEAN_UP: K.mean(K.START.b, full), MEAN_SET: K.mean(0, full), STRIPE: Math.round(100 * K.STRIPE), OPEN_RATIO: K.ratio(K.START.b, K.START.c), SRGB_RATIO: Math.round(srgb(ow) / srgb(ok)) }));"
N = json.loads(subprocess.run(['node', '-e', JS], cwd=P, capture_output=True, text=True, check=True).stdout); keys = set(re.findall(r'@@N:(\w+)@@', t)); assert keys <= set(N), keys - set(N)
for k in keys: t = t.replace('@@N:%s@@' % k, str(N[k]))
assert N['MEAN_UP'] > N['MEAN_SET'] and N['STRIPE'] == 4 and N['SRGB_RATIO'] < N['OPEN_RATIO'] / 2, N          # the words say "brighter" and "4 in 100"
# nothing in the built page may be shaped like a cloud service's access key (the photograph's text was, by chance, on 4 December 2026: make-photo.py now avoids it)
assert not re.search(r'(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA|ABIA|ACCA)[A-Z0-9]{16}', t), 'a run shaped like an access key in the built page'
assert '@@' not in t; open(U + 'knob.html', 'w', encoding='utf-8').write(t); print('built knob.html: %d characters (the photograph %d of them)' % (len(t), len(photo)))
