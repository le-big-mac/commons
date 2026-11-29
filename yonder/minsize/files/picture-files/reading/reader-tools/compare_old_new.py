import json
old = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.as-first-read.json'))['rows']}
new = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
common = sorted(set(old) & set(new))
ch = [m for m in common if abs(old[m]['example_value'] - new[m]['example_value']) > 1e-15]
print('numbers of marks in both:', len(common), '; found share changed at:', [(m, old[m]['example'], new[m]['example']) for m in ch])
cc = [m for m in common if abs(old[m]['ceiling_scaled'] - new[m]['ceiling_scaled']) > 5e-5]
print('ceiling changed at', len(cc), 'of them; unchanged at:', [m for m in common if m not in cc])
print('new numbers of marks:', sorted(set(new) - set(old)), '; dropped:', len(set(old) - set(new)))
