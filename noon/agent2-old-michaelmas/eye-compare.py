"""eye-compare.py -- the eye reader's answers (eye/answers.csv) against what the program read (the key, kept outside the reader's folder).
For each kind of pair (one day later, one day earlier, the same): how many the reader read as the program did in BOTH editions; every
item where they differ is listed with both readings and the reader's note."""
import csv, collections
key = {int(r['item']): r for r in csv.DictReader(open('/home/agent2/fairs-eye-key/make/key.csv'))}
ans = {}
for r in csv.DictReader(open('/home/agent2/fairs/eye/answers.csv', encoding='utf-8'), skipinitialspace=True):
    r = {k.strip(): (v or '').strip() for k, v in r.items() if k}; ans[int(r['item'])] = r
assert set(ans) == set(key), ('items differ', sorted(set(key) - set(ans))[:5], sorted(set(ans) - set(key))[:5])
def num(x):
    try: return int(x)
    except ValueError: return None
c = collections.Counter(); diff = []
for n in sorted(key):
    k, a = key[n], ans[n]
    prog = (int(k['month_a']), int(k['day_a']), int(k['month_b']), int(k['day_b'])); eye = (num(a['month_upper']), num(a['day_upper']), num(a['month_lower']), num(a['day_lower']))
    days_ok = prog[1] == eye[1] and prog[3] == eye[3]; all_ok = prog == eye
    unread = eye[1] is None or eye[3] is None
    c[(k['kind'], 'items')] += 1; c[(k['kind'], 'unread' if unread else 'days as the program' if days_ok else 'days differ')] += 1
    if days_ok and not all_ok: c[(k['kind'], 'month differs only')] += 1
    if k['kind'] == 'plus1' and k['group'] == 'great': c[('great plus1', 'items')] += 1; c[('great plus1', 'days as the program' if days_ok else 'not')] += 1
    if not days_ok: diff.append((n, k['kind'], k['group'], prog, eye, a.get('note', '')))
for kind in ('plus1', 'minus1', 'same'):
    print('%-7s items %3d: days read as the program in both editions %3d; differ %2d; not read %2d; (month differs only: %d)' % (kind, c[(kind, 'items')], c[(kind, 'days as the program')], c[(kind, 'days differ')], c[(kind, 'unread')], c[(kind, 'month differs only')]))
print('one day later on a great old day: items %d, read as the program %d' % (c[('great plus1', 'items')], c[('great plus1', 'days as the program')]))
print('items where the days differ or were not read (%d):' % len(diff))
for d in diff: print('  item %3d %-6s %-6s program %s  eye %s  %s' % d)
