"""reader2: the 92 rows the program left out: their odds, and what they could do to the gap in the middle."""
import json, re
from collections import Counter
C = '/home/agent3/odds2/cand/'
I = json.load(open(C + 'items.json', encoding='utf-8')); U = json.load(open(C + 'unread.json', encoding='utf-8'))
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
def p_of(u):
    line = u['row']
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
        if io_: return float(re.search(r'(0\.\d+)', cells[io_[0]]).group(1)), ' | '.join(cells[io_[0] + 1:])[:160]
        return None, line
    m = re.search(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line)
    return (float(m.group(1)), line[m.end():][:160]) if m else (None, line)
P = [(p_of(u), u) for u in U]
print('unread rows', len(U), 'odds parsed', sum(1 for (p, o), u in P if p is not None))
band = [((p, o), u) for (p, o), u in P if p is not None and 0.3 <= p <= 0.7]
print('in the band 0.3..0.7: %d; at 0.2 or less: %d; 0.7<p<0.9: %d; at 0.9 or more: %d; 0.2<p<0.3: %d' % (len(band), sum(1 for (p, o), u in P if p is not None and p <= 0.2), sum(1 for (p, o), u in P if p is not None and 0.7 < p < 0.9), sum(1 for (p, o), u in P if p is not None and p >= 0.9), sum(1 for (p, o), u in P if p is not None and 0.2 < p < 0.3)))
print('mean odds of the unread rows: %.3f; of the band ones: %.3f' % (sum(p for (p, o), u in P) / len(P), sum(p for (p, o), u in band) / len(band)))
M = [r for r in I if 0.3 <= r['p'] <= 0.7]
c = sum(r['came'] for r in M); s = sum(r['p'] for r in M); n = len(M); sb = sum(p for (p, o), u in band); nb = len(band)
print('band gap as read: %+.4f; with all %d left-out band rows as NOT come: %+.4f; with all as come: %+.4f' % ((c - s) / n, nb, (c - s - sb) / (n + nb), (c + nb - s - sb) / (n + nb)))
print('by reason:', Counter(u['why'] for u in U))
print('by first words after the odds:')
for (p, o), u in sorted(P, key=lambda t: (t[0][0] is None, t[0][0])): print('  %s  %-10s %s:%d | %s' % (p, u['why'], u['file'].split('/')[-1], u['line'], o[:150].replace('\n', ' ')))
