"""Reader of the words, round sec49: titles of some of the 58 texts as the picture's data has them; and the tooltips of some squares."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
D = json.load(io.open(F + 'map-data.json', encoding='utf-8'))
for r in ('T21', 'O21', 'K21', 'Z20', 'R16a', 'R16b', 'O23', 'T23', 'K23', 'T20', 'T22', 'R20h', 'N1', 'N2'):
    print(r, '|', D['texts'][r]['when'], '|', D['texts'][r]['title'][:150])
for a, b in (('J24', 'T20'), ('J24', 'T22'), ('T24', 'T22'), ('T23', 'O23'), ('K23', 'O23'), ('K21', 'O21'), ('T24', 'T23'), ('Z20', 'T20'), ('R16b', 'R16a'), ('R16a', 'R16b')):
    for e in D['edges']:
        if e['a'] == a and e['b'] == b: print(a, '->', b, '| n', e['n'], '| under:', e['under'])
