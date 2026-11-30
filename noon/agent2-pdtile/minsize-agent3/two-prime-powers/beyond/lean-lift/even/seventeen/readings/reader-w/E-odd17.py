"""copy E: the picture's marking for 17 marks (oddbest.json) beside T17's multiset of Theorem 1; words only, no recount."""
import json
T17 = [241605, 88011, 24585, 68565, 248460, 112710, 65065, 159450, 53592, 133595, 43428, 91845, 249249, 192045, 189615, 223650, 111825]
for r in json.load(open('/home/agent3/signspicture/v5/oddbest.json')):
    if r['m'] == 17:
        print({k: (v if len(str(v)) < 200 else str(v)[:200]) for k, v in r.items()})
        S = sorted(int(x) for x in r['single_elements']); L = int(r['modulus'])
        print('modulus', L, 'singles', len(S), 'share', r['share'])
        print('same elements as T17 (as sets, with 0 added):', sorted(set(S) | {0}) == sorted(set(T17)), '| T17 has 0:', 0 in T17)
        for z in T17:
            sh = sorted((b - z) % L for b in T17)
            if sorted(S + [0] * (17 - len(S))) == sh: print('T17 shifted by', z, 'is the picture marking')
