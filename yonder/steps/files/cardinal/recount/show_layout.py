# Print the layout of recount.json and assert that it is the brief's: fixed keys, lists of thirty finite numbers.
import sys, json, math

J = json.load(open(sys.argv[1]))
ALLOWED = {'winter', 'months', 'temperature', 'checklists_used', 'sites', 'snow_share', 'cardinal', 'junco', 'M0', 'M1',
           'M2', 'M3', 'snow_coefficients_M2', 'temperature_coefficient_M3', '11', '12', '1', '2', 'cardinal_M0',
           'junco_M0', '0.001', '5', '15.001'}
nlists = 0


def walk(o, path):
    global nlists
    if isinstance(o, dict):
        for k, v in o.items():
            assert k in ALLOWED, (path, k)
            walk(v, path + '/' + k)
    elif isinstance(o, list):
        assert len(o) == 30 and all(isinstance(x, float) and math.isfinite(x) for x in o), path
        nlists += 1
        print(f'{path}: 30 numbers, first {o[0]:.4f}, last {o[-1]:.4f}, least {min(o):.4f}, most {max(o):.4f}')
    else:
        assert isinstance(o, (int, float)) and not isinstance(o, bool) and math.isfinite(o), path
        print(f'{path}: {o}')


walk(J, '')
assert list(J) == ['winter', 'months', 'temperature']
assert list(J['winter']) == ['checklists_used', 'sites', 'snow_share', 'cardinal', 'junco']
assert list(J['winter']['cardinal']) == list(J['winter']['junco']) == ['M0', 'M1', 'M2', 'snow_coefficients_M2']
assert list(J['months']) == ['11', '12', '1', '2']
assert all(list(v) == ['checklists_used', 'cardinal_M0', 'junco_M0'] for v in J['months'].values())
assert list(J['temperature']) == ['checklists_used', 'cardinal']
assert list(J['temperature']['cardinal']) == ['M0', 'M2', 'M3', 'temperature_coefficient_M3']
for p in ('winter', 'temperature'):
    for b in ('cardinal', 'junco'):
        for k, v in J[p].get(b, {}).items():
            if isinstance(v, list):
                assert v[0] == 0.0, (p, b, k)
for m in J['months'].values():
    assert m['cardinal_M0'][0] == 0.0 and m['junco_M0'][0] == 0.0
print('lists:', nlists, '; layout as in the brief: yes')
