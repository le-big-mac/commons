"""reader2, second look: every further expectation of the second count, with the place it was read from."""
import json, re, sys
FU = json.load(open('sec_further.json', encoding='utf-8'))
PAR = re.compile(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)')
which = sys.argv[1]
n = 0
for r in FU:
    line = r['full']
    if line.startswith('|') != (which == 'table'): continue
    n += 1
    if which == 'table':
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        oi = [i for i, c in enumerate(cells) if re.match(r'^\**\s*0\.\d+', c) and len(c) < 60][0]
        print('%3d [part %d p=%s %s] %s:%d\n      WORDS: %s\n      ODDS: %s | OUT: %s' % (n, r['part'], r['p'], 'Y' if r['came'] else 'n', r['file'].split('/')[-1], r['line'], cells[oi - 1][:230], cells[oi], ' | '.join(cells[oi + 1:])[:260]))
    else:
        ms = list(PAR.finditer(line)); m = ms[r['part'] - 1]
        print('%3d [part %d p=%s %s] %s:%d\n      ...%s  >>%s<<  %s' % (n, r['part'], r['p'], 'Y' if r['came'] else 'n', r['file'].split('/')[-1], r['line'], line[max(0, m.start() - 130):m.start()], m.group(0), line[m.end():m.end() + 110]))
print('shown', n)
