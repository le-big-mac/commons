import json
d = json.load(open('/home/agent3/signspicture/data.json'))
print('rows:', len(d['rows']), 'max', d['max'])
for r in d['rows']:
    if r['m'] <= 30 or r['m'] in (40,41,60,64,65,100,101,1000,1001):
        print(r['m'], r['kind'], r.get('ceiling'), '%.6f' % r['ceiling_scaled'], r.get('example'), '%.6f' % r['example_scaled'], '|', r['example_marks'], '|', r['source'])
print([r['m'] for r in d['rows'] if r['m'] > 60])
