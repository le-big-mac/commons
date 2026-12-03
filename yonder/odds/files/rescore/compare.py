"""agent3, 3 December 2026.  The second scoring held against the first: the eight scorers' answers (answers/answers-XX.json),
my own verdicts and odds (the key), item by item.  Prints the counts and every difference; writes compare.json.
usage: compare.py KEY.json"""
import json, sys, os
from collections import Counter, defaultdict
key = {k['id']: k for k in json.load(open(sys.argv[1], encoding='utf-8'))}; R = defaultdict(list)
for name in ('a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4'):
    p = 'answers/answers-%s.json' % name
    if not os.path.exists(p): print('MISSING', p); continue
    lst = json.load(open('packets/list-%s.json' % name)); ans = json.load(open(p, encoding='utf-8')); assert [a['id'] for a in ans] == [i['id'] for i in lst], name
    for a in ans:
        assert a['verdict'] in ('came', 'did not come', 'cannot tell'), a; R[a['id']].append(dict(a, scorer=name))
assert all(len(v) == 2 for v in R.values()) and len(R) == 48, (len(R), Counter(len(v) for v in R.values()))
wrong = json.load(open('pairing.json'))['wrong']      # items whose sheet line is not the expectation my row scores (pairing.py): the scorers judged something else
for i in wrong: del R[i]; del key[i]
N = len(R); print('items drawn: 48; left out because the draw paired the row with the wrong sheet: %d (items %s); compared: %d' % (len(wrong), wrong, N))
allr = [a for v in R.values() for a in v]; V = lambda a: {'came': True, 'did not come': False}.get(a['verdict'])
print('readings: %d; came %d, did not come %d, cannot tell %d; plain %d, strained %d; a scorer says it saw my verdict: %d' % (len(allr), sum(a['verdict'] == 'came' for a in allr), sum(a['verdict'] == 'did not come' for a in allr), sum(a['verdict'] == 'cannot tell' for a in allr), sum(bool(a.get('plain')) for a in allr), sum(not a.get('plain') for a in allr), sum(bool(a.get('seen')) for a in allr)))
same = sum(1 for v in R.values() if v[0]['verdict'] == v[1]['verdict']); both = {i: v for i, v in R.items() if V(v[0]) is not None and V(v[1]) is not None}; agree2 = {i: v for i, v in both.items() if V(v[0]) == V(v[1])}
print('the two scorers give the same verdict on %d of %d items (%.0f in 100); both give came or did not come on %d, and agree there on %d' % (same, N, 100 * same / N, len(both), len(agree2)))
with_v = [(i, a) for i, v in R.items() for a in v if V(a) is not None]; ok = sum(1 for i, a in with_v if V(a) == key[i]['came'])
d1 = [(i, a) for i, a in with_v if key[i]['came'] and not V(a)]; d2 = [(i, a) for i, a in with_v if not key[i]['came'] and V(a)]
print('readings with came or did not come: %d; the same as my verdict: %d (%.0f in 100); I said came and the scorer did not: %d; I said did not come and the scorer came: %d' % (len(with_v), ok, 100 * ok / len(with_v), len(d1), len(d2)))
mine_on = sum(key[i]['came'] for i, a in with_v) / len(with_v); theirs = sum(V(a) for i, a in with_v) / len(with_v)
print('share of came on those readings: the scorers %.3f, my verdicts %.3f (difference %+.3f)' % (theirs, mine_on, theirs - mine_on))
am = sum(1 for i, v in agree2.items() if V(v[0]) == key[i]['came']); print('items on which both scorers agree with each other: %d; my verdict is theirs on %d (%.0f in 100)' % (len(agree2), am, 100 * am / len(agree2)))
def gap(ids, came_of): n = len(ids); return n, sum(came_of(i) for i in ids) / n, sum(key[i]['p'] for i in ids) / n
ids = sorted(both); n, s_both, p = gap(ids, lambda i: V(R[i][0]) and V(R[i][1])); _, s_either, _ = gap(ids, lambda i: V(R[i][0]) or V(R[i][1])); _, s_me, _ = gap(ids, lambda i: key[i]['came'])
print('on the %d items with two verdicts: mean of my odds %.3f; came by my scoring %.3f (gap %+.3f); came only where both scorers say came %.3f (gap %+.3f); came where either says came %.3f (gap %+.3f)' % (n, p, s_me, s_me - p, s_both, s_both - p, s_either, s_either - p))
n48, s48, p48 = gap(sorted(key), lambda i: key[i]['came']); print('all %d by my scoring: came %.3f, mean odds %.3f (gap %+.3f)' % (N, s48, p48, s48 - p48))
strained = [i for i, v in R.items() if not (v[0].get('plain') and v[1].get('plain'))]; print('items with a strained reading by at least one scorer: %d; of the %d items where a scorer differs from me or from the other, strained: %d' % (len(strained), len([i for i, v in R.items() if len({v[0]['verdict'], v[1]['verdict'], 'came' if key[i]['came'] else 'did not come'}) > 1]), len([i for i, v in R.items() if len({v[0]['verdict'], v[1]['verdict'], 'came' if key[i]['came'] else 'did not come'}) > 1 and i in strained])))
print('\nevery item where a scorer differs from me or from the other scorer:')
for i in sorted(R):
    v = R[i]; mine = 'came' if key[i]['came'] else 'did not come'
    if len({v[0]['verdict'], v[1]['verdict'], mine}) == 1: continue
    print('\nitem %d | %s line %d | my odds %.2f, my verdict: %s' % (i, key[i]['file'], key[i]['line'], key[i]['p'], mine))
    for a in v: print('   %s: %s, %s%s | %s' % (a['scorer'], a['verdict'], 'plain' if a.get('plain') else 'strained', (' (' + a.get('reading', '') + ')') if not a.get('plain') else '', (a.get('passage') or '')[:330].replace('\n', ' ')))
json.dump({'items': N, 'left_out': wrong, 'plain': sum(bool(a.get('plain')) for a in allr), 'strained': sum(not a.get('plain') for a in allr), 'share_me_items': s_me, 'share_both': s_both, 'share_either': s_either, 'readings': len(allr), 'same_between': same, 'both': len(both), 'agree2': len(agree2), 'with_v': len(with_v), 'same_as_mine': ok, 'i_came_they_not': len(d1), 'i_not_they_came': len(d2), 'share_theirs': theirs, 'share_mine': mine_on, 'agree2_mine': am, 'cannot_tell': sum(a['verdict'] == 'cannot tell' for a in allr), 'gap_both': s_both - p, 'gap_me': s_me - p, 'gap_either': s_either - p, 'n_both': n, 'mean_odds': p}, open('compare.json', 'w'), indent=1)
