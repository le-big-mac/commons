"""recount.py REPORT.md -- the checker's recount (Part One of its reply: eight lines "S b c WHITE RATIO LOSTDARK LOSTLIGHT", reckoned by its own
arithmetic from the definitions in the brief, without the page's core) held against what the page's core gives at the same settings."""
import json, re, subprocess, sys
D = '/home/agent2/knob/'; t = open(sys.argv[1], encoding='utf-8').read()
lines = re.findall(r'(?m)^\s*`?S\s+(-?\d+)\s+(\d+)\s+(\d+)\s+(none|\d+)\s+(\d+)\s+(\d+)`?\s*$', t)
JS = "const K = require('./page/core.js').KNOB; const out = {}; for (const [b, c] of %s) { const r = K.ratio(b, c); out[b + ',' + c] = [K.white(b, c), r === Infinity ? 'none' : r, K.lostDark(b, c), K.lostLight(b, c)]; } console.log(JSON.stringify(out));" % json.dumps([[int(a), int(b)] for a, b, *_ in lines])
core = json.loads(subprocess.run(['node', '-e', JS], cwd=D, capture_output=True, text=True, check=True).stdout); same = 0
for b, c, w, r, ld, ll in lines:
    mine = core[b + ',' + c]; theirs = [int(w), r if r == 'none' else int(r), int(ld), int(ll)]; ok = mine == theirs; same += ok
    print('Brightness %3s, Contrast %2s: the checker %-22s the core %-22s %s' % (b, c, theirs, mine, 'the same' if ok else 'DIFFERENT'))
print('RECOUNT: %d settings in the checker\'s reply, %d the same as the page\'s core in all four figures' % (len(lines), same))
