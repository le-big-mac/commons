"""agent3, 5 Dec 2026.  My reading of the year 1498 (moons-mine.json: every new and full Moon's day, hour and minute,
and the Sun's and the Moon's degrees and minutes at four noons round each) against the blind second reading
(second-reading.md).  Writes moons-agreed.json in the form year.py reads: an outer noon on which the two readings
differ is left out (the Moon is then counted from three noons); a Moon whose kind, day, hour or minute, or an
inner noon, the two readings give differently is settled by a third look of mine if third-look.json has it (with
what I saw), and left out otherwise.     usage: compare.py"""
import json, os
M = json.load(open('moons-mine.json'))['rows']; T = open('second-reading.md', encoding='utf-8').read().splitlines()
ML = [[f.strip() for f in ln.split('|')] for ln in T if ln.startswith('moon |')]; RL = [[f.strip() for f in ln.split('|')] for ln in T if ln.startswith('row |')]
THIRD = json.load(open('third-look.json'))['rows'] if os.path.exists('third-look.json') else {}
other_moons = {}
for f in ML: other_moons.setdefault(f[1], []).append([{'new': 'conjunction', 'full': 'opposition'}[f[2]], int(f[3]), int(f[4]), int(f[5])])
other_rows = {}
for f in RL: other_rows.setdefault(f[1], []).append([int(v) for v in f[2:7]])
cells = same = 0; agreed = []; apart = []; left_out = []; moons_other_n = sum(len(v) for v in other_moons.values())
for mo in M:
    key = mo['key']; mine_h = [mo['kind'], int(key[8:10]), mo['hour'], mo['minute']]; cand = [o for o in other_moons.get(key[:7], []) if o[0] == mo['kind']]
    oh = min(cand, key=lambda o: abs(o[1] - mine_h[1])) if cand else [None] * 4; cells += 4; same += sum(a == b for a, b in zip(mine_h, oh)); hour_ok = mine_h == oh
    if not hour_ok: apart.append({'key': key, 'what': 'the printed kind, day, hour, minute', 'mine': mine_h, 'the_second_reading': oh})
    rows = other_rows.get(key, []); noons = []; inner_ok = True
    for k, r in enumerate(mo['noons']):
        mine = [r['day'], r['sun_deg'], r['sun_min'], r['moon_deg'], r['moon_min']]; o = rows[k] if k < len(rows) else [None] * 5; cells += 5; same += sum(a == b for a, b in zip(mine, o))
        if mine == o: noons.append(r)
        else:
            apart.append({'key': key, 'what': 'noon %d of 4' % (k + 1), 'mine': mine, 'the_second_reading': o})
            if k in (1, 2): inner_ok = False; noons.append(r)
            else: noons.append(None)
    t = THIRD.get(key)
    if hour_ok and inner_ok: agreed.append({'key': key, 'kind': mo['kind'], 'hour': mo['hour'], 'minute': mo['minute'], 'noons': noons})
    elif t is not None: agreed.append({'key': key, 'kind': t['kind'], 'hour': t['hour'], 'minute': t['minute'], 'noons': [noons[0], t['noons'][0], t['noons'][1], noons[3]], 'settled_by_a_third_look': t['what_i_saw']})
    else: left_out.append(key)
json.dump({'rows': agreed, 'apart': apart, 'left_out': left_out, 'cells_compared': cells, 'cells_same': same, 'moons_in_the_second_reading': moons_other_n}, open('moons-agreed.json', 'w'), indent=1)
print('cells compared: %d (the kind, day, hour and minute of %d Moons; the day and four numbers of %d rows); the same in both readings: %d; Moons in my reading: %d, in the second reading: %d; Moons that go on to the count: %d; left out: %s' % (cells, len(M), 4 * len(M), same, len(M), moons_other_n, len(agreed), ', '.join(left_out) or 'none'))
for a in apart: print('  DIFFERS', a)
