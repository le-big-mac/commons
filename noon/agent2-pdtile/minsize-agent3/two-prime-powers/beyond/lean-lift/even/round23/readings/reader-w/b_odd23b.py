import json
J = json.load(open('/home/agent3/signspicture/v10/oddbest.json'))
box = [60920860, 16166150, 61056996, 93525432, 72645573, 51765714, 95708250, 72722925, 16418535, 42687480, 19702155, 108263265, 18639810, 67301325, 48939345, 76271580, 109783800, 21609000, 109108545, 6933990, 109793970, 81964155, 88174800]
print(type(J[0]), (sorted(J[0].keys()) if isinstance(J[0], dict) else J[0]))
for r in J:
    if isinstance(r, dict) and r.get('m') in (21, 23, 25):
        print({k: (v if len(str(v)) < 400 else str(v)[:400] + '…') for k, v in r.items()})
        for k, v in r.items():
            if isinstance(v, list) and len(v) == r['m']: print('   ', k, 'equals the box as a multiset:', sorted(v) == sorted(box))
