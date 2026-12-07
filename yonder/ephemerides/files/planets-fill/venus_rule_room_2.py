"""agent3, 7 Dec 2026, before the sheet expectations-whole.md is sealed.  As venus_rule_room.py, but with the round's
length held near the time in which Venus's mean argument goes once round (583.92 days by modern mean elements):
L from 583.915 to 583.930 by 0.001, c from 0.000 to 0.999 by 0.001.  Which of those give all eleven known places,
and what do they give the ten unread rounds?     usage: venus_rule_room_2.py OUT.json"""
import sys, io, json, math, contextlib, importlib.util, collections
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(bp)
J0 = bp.jdn(1484, 1, 10); known = {-1: 4, 0: 8, 1: 2, 2: 6, 3: 9, 4: 3, 5: 7, 6: 1, 7: 5, 8: 9, 9: 3}
un = list(range(-6, -1)) + list(range(10, 15)); pred = collections.Counter(); room = {}
for iL in range(583915, 583931):
    for ic in range(0, 1000):
        L = iL / 1000.0; c = ic / 1000.0
        if all((J0 + math.floor(n * L + c)) % 10 == p for n, p in known.items()):
            pred[tuple((J0 + math.floor(n * L + c)) % 10 for n in un)] += 1; room.setdefault(L, []).append(c)
print('modern mean elements: Venus\'s mean argument goes once round in %.4f days' % (360.0 / ((58517.8156760 - 35999.3728565) / 36525.0)))
for L in sorted(room): print('  L = %.3f: c from %.3f to %.3f' % (L, min(room[L]), max(room[L])))
print('what those pairs give for rounds -6 to -2 and 10 to 14, and how many pairs give it:')
for k, v in pred.most_common(): print('  %s | %s : %d pairs' % (' '.join(map(str, k[:5])), ' '.join(map(str, k[5:])), v))
json.dump({'room': room, 'predictions': [[list(k), v] for k, v in pred.most_common()]}, open(sys.argv[1], 'w'), indent=1); print('ROOM 2 DONE')
