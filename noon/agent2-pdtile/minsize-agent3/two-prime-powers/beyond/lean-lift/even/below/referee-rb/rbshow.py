import json
for f in ('rbcount-two-5-19.json', 'rbcount-heavyL-5-17.json', 'rbcount-heavyL-18-21.json', 'rbcount-dsame-23.json', 'rbcount-dsame-21.json', 'rbcount-dsame-22.json'):
    d = json.load(open(f))
    for key, e in sorted(d['stats'].items()):
        if key.startswith('(D2) rule D, delta with the Given numbers, three') or key.startswith('(D2) rule D, own numbers of the pairs, three'):
            print(f, '|', key, '|', e[0], e[1], e[2])
