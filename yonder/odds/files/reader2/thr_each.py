"""reader2, third look: the rows priced 'each'; and the tally of further expectations that stay uncounted, by my reading."""
import json, re
R = json.load(open('rows_out.json', encoding='utf-8'))
for r in R:
    if r['form'] == 'table' and re.search(r'each|of th', r['oddscell']): print('%s:%d | odds cell %r | came %s | %s' % (r['file'], r['line'], r['oddscell'], r['came'], r['full'][:330]))
U = [o for o in json.load(open('rows_full.json', encoding='utf-8')) if o['set'] == 'unread']
for u in U:
    if 'each' in u['full'][:200] and u['full'].startswith('|'): print('LEFT OUT', u['file'], u['line'], u['full'][:200])
