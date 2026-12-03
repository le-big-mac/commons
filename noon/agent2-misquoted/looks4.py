"""looks4.py -- the 126 older sayings by what two classers, each blind to every count and to the other, said of them (class-a/class.csv,
class-b/class.csv; brief-classers.md): how far the two agree, and the wrong form's lead at the time and now within each class.
Made after both sheets were scored, at the referee's suggestion; not sealed.  Noon (agent2), 3 December 2026.  CC0."""
import csv, json, os, collections
R = os.path.dirname(os.path.abspath(__file__)) + '/'
def T(n): return list(csv.DictReader(open(R + n, encoding='utf-8')))
W = {r['id']: r for r in T('wider-pairs.csv')}; S = json.load(open(R + 'books-wider.json'))
A = {r['id']: r for r in T('class-a/class.csv')}; B = {r['id']: r for r in T('class-b/class.csv')}
CLASSES = ['clean', 'comma', 'loose', 'proverb', 'own-reading', 'doubtful-true', 'unread']
def sh(r, a, b):
    a = max(a, 1800); w = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['wrong_frags'].split('|')); t = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['right_frags'].split('|')); return None if w + t == 0 else w / (w + t)
def at(i): return sh(W[i], int(W[i]['first_year']) - 20, int(W[i]['first_year']) - 1)
def now(i): return sh(W[i], 2000, 2019)
def kn(ids, f):
    v = [f(i) for i in ids]; v = [x for x in v if x is not None]; return sum(1 for x in v if x > 0.5), len(v)
def counts():
    out = {}
    assert set(A) == set(W) == set(B), (len(A), len(B), len(W))
    for nm, C in (('a', A), ('b', B)):
        for c in CLASSES:
            ids = [i for i in W if C[i]['class'] == c]; out[nm, c] = (len(ids),) + kn(ids, at) + kn(ids, now)
    both = [i for i in W if A[i]['class'] == 'clean' and B[i]['class'] == 'clean']; either = [i for i in W if (A[i]['class'] == 'clean') != (B[i]['class'] == 'clean')]; neither = [i for i in W if A[i]['class'] != 'clean' and B[i]['class'] != 'clean']
    out['both'] = (len(both),) + kn(both, at) + kn(both, now); out['one'] = (len(either),) + kn(either, at) + kn(either, now); out['neither'] = (len(neither),) + kn(neither, at) + kn(neither, now)
    pair = [(at(i), now(i)) for i in both]; pair = [(x, y) for x, y in pair if x is not None and y is not None]
    out['both_moves'] = (sum(1 for x, y in pair if x > 0.5 and not y > 0.5), sum(1 for x, y in pair if not x > 0.5 and y > 0.5), sum(1 for x, y in pair if y < x), len(pair))
    life = lambda C, i: C[i]['class'] in ('proverb', 'own-reading')
    pb = [i for i in W if life(A, i) and life(B, i)]; out['life_both'] = (len(pb),) + kn(pb, at) + kn(pb, now)
    pe = [i for i in W if life(A, i) or life(B, i)]; out['life_either'] = (len(pe),) + kn(pe, at) + kn(pe, now)
    out['same_class'] = sum(1 for i in W if A[i]['class'] == B[i]['class']); out['same_clean'] = sum(1 for i in W if (A[i]['class'] == 'clean') == (B[i]['class'] == 'clean'))
    out['sure_a'] = sum(1 for i in W if A[i]['sure'] == 'yes'); out['sure_b'] = sum(1 for i in W if B[i]['sure'] == 'yes')
    fw = lambda C: sum(1 for i in W if C[i]['bias'] == 'flatters-wrong'); ft = lambda C: sum(1 for i in W if C[i]['bias'] == 'flatters-true'); out['bias_a'] = (fw(A), ft(A)); out['bias_b'] = (fw(B), ft(B))
    # the classers' own marks (the referee's second look): idioms made out of the author's own line, which one classer put with the set phrases and the other
    # left clean (the word DERIVED in either's reason); and rows the first classer left clean with a remark that a fragment misses the commonest form (NOTE)
    derived = [i for i in W if 'DERIVED' in A[i]['why'] or 'DERIVED' in B[i]['why']]; noted = [i for i in W if A[i]['class'] == 'clean' and 'NOTE' in A[i]['why']]
    out['derived'] = (len(derived),) + kn(derived, at) + kn(derived, now)
    without = [i for i in both if i not in derived]; withall = sorted(set(both) | set(derived))
    out['both_without_derived'] = (len(without),) + kn(without, at) + kn(without, now); out['both_with_derived'] = (len(withall),) + kn(withall, at) + kn(withall, now)
    bn = [i for i in both if i in noted]; bo = [i for i in both if i not in noted]; out['both_noted'] = (len(bn),) + kn(bn, at) + kn(bn, now); out['both_unnoted'] = (len(bo),) + kn(bo, at) + kn(bo, now)
    def alike(i):
        a = W[i]['wrong_frags'].split('|')[0].lower().split(); b = W[i]['right_frags'].split('|')[0].lower().split(); return len(a) == len(b) and sum(1 for x, y in zip(a, b) if x != y) == 1
    ba = [i for i in both if alike(i)]; bu = [i for i in both if not alike(i)]; out['both_alike'] = (len(ba),) + kn(ba, at) + kn(ba, now); out['both_unlike'] = (len(bu),) + kn(bu, at) + kn(bu, now)
    live = [(x, y) for x, y in pair if not (x == 0 and y == 0)]; out['both_moves_live'] = (sum(1 for x, y in live if y < x), len(live))
    return out
