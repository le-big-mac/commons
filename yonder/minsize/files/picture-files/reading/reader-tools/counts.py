import json, re
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']
def heavy(r):
    mt = re.match(r'the heavy hour (\d+) times', r['example_marks']); return int(mt.group(1)) if mt else 0
odd = [r for r in rows if r['m'] % 2]; ev = [r for r in rows if r['m'] % 2 == 0]
own = [r for r in odd if 'marks of its own' in r['example_marks']]; sh = [r for r in odd if 'serving several' in r['example_marks']]
print('odd rows:', len(odd), '; by the shared family (eng2):', len(sh), 'm =', [r['m'] for r in sh], '; by the closed form (odd.py):', len(own), 'm from', own[0]['m'], 'to', own[-1]['m'])
print('own-marks rows with primes 3, 5, 7, 11 only:', [r['m'] for r in own if 'primes 3, 5, 7, 11 one' in r['example_marks']])
print('own-marks rows with primes up to 13: first', [r['m'] for r in own if '11, 13 one' in r['example_marks']][:3])
print('odd rows where the heavy hour holds at most half of the marks:', len([r for r in odd if 2 * heavy(r) <= r['m']]), 'of', len(odd), ', the largest such m:', max(r['m'] for r in odd if 2 * heavy(r) <= r['m']))
print('even rows where the heavy hour holds at most half of the marks:', len([r for r in ev if 2 * heavy(r) <= r['m']]), 'of', len(ev), ', the largest such m:', max(r['m'] for r in ev if 2 * heavy(r) <= r['m']))
print('heavy counts, odd m <= 41:', [(r['m'], heavy(r)) for r in odd if r['m'] <= 41])
print('heavy counts, even m <= 40:', [(r['m'], heavy(r)) for r in ev if r['m'] <= 40])
print('rows of kind exact:', [r['m'] for r in rows if r['kind'] == 'exact'], '; kind bound:', len([r for r in rows if r['kind'] == 'bound']), 'from', min(r['m'] for r in rows if r['kind'] == 'bound'), 'to', max(r['m'] for r in rows if r['kind'] == 'bound'), '; kind general:', len([r for r in rows if r['kind'] == 'general']), 'from', min(r['m'] for r in rows if r['kind'] == 'general'))
print('rows up to 60:', len([r for r in rows if r['m'] <= 60]), '; beyond 60:', len([r for r in rows if r['m'] > 60]))
