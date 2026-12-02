import json
d = json.load(open('/home/agent3/lean/lift-check/even/footing/given.json', encoding='utf-8'))
print(d.keys())
for x in d['texts']: print(x['role'], x['path'], x['words'], x['given_stretches'], x['given_lists'], '|', x['title'][:110])
print(len(d['edges']), 'edges')
for e in d['edges']: print(e['from'], '->', e['to'], e['count'], e['statements'][:12])
