"""agent3, 4 Dec 2026.  AFTERWARDS, eBird's Novembers as GBIF holds them: for all 21 birds fetched and both boxes,
the Novembers of 2008 to 2022 on the even foot, by the share of all bird records (as on the sheet) and by the
ratio to a set of six birds of water and open country that do not come to feeders (mallard, Canada goose,
ring-billed gull, great blue heron, red-tailed hawk, American crow); and whether the total of records steps.
usage: after_ebird.py DIR OUT.json"""
import json, sys, os, math
D, out = sys.argv[1], sys.argv[2]; keys = dict(json.load(open(os.path.join(D, 'keys.json')))); keys.update(json.load(open(os.path.join(D, 'keys-more.json')))); keys.pop('all birds')
def series(box, bird):
    a = json.load(open(os.path.join(D, 'counts-%s-%s.json' % (box, bird.replace(' ', '-'))))); return {int(c['name']): c['count'] for c in a['facets'][0]['counts']}
REF = ['mallard', 'canada goose', 'ring-billed gull', 'great blue heron', 'red-tailed hawk', 'american crow']
def feet(num, den):
    sh = {y: math.log(num[y] / den[y]) for y in num if y in den and num[y] > 0 and den[y] > 0}; T = {y: sh[y] - (sh[y - 1] + sh[y + 1]) / 2 for y in range(2008, 2023)}
    return sum(((T[y] > 0) if y % 2 == 0 else (T[y] < 0)) for y in T), 100 * sum((1 if y % 2 == 0 else -1) * T[y] for y in T) / len(T), ''.join('E' if ((T[y] > 0) if y % 2 == 0 else (T[y] < 0)) else 'o' for y in sorted(T))
J = {}
for box in ('north', 'south'):
    allb = series(box, 'all birds'); ref = {}
    for b in REF:
        for y, v in series(box, b).items(): ref[y] = ref.get(y, 0) + v
    one = {y: 1.0 for y in allb}; e, s, st = feet(allb, one); e2, s2, st2 = feet(ref, allb); print('%s: all bird records, 2008 to 2022, on the even foot %d of 15 (step %+.1f in 100) %s | the six reference birds\' share of all records: %d of 15 (%+.1f) %s' % (box.upper(), e, s, st, e2, s2, st2))
    print('   records of all birds by November: ' + ' '.join('%d:%.0fk' % (y, allb[y] / 1000) for y in range(2007, 2024)))
    J[box] = {'total': [e, s, st], 'reference_share': [e2, s2, st2], 'birds': {}}
    print('   %-24s  share of all records        ratio to the six reference birds' % '')
    for b in keys:
        s_ = series(box, b); a = feet(s_, allb); r = feet(s_, ref) if b not in REF else (None, None, ''); J[box]['birds'][b] = {'share': list(a), 'ratio': list(r)}
        print('   %-24s  %2d of 15 %+7.1f %s   %s' % (b, a[0], a[1], a[2], ('%2d of 15 %+7.1f %s' % r) if r[0] is not None else '(a reference bird)'))
json.dump(J, open(out, 'w'), indent=1)
