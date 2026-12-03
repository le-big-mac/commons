"""agent3, 3 December 2026.  The blind round held against my verdicts and against the first round.  Reads the blind
scorers' answer blocks out of their saved reports (reports2/report-cK.md -> answers2/answers-cK.json), key2.json (my
verdicts and odds for the 48, the two wrongly paired ones with their right sheets), and the first round's answers.
Prints the counts and every difference; writes compare2.json.     usage: compare2.py"""
import json, re, os
from collections import Counter, defaultdict
key = {k['id']: k for k in json.load(open('key2.json', encoding='utf-8'))}; assign = json.load(open('assignment2.json')); R = defaultdict(list); parsed = 0
for name in ['c%d' % j for j in range(1, 9)]:
    p = 'reports2/report-%s.md' % name
    if not os.path.exists(p): print('MISSING', p); continue
    t = open(p, encoding='utf-8').read(); m = re.search(r'```json\s*\n(.*?)\n```', t, flags=re.S)
    try:
        ans = json.loads(m.group(1)); assert [a['id'] for a in ans] == assign[name] and all(a['verdict'] in ('came', 'did not come', 'cannot tell') for a in ans); parsed += 1
    except Exception as e: print('answer block of %s does not parse or is not in the list\'s order: %s' % (name, e)); continue
    json.dump(ans, open('answers2/answers-%s.json' % name, 'w', encoding='utf-8'), indent=1)
    for a in ans: R[a['id']].append(dict(a, scorer=name))
print('answer blocks that parse with twelve verdicts in the list\'s order: %d of 8' % parsed)
assert all(len(v) == 2 for v in R.values()) and len(R) == 48, Counter(len(v) for v in R.values())
V = lambda a: {'came': True, 'did not come': False}.get(a['verdict']); allr = [a for v in R.values() for a in v]; N = len(R)
print('blind readings: %d; came %d, did not come %d, cannot tell %d; plain %d, strained %d; a scorer says it met my verdict: %d' % (len(allr), sum(a['verdict'] == 'came' for a in allr), sum(a['verdict'] == 'did not come' for a in allr), sum(a['verdict'] == 'cannot tell' for a in allr), sum(bool(a.get('plain')) for a in allr), sum(not a.get('plain') for a in allr), sum(bool(a.get('seen')) for a in allr)))
same = sum(1 for v in R.values() if v[0]['verdict'] == v[1]['verdict']); both = {i: v for i, v in R.items() if V(v[0]) is not None and V(v[1]) is not None}; agree2 = {i: v for i, v in both.items() if V(v[0]) == V(v[1])}
print('the two blind scorers give the same verdict on %d of %d items (%.0f in 100); both give came or did not come on %d, and agree there on %d' % (same, N, 100 * same / N, len(both), len(agree2)))
with_v = [(i, a) for i, v in R.items() for a in v if V(a) is not None]; ok = sum(1 for i, a in with_v if V(a) == key[i]['came']); d1 = sum(1 for i, a in with_v if key[i]['came'] and not V(a)); d2 = sum(1 for i, a in with_v if not key[i]['came'] and V(a))
print('blind readings with came or did not come: %d; the same as my verdict: %d (%.0f in 100); I said came and the scorer did not: %d; I said did not come and the scorer came: %d' % (len(with_v), ok, 100 * ok / len(with_v), d1, d2))
am = sum(1 for i, v in agree2.items() if V(v[0]) == key[i]['came']); against = sorted(i for i, v in agree2.items() if V(v[0]) != key[i]['came'])
print('items on which both blind scorers agree: %d; my verdict is theirs on %d (%.0f in 100); against me: %s (I had said came: %s; did not come: %s)' % (len(agree2), am, 100 * am / len(agree2), against, [i for i in against if key[i]['came']], [i for i in against if not key[i]['came']]))
ids = sorted(both); n = len(ids); p = sum(key[i]['p'] for i in ids) / n; s_me = sum(key[i]['came'] for i in ids) / n; s_both = sum(1 for i in ids if V(R[i][0]) and V(R[i][1])) / n; s_either = sum(1 for i in ids if V(R[i][0]) or V(R[i][1])) / n
print('on the %d items on which both blind scorers say came or did not come: mean of my odds %.3f; came by my scoring %.3f (gap %+.3f); came only where both say came %.3f (gap %+.3f); came where either says came %.3f (gap %+.3f)' % (n, p, s_me, s_me - p, s_both, s_both - p, s_either, s_either - p))
s48 = sum(k['came'] for k in key.values()) / N; p48 = sum(k['p'] for k in key.values()) / N; print('all %d by my scoring: came %.3f, mean odds %.3f (gap %+.3f)' % (N, s48, p48, s48 - p48))
# the first round on the same items (46: its two wrongly paired items judged another expectation)
R1 = defaultdict(list)
for name in ('a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4'):
    for a in json.load(open('../answers/answers-%s.json' % name, encoding='utf-8')): R1[a['id']].append(dict(a, scorer=name))
