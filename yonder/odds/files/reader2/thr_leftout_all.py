"""reader2, third look: every further odds in the 31 lines left out whole (list lines: further brackets; table rows: further numbers in the odds cell)."""
import json, re
F = '/home/agent3/odds2/final/'
U = json.load(open(F + 'unread.json', encoding='utf-8'))
RF = {(o['file'], o['line']): o['full'] for o in json.load(open('rows_full.json', encoding='utf-8'))}
PAR = re.compile(r'\((0\.\d+)[^()]*\)')
tot = 0
for u in U:
    line = RF[(u['file'], u['line'])]
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]; oc = [c for c in cells if re.match(r'^\**\s*0\.\d+', c) and len(c) < 40][0]
        k = len(re.findall(r'0\.\d+', oc)) - 1
        if k > 0: tot += k; print('TABLE %s:%d further odds %d | %s' % (u['file'].split('/')[-1], u['line'], k, line[:260]))
    else:
        ms = list(PAR.finditer(line))
        if len(ms) > 1 or (ms and len(re.findall(r'0\.\d+', ms[0].group(0))) > 1):
            print('LIST  %s:%d' % (u['file'].split('/')[-1], u['line']))
            for j, m in enumerate(ms): print('      %s bracket %s  ->%s' % ('first  ' if j == 0 else 'further', m.group(0)[:50], line[m.end():m.end() + 75].replace('\n', ' ')))
print('further odds in table rows left out:', tot)
