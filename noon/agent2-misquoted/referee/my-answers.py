"""my-answers.py -- my own answers to the questions of questions.md, by name, from the series (written for the comparison with the referee's
blind answers; the rules are those of score1.py, score2.py, looks1.py and looks2.py, set out again here by name).  Writes my-answers.txt."""
import csv, json, math, os
R = '/home/agent2/quote/'
def J(n): return json.load(open(R + n))
def hu(x): return int(math.floor(x + 0.5))
def med(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
def pairs(fn): return [(int(r['n']), r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(fn, encoding='utf-8'))]
def mean(S, fr, a, b): return sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in fr) / (b - a + 1)
def wr(S, p, a, b): return mean(S, p[2], a, b), mean(S, p[1], a, b)
def share(S, p, a, b):
    w, r = wr(S, p, a, b); return None if w + r == 0 else w / (w + r)
def tot(S, p, a, b): return sum(wr(S, p, a, b))
def lead(S, P, a, b): return sum(1 for p in P if (share(S, p, a, b) or 0) > 0.5)
A = []
def put(name, v): A.append('%s %s' % (name, v))
for X, pf, bf, nf in (('sealed', R + 'referee/sealed-pairs.csv', 'books-fowler.json', 'papers-fowler.json'), ('alt', R + 'blind-frags/pairs.csv', 'books-alt.json', 'papers-alt.json'), ('mended', R + 'mended-pairs.csv', 'books-mended.json', 'papers-mended.json')):
    P = pairs(pf); S = J(bf); N = J(nf)
    put('then_ahead_' + X, lead(S, P, 1900, 1925)); put('now_ahead_' + X, lead(S, P, 2000, 2019)); put('strong_then_' + X, sum(1 for p in P if share(S, p, 1900, 1925) >= 0.75))
    put('fell_' + X, sum(1 for p in P if share(S, p, 2000, 2019) < share(S, p, 1900, 1925))); put('faded_' + X, sum(1 for p in P if tot(S, p, 2000, 2019) < tot(S, p, 1900, 1925)))
    put('left_' + X, '%.3f' % med([tot(S, p, 2000, 2019) / tot(S, p, 1900, 1925) for p in P]))
    pw = {p[0]: (sum(N[f] for f in p[2]), sum(N[f] for f in p[1])) for p in P}
    put('news_ahead_' + X, sum(1 for n in pw if pw[n][0] > pw[n][1])); put('news_above_' + X, sum(1 for p in P if sum(pw[p[0]]) > 0 and pw[p[0]][0] / sum(pw[p[0]]) > share(S, p, 1900, 1925)))
    put('news_strong_' + X, sum(1 for n in pw if sum(pw[n]) > 0 and pw[n][0] / sum(pw[n]) >= 0.75))
P = pairs(R + 'mended-pairs.csv'); S = J('books-mended.json')
for d in range(1800, 2020, 10): put('dec_%d' % d, lead(S, P, d, d + 9))
for a, b in ((1800, 1849), (1850, 1899), (1926, 1969), (1970, 1999)): put('st_%d_%d' % (a, b), lead(S, P, a, b))
for tag, fn in (('gb', 'books-mended-gb.json'), ('us', 'books-mended-us.json')):
    T = J(fn); put(tag + '_then', lead(T, P, 1900, 1925)); put(tag + '_now', lead(T, P, 2000, 2019))
T = J('books-mended-fiction.json'); put('fic_then', lead(T, P, 1900, 1925)); put('fic_m1', lead(T, P, 1926, 1969)); put('fic_m2', lead(T, P, 1970, 1999)); put('fic_now', lead(T, P, 2000, 2019))
put('left_7099', '%.3f' % med([tot(S, p, 1970, 1999) / tot(S, p, 1900, 1925) for p in P]))
for p in P:
    for tag, (a, b) in (('e', (1800, 1849)), ('t', (1900, 1925)), ('m', (1926, 1969)), ('n', (2000, 2019))): put('s_%d_%s' % (p[0], tag), hu(100 * share(S, p, a, b)))
p2 = [p for p in P if p[0] == 2][0]; put('first_lead_2', next(d for d in range(1800, 2020, 10) if (share(S, p2, d, d + 9) or 0) > 0.5))
for n in (14, 3):
    p = [q for q in P if q[0] == n][0]; put('ratio_%d' % n, '%.1f' % (tot(S, p, 2000, 2019) / tot(S, p, 1900, 1925)))
put('best_before_1900', sum(1 for p in P if max(range(1800, 2020, 10), key=lambda d: tot(S, p, d, d + 9)) < 1900))
W = list(csv.DictReader(open(R + 'wider-pairs.csv', encoding='utf-8'))); S = J('books-wider.json')
def wsh(r, a, b):
    a = max(a, 1800)
    if b > 2019 or b < a: return None, 0
    w = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['wrong_frags'].split('|')) / (b - a + 1); t = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['right_frags'].split('|')) / (b - a + 1)
    return (None if w + t == 0 else w / (w + t)), w + t
D = []
for r in W:
    F = int(r['first_year']); sa, ta = wsh(r, F - 20, F - 1); sb, tb = wsh(r, F - 60, F - 41); sn, tn = wsh(r, 2000, 2019); D.append(dict(r=r, n=int(r['n_lists']), kind=r['kind'], sa=sa, ta=ta, sb=sb, sn=sn, tn=tn))
at = [d for d in D if d['sa'] is not None]; put('w_at_k', sum(1 for d in at if d['sa'] > 0.5)); put('w_at_n', len(at))
many = [d for d in at if d['n'] >= 2]; one = [d for d in at if d['n'] == 1]; put('w_many_k', sum(1 for d in many if d['sa'] > 0.5)); put('w_many_n', len(many)); put('w_one_k', sum(1 for d in one if d['sa'] > 0.5)); put('w_one_n', len(one))
now = [d for d in D if d['sn'] is not None]; put('w_now_k', sum(1 for d in now if d['sn'] > 0.5)); put('w_now_n', len(now))
both = [d for d in D if d['sa'] is not None and d['sn'] is not None]; put('w_fell_k', sum(1 for d in both if d['sn'] < d['sa'])); put('w_fell_n', len(both))
had = [d for d in D if d['ta'] > 0]; put('w_faded_k', sum(1 for d in had if d['tn'] < d['ta'])); put('w_faded_n', len(had)); put('w_left', '%.3f' % med([d['tn'] / d['ta'] for d in had]))
put('w_recast', '%.3f' % med([d['sa'] for d in at if d['kind'] in ('recast', 'cut')])); put('w_word', '%.3f' % med([d['sa'] for d in at if d['kind'] == 'word']))
bf = [d for d in D if d['sa'] is not None and d['sb'] is not None]; put('w_rise_k', sum(1 for d in bf if d['sa'] > d['sb'])); put('w_rise_n', len(bf))
for o, nm in zip(range(-80, 101, 20), ('m100', 'm80', 'm60', 'm40', 'm20', 'p0', 'p20', 'p40', 'p60', 'p80')):
    sh = [wsh(r, int(r['first_year']) + o - 20, int(r['first_year']) + o - 1)[0] for r in W]; sh = [s for s in sh if s is not None]; put('c_' + nm, hu(100 * sum(1 for s in sh if s > 0.5) / len(sh)))
import sys
out = sys.argv[1] if len(sys.argv) > 1 else R + 'referee/my-answers.txt'      # while the referee's recount is being made my answers are kept outside its folder
open(out, 'w').write('\n'.join(A) + '\n'); print('%d answers of mine written to %s' % (len(A), out))