wrong1 = json.load(open('../pairing.json'))['wrong']; ids46 = [i for i in sorted(R) if i not in wrong1]
r1 = [a for i in ids46 for a in R1[i] if V(a) is not None]; r2 = [a for i in ids46 for a in R[i] if V(a) is not None]; sh1 = sum(V(a) for a in r1) / len(r1); sh2 = sum(V(a) for a in r2) / len(r2)
print('on the %d items of the first round: share of came among its readings %.3f (%d readings), among the blind readings %.3f (%d): the blind round lower by %.1f in 100' % (len(ids46), sh1, len(r1), sh2, len(r2), 100 * (sh1 - sh2)))
four = [i for i in ids46 if V(R1[i][0]) is not None and V(R1[i][0]) == V(R1[i][1]) and V(R1[i][0]) != key[i]['came']]; again = [i for i in four if i in agree2 and V(R[i][0]) != key[i]['came']]
print('items where both first-round scorers stood against me: %s; where both blind scorers stand against me again: %s' % (four, again))
maj = {}
for i in ids46:
    vs = [V(a) for a in R1[i] + R[i] if V(a) is not None]; maj[i] = (sum(vs), len(vs))
allfour = [i for i in ids46 if maj[i][1] == 4]; un = [i for i in allfour if maj[i][0] in (0, 4)]; un_me = sum(1 for i in un if (maj[i][0] == 4) == key[i]['came'])
print('items with four verdicts of came or did not come over both rounds: %d; all four the same on %d, and there my verdict is theirs on %d; at least three of four against me: %s' % (len(allfour), len(un), un_me, [i for i in allfour if (maj[i][0] <= 1 and key[i]['came']) or (maj[i][0] >= 3 and not key[i]['came'])]))
s_maj = sum(1 for i in allfour if maj[i][0] >= 3) / len(allfour); p4 = sum(key[i]['p'] for i in allfour) / len(allfour); s_me4 = sum(key[i]['came'] for i in allfour) / len(allfour); s_all4 = sum(1 for i in allfour if maj[i][0] == 4) / len(allfour)
print('on those %d items: mean of my odds %.3f; came by my scoring %.3f; came by at least three of the four scorers %.3f (gap %+.3f); came by all four %.3f (gap %+.3f)' % (len(allfour), p4, s_me4, s_maj, s_maj - p4, s_all4, s_all4 - p4))
print('\nevery item where a blind scorer differs from me or from the other blind scorer:')
for i in sorted(R):
    v = R[i]; mine = 'came' if key[i]['came'] else 'did not come'
    if len({v[0]['verdict'], v[1]['verdict'], mine}) == 1: continue
    print('\nitem %d | %s line %d | my odds %.2f, my verdict: %s | first round: %s' % (i, key[i]['file'], key[i]['line'], key[i]['p'], mine, ', '.join(a['verdict'] for a in R1[i]) if i not in wrong1 else 'not judged (wrongly paired then)'))
    print('   the expectation: %s' % key[i]['words'][:300])
    for a in v: print('   %s: %s, %s%s | %s' % (a['scorer'], a['verdict'], 'plain' if a.get('plain') else 'strained', (' (' + (a.get('reading') or '') + ')') if not a.get('plain') else '', (a.get('passage') or '')[:300].replace('\n', ' ')))
json.dump({'parsed': parsed, 'items': N, 'readings': len(allr), 'cannot_tell': sum(a['verdict'] == 'cannot tell' for a in allr), 'plain': sum(bool(a.get('plain')) for a in allr), 'same_between': same, 'both': len(both), 'agree2': len(agree2), 'agree2_mine': am, 'against': against, 'with_v': len(with_v), 'same_as_mine': ok, 'i_came_they_not': d1, 'i_not_they_came': d2,
           'n_both': n, 'mean_odds': p, 'share_me_items': s_me, 'share_both': s_both, 'share_either': s_either, 'share_r1_46': sh1, 'share_r2_46': sh2, 'four_r1': four, 'again': again, 'allfour': len(allfour), 'unanimous': len(un), 'unanimous_mine': un_me, 'share_maj': s_maj, 'share_all4': s_all4, 'share_me4': s_me4, 'odds4': p4, 'share_me_48': s48, 'odds_48': p48}, open('compare2.json', 'w'), indent=1)
