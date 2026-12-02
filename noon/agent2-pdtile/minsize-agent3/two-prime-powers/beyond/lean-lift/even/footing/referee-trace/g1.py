"""g1.py: counts in the coordinator's given.json and given2.json (texts, stretches, lists, edges, joined sentences by text)."""
import json
for f in ('given.json', 'given2.json'):
    d = json.load(open('/home/agent3/lean/lift-check/even/footing/' + f, encoding='utf-8'))
    T = d['texts']; print(f, ': texts', len(T), '; italic stretches', sum(x['given_stretches'] for x in T), '; lists or list lines', sum(x['given_lists'] for x in T), '; together', sum(x['given_stretches'] + x['given_lists'] for x in T), '; edges', len(d['edges']), '; joined sentences', len(d['joined']))
    by = {}
    for j in d['joined']: by[j['text']] = by.get(j['text'], 0) + 1
    print('   texts with such sentences:', sorted(by.items()))
    roles = {x['role'] for x in T}; print('   edges among the texts read:', sum(1 for e in d['edges'] if e['to'] in roles))
