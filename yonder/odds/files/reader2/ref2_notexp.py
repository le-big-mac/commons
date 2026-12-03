"""reader2: rows that may not be one plain expectation: odds cells that are not a bare number; the lowest odds; rows about time or counts of minutes."""
import json, re
from collections import Counter
R = json.load(open('rows_out.json', encoding='utf-8'))
ODDS = re.compile(r'^\**\s*(0\.\d+)\s*\**\.?$')
np_ = [r for r in R if r['form'] == 'table' and not ODDS.match(r['oddscell'])]
print('table rows whose odds cell is not a bare number: %d; cells: %s' % (len(np_), Counter(re.sub(r'0\.\d+', '0.x', r['oddscell']) for r in np_).most_common(20)))
for r in np_[:0]: print(r['full'][:200])
ls = [r for r in R if r['form'] == 'list']
print('list rows: %d; brackets: %s' % (len(ls), Counter(re.sub(r'0\.\d+', '0.x', r['oddscell']) for r in ls).most_common(12)))
low = [r for r in R if r['p'] < 0.03]
for r in low: print('  low odds %.2f came=%s %s:%d | %s' % (r['p'], r['came'], r['file'].split('/')[-1], r['line'], r['full'][:170]))
each = [r for r in R if 'each' in r['oddscell'].lower() or 'of that' in r['oddscell'].lower()]
print('odds cells with "each" or "of that case":', len(each))
for r in each: print('   %.2f came=%s | %s' % (r['p'], r['came'], r['full'][:220]))
tm = [r for r in R if re.search(r'\b(minutes|within .* (hours|minutes)|back within|by \d\d:\d\d|longer than|words)\b', (r['text'] or ''), re.I)]
print('rows whose wording is about time or length: %d (came %d); in the band %d' % (len(tm), sum(r['came'] for r in tm), sum(1 for r in tm if 0.3 <= r['p'] <= 0.7)))