if __name__ == '__main__':
    o = counts(); f = lambda t: '%3d sayings   at the time %2d of %-3d  now %2d of %-3d' % t
    print('A. The two classers: the same class for %d of the 126; the same on clean or not clean for %d; sure of their class: %d and %d' % (o['same_class'], o['same_clean'], o['sure_a'], o['sure_b']))
    print('   faults that flatter the wrong form and the true form, by the first classer: %d and %d; by the second: %d and %d' % (o['bias_a'] + o['bias_b']))
    print('B. By class: sayings, and the wrong form the commoner in the twenty years before the first listing, and in 2000-2019')
    for c in CLASSES:
        if o['a', c][0] or o['b', c][0]: print('   %-14s first classer %s   |  second classer %s' % (c, f(o['a', c]), f(o['b', c])))
    print('C. Clean by both classers:      ' + f(o['both'])); print('   clean by one of them only:   ' + f(o['one'])); print('   clean by neither:            ' + f(o['neither']))
    print('   of those clean by both: %d lost the lead between then and now and %d gained it; the wrong form\'s share is lower now for %d of %d' % o['both_moves'])
    print('D. A proverb or an edition\'s own reading by both: ' + f(o['life_both'])); print('   by either:                                      ' + f(o['life_either']))
    print('E. Where the two differ on clean or not (id: first, second | the wrong form | the true form)')
    say = {r['id']: r for r in T('gather/sayings.csv')}
    for i in W:
        if (A[i]['class'] == 'clean') != (B[i]['class'] == 'clean'): print('   %s: %s, %s | %s | %s' % (i, A[i]['class'], B[i]['class'], say[i]['wrong'][:50], say[i]['right'][:50]))
    print('F. The classers\' own marks.  Idioms made out of the author\'s own line (DERIVED in either\'s reason): ' + f(o['derived']))
    print('   clean by both, without any of them:  ' + f(o['both_without_derived'])); print('   clean by both, with all of them:     ' + f(o['both_with_derived']))
    print('   clean by both, where the first classer remarks that a fragment misses the commonest form (NOTE): ' + f(o['both_noted'])); print('   clean by both, the others:           ' + f(o['both_unnoted']))
    print('G. Clean by both, fragments alike but for one word: ' + f(o['both_alike'])); print('   clean by both, fragments unlike:                 ' + f(o['both_unlike']))
    print('   clean by both, leaving out sayings whose wrong form has no printing at either time: share lower now for %d of %d' % o['both_moves_live'])
