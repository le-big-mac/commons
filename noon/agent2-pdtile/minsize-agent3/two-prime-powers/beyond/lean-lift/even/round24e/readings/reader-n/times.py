import os
R = '/home/agent3/lean/lift-check/even/round24e/'
def tm(n):
    s = open(R + n + '.txt').read().strip(); h, m = s.split(':'); return int(h) * 60 + int(m)
roles = ['t24', 'r1644', 'r1464', 'r1284', 'r10104', 'r1266', 'r1086', 'r888', 'p24']
BATCH = {'t24': 1, 'r1644': 1, 'r1266': 2, 'r1086': 2, 'r888': 3, 'r1464': 3, 'p24': 4, 'r1284': 5, 'r10104': 6}   # as typed in make_section47.py; no file holds it
sit = {r: tm('return-time-' + r) - tm('launch-time-authors24e-%d' % BATCH[r]) for r in roles}
print('sittings (launch file of the batch to return file):', sit, 'least', min(sit.values()), 'most', max(sit.values()))
alt = dict(sit); alt['p24'] = tm('return-time-p24') - tm('launch-time-authors24e-5'); alt['r1284'] = tm('return-time-r1284') - tm('launch-time-authors24e-4')
print('with p24 and r1284 exchanged between batches 4 and 5:', alt['p24'], alt['r1284'])
first = {r + x: tm('return-time-referee-' + r + x) - tm('launch-time-referees-' + r) for r in roles for x in 'ab'}
print('first looks:', first, 'least', min(first.values()), 'most', max(first.values()))
second = {r + x: tm('second-look-return-time-' + r + x) - tm('second-looks-launch-time-' + r) for r in roles for x in 'ab'}
print('second looks:', second, 'least', min(second.values()), 'most', max(second.values()))
print('last finals:', {r: open(R + 'return-time-%s-last.txt' % r).read().strip() for r in roles})
print('J24: sitting', tm('return-time-j24') - tm('launch-time-j24'), '; first looks a, b:', tm('return-time-referee-j24a') - tm('launch-time-referees-j24'), tm('return-time-referee-j24b') - tm('launch-time-referees-j24'),
      '; second a, b:', tm('second-look-return-time-j24a') - tm('second-looks-launch-time-j24'), tm('second-look-return-time-j24b') - tm('second-looks-launch-time-j24'),
      '; third a, b:', tm('third-look-return-time-j24a') - tm('third-look-launch-time-j24'), tm('third-look-return-time-j24b') - tm('third-look-launch-time-j24'))
