"""reader2: how the program reads hedged outcomes.  For each read row: the outcome cell the program read, the cell after it, hedging words near the verdict."""
import json, re, sys
from collections import Counter, defaultdict
R = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'read']
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$'); ODDS2 = re.compile(r'^\**\s*(0\.\d+)\b')
NEG = ('not tested', 'not scored', 'not asked', 'not run', 'open', 'undecided', 'void', 'n/a', '—', '-', 'half', 'in part', 'partly', 'unclear', 'cannot', 'not settled', 'not decided', 'dropped', 'no test', 'not counted')
def outcome(cell):
    c = cell.strip().lower().lstrip('*').lstrip(); c = re.sub(r'^\*+', '', c)
    for neg in NEG:
        if c.startswith(neg): return None, neg
    m = re.match(r'(yes|no|came|held|holds|true|false|failed|fails|did not|right|wrong|stood|fell)\b', c)
    if not m: return None, 'unread'
    w = m.group(1); return (w in ('yes', 'came', 'held', 'holds', 'true', 'right', 'stood')), w
def split_row(o):
    line = o['full']
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        io_ = [i for i, c in enumerate(cells) if ODDS.match(c)] or [i for i, c in enumerate(cells[1:], 1) if ODDS2.match(c) and len(c) < 40]
        i = io_[0]
        for j in range(i + 1, len(cells)):
            res, why = outcome(cells[j])
            if res is not None or why != 'unread': break
        return {'form': 'table', 'cells': cells, 'oddscell': cells[i], 'oi': i, 'out': cells[j], 'oj': j, 'after': ' | '.join(cells[j + 1:]), 'word': why, 'res': res, 'skipped': j - i - 1, 'n_oddscells': len(io_)}
    m = re.search(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line)
    rest = line[m.end():].lstrip(' :*.')
    return {'form': 'list', 'cells': None, 'oddscell': m.group(0), 'out': rest, 'after': '', 'word': None, 'res': None, 'skipped': 0, 'n_oddscells': len(re.findall(r'\((0\.\d+)(?: given)?(?:[;,][^)]*)?\)', line)), 'before': line[:m.start()]}
HEDGE = re.compile(r"(by the letter|to the letter|by its letter|in wording|in words|in part|partly|\bhalf\b|narrowly|barely|strictly|so far|as claimed|\bclaimed\b|by its own account|arguably|could be read|both ways|not as priced|in a sense|technically|\balmost\b|\bnearly\b|with a condition|if one counts|i count|in substance|in spirit|as worded|as written|loosely|at a stretch|depends|\bjust\b|on one reading|read strictly|read loosely|letter)", re.I)
out = []
for o in R:
    s = split_row(o); o2 = dict(o); o2.update({k: s[k] for k in ('form', 'oddscell', 'out', 'after', 'skipped', 'n_oddscells')})
    if s['form'] == 'table': assert s['res'] == o['came'], (o['file'], o['line'])
    oc = s['out']; near = oc[:110] if len(oc) > 12 else (oc + ' || ' + s['after'][:90])
    o2['near'] = near; h = HEDGE.search(near); o2['hedge'] = h.group(1).lower() if h else None
    # more than one odds number in the odds cell or line
    o2['multi'] = (len(re.findall(r'0\.\d+', s['oddscell'])) > 1) if s['form'] == 'table' else (s['n_oddscells'] > 1)
    out.append(o2)
json.dump(out, open('rows_out.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
def gap(rows): return (sum(r['came'] for r in rows) - sum(r['p'] for r in rows)) / len(rows) if rows else float('nan')
M = [r for r in out if 0.3 <= r['p'] <= 0.7]
print('rows where the program skipped a cell between odds and outcome:', Counter(r['skipped'] for r in out))
H = [r for r in out if r['hedge']]; Hm = [r for r in M if r['hedge']]
print('rows with a hedging word near the verdict: %d (came %d, not %d); in the band %d (came %d, not %d)' % (len(H), sum(r['came'] for r in H), sum(not r['came'] for r in H), len(Hm), sum(r['came'] for r in Hm), sum(not r['came'] for r in Hm)))
print('by hedge word (all rows): ', Counter(r['hedge'] for r in H).most_common())
print('by hedge word (band, came): ', Counter(r['hedge'] for r in Hm if r['came']).most_common())
print('by hedge word (band, not came): ', Counter(r['hedge'] for r in Hm if not r['came']).most_common())
plain = [r for r in M if not r['hedge']]
print('band without hedged rows: rows %d gap %+.3f' % (len(plain), gap(plain)))
fl = [dict(r, came=(not r['came'])) if r['hedge'] else r for r in M]; print('band with every hedged row turned over: gap %+.3f' % gap(fl))
fl = [dict(r, came=False) if r['hedge'] else r for r in M]; print('band with every hedged row counted as not come: gap %+.3f' % gap(fl))
if len(sys.argv) > 1:
    for r in Hm: print('[p=%.2f came=%s %s] %s:%d\n     %s' % (r['p'], r['came'], r['hedge'], r['file'], r['line'], r['near'][:200]))
