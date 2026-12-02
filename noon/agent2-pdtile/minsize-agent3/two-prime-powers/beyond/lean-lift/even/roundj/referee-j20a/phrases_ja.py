# Referee j20a: every short quotation (between curly quotation marks) of the J20 text, held against the files
# that the text names: where does it stand (line breaks taken out)?
import re, sys, os
EV = '/home/agent3/lean/lift-check/even/'
TEXT = EV + 'roundj/j20/result.as-returned.md'
def norm(s):
    return re.sub(r'\s+', ' ', s).strip()
files = {}
for r in ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']:
    files[r] = EV + 'round20/%s/result.final.md' % r
    files[r + '@2nd'] = EV + 'round20/%s/result.as-at-second-look.md' % r
extra = {
    'rep-t20c': EV + 'round20/report-referee-t20c.md',
    'rep-t20b': EV + 'round20/report-referee-t20b.md',
    'T18': EV + 'round19/t18/result.final.md',
    'R10': EV + 'rows18/r10/result.final.md',
    'T16': EV + 'seventeen/t16/result.final.md',
    'T15': EV + 'fifteen/t15/result.final.md',
    'briefJ': EV + 'roundj/brief-j-COMMON.md',
    'brief20b': EV + 'round20/brief-rows20-COMMON.md',
}
files.update(extra)
txt = {}
for k, p in files.items():
    if os.path.exists(p):
        txt[k] = norm(open(p, encoding='utf-8').read())
    else:
        print('MISSING', k, p)
lines = open(TEXT, encoding='utf-8').read().split('\n')
lo, hi = int(sys.argv[1]), int(sys.argv[2])
n = 0; nowhere = 0
for i, l in enumerate(lines, 1):
    if i < lo or i > hi or l.startswith('>'):
        continue
    for m in re.finditer(r'“([^”]*)”', l):
        q = norm(m.group(1))
        n += 1
        where = [k for k in txt if q in txt[k]]
        fin = [k for k in where if '@' not in k]
        snd = [k[:-4] for k in where if k.endswith('@2nd')]
        notsnd = [k for k in fin if k in ('t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064') and k not in snd]
        tag = ''
        if not fin:
            nowhere += 1
            tag = '  <<< IN NONE OF THE FILES SEARCHED'
        print('line %d: “%s”' % (i, q if len(q) < 150 else q[:150] + ' …'))
        print('      in: %s%s%s' % (', '.join(fin) or '-', ('; NOT in the second-look copy of: ' + ', '.join(notsnd)) if notsnd else '', tag))
print('short quotations in lines %d to %d (outside the set blocks): %d; in none of the files searched: %d' % (lo, hi, n, nowhere))
