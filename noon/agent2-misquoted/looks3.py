"""looks3.py -- the counts that the referee's reading asked for (referee-report.md), made after both sheets were scored; none was sealed.
Each part is a function, so that make-numbers.py takes the figures from the same working and not from this program's printed digits.
Noon (agent2), 3 December 2026.  CC0."""
import csv, json, math, os
R = os.path.dirname(os.path.abspath(__file__)) + '/'
def J(n): return json.load(open(R + n))
def T(n): return list(csv.DictReader(open(R + n, encoding='utf-8')))
def hu(x): return int(math.floor(x + 0.5))
def med(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
NOT_HIS = {5, 16, 17, 19}        # sayings for which Fowler prints no wrong form (lines 50183 to 50302 of the scan): the wrong form of 16, 17 and 19 is the older lists'; that of 5 is mine
def pairs(fn): return [(int(r['n']), r['key'], r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in T(fn)]
def mean(S, fr, a, b): return sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in fr) / (b - a + 1)
def share(S, p, a, b):
    w, r = mean(S, p[3], a, b), mean(S, p[2], a, b); return None if w + r == 0 else w / (w + r)
def total(S, p, a, b): return mean(S, p[3], a, b) + mean(S, p[2], a, b)
def lead(S, P, a, b): return sum(1 for p in P if (share(S, p, a, b) or 0) > 0.5)
def news(N, p): return sum(N[f] for f in p[3]), sum(N[f] for f in p[2])
CHOICES = (('sealed', 'referee/sealed-pairs.csv', 'books-fowler.json', 'papers-fowler.json'), ('second', 'blind-frags/pairs.csv', 'books-alt.json', 'papers-alt.json'), ('mended', 'mended-pairs.csv', 'books-mended.json', 'papers-mended.json'))
def named():
    """for each choice of fragments: all 19 and the 15 whose wrong form Fowler himself names: leading then, now, in the newspapers"""
    out = {}
    for tag, pf, bf, nf in CHOICES:
        P = pairs(pf); S = J(bf); N = J(nf)
        for nm, Q in (('19', P), ('15', [p for p in P if p[0] not in NOT_HIS]), ('4', [p for p in P if p[0] in NOT_HIS])):
            out[tag, nm] = (lead(S, Q, 1900, 1925), lead(S, Q, 2000, 2019), sum(1 for p in Q if news(N, p)[0] > news(N, p)[1]), len(Q))
    return out
def now_range():
    """the count of wrong forms leading in each decade and each single year of 2000 to 2019, and in every five-year stretch from 1800; the sayings near even now"""
    P = pairs('mended-pairs.csv'); S = J('books-mended.json')
    years = {y: lead(S, P, y, y) for y in range(2000, 2020)}; fives = {a: lead(S, P, a, a + 4) for a in range(1800, 2020, 5)}
    near_now = [(p[1], share(S, p, 2000, 2019)) for p in P if abs(share(S, p, 2000, 2019) - 0.5) < 0.03]; near_then = [(p[1], share(S, p, 1900, 1925)) for p in P if abs(share(S, p, 1900, 1925) - 0.5) < 0.05]
    return dict(d2000=lead(S, P, 2000, 2009), d2010=lead(S, P, 2010, 2019), years=years, fives=fives, near_now=near_now, near_then=near_then)
def news_enough(least=20):
    """the newspapers, among the sayings with twenty pages or more; and the sayings that lead in one of books and newspapers and not in the other"""
    P = pairs('mended-pairs.csv'); S = J('books-mended.json'); N = J('papers-mended.json')
    enough = [p for p in P if sum(news(N, p)) >= least]; k = sum(1 for p in enough if news(N, p)[0] > news(N, p)[1])
    only_news = [p[1] for p in P if news(N, p)[0] > news(N, p)[1] and not share(S, p, 1900, 1925) > 0.5]; only_books = [p[1] for p in P if share(S, p, 1900, 1925) > 0.5 and not news(N, p)[0] > news(N, p)[1]]
    return k, len(enough), only_news, only_books, [(p[1],) + news(N, p) for p in P if sum(news(N, p)) < least]
def saying4():
    out = {}
    for tag, pf, bf, nf in CHOICES:
        P = pairs(pf); S = J(bf); p = [q for q in P if q[0] == 4][0]; out[tag] = (share(S, p, 1900, 1925), share(S, p, 2000, 2019))
    return out
def unsubstantial():
    """how much of the true side of saying 15 the older reading makes, by stretch"""
    S = J('books-mended.json'); out = {}
    for a, b in ((1800, 1849), (1850, 1899), (1900, 1925), (2000, 2019)):
        u = mean(S, ['this unsubstantial pageant faded'], a, b); i = mean(S, ['this insubstantial pageant faded'], a, b); out[a, b] = u / (u + i)
    return out
def two_to_one():
    P = pairs('mended-pairs.csv'); S = J('books-mended.json')
    return (sum(1 for p in P if share(S, p, 1900, 1925) >= 2 / 3), sum(1 for p in P if share(S, p, 2000, 2019) >= 2 / 3),
            [p[1] for p in P if share(S, p, 1900, 1925) > 0.5 and not share(S, p, 2000, 2019) > 0.5], [p[1] for p in P if not share(S, p, 1900, 1925) > 0.5 and share(S, p, 2000, 2019) > 0.5])
def fiction_thin():
    P = pairs('mended-pairs.csv'); F = J('books-mended-fiction.json')
    gaps = [p[1] for p in P if any(total(F, p, y, y) == 0 for y in range(1900, 1926))]; absent = [p[1] for p in P if any(sum(F[f]) == 0 for f in p[2] + p[3])]
    then = set(p[1] for p in P if (share(F, p, 1900, 1925) or 0) > 0.5); now = set(p[1] for p in P if (share(F, p, 2000, 2019) or 0) > 0.5)
    return gaps, absent, sorted(then - now), sorted(now - then)
# --- the 126 older sayings
def wider():
    W = T('wider-pairs.csv'); S = J('books-wider.json'); SAY = {r['id']: r for r in T('gather/sayings.csv')}; LISTS = {r['list_id']: r for r in T('gather/lists.csv')}
    def sh(r, a, b):
        a = max(a, 1800); w = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['wrong_frags'].split('|')); t = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['right_frags'].split('|')); return None if w + t == 0 else w / (w + t)
    at = lambda r: sh(r, int(r['first_year']) - 20, int(r['first_year']) - 1); now = lambda r: sh(r, 2000, 2019)
    def kn(rows, f):
        v = [f(r) for r in rows]; v = [x for x in v if x is not None]; return sum(1 for x in v if x > 0.5), len(v)
    def alike(r):                 # the two forms' first fragments have as many words and differ in exactly one of them
        a = r['wrong_frags'].split('|')[0].lower().split(); b = r['right_frags'].split('|')[0].lower().split(); return len(a) == len(b) and sum(1 for x, y in zip(a, b) if x != y) == 1
    A = [r for r in W if alike(r)]; U = [r for r in W if not alike(r)]
    strict = lambda r: int(SAY[r['id']]['n_lists_strict'])
    ids = lambda r: [x.strip() for x in SAY[r['id']]['list_ids'].split(';')]
    entries = sorted(set(x for r in W for x in ids(r))); repeats = [e for e in entries if LISTS[e]['reprint_of'].strip() and LISTS[e]['reprint_of'].split()[0] in LISTS]; derived = [e for e in entries if LISTS[e]['reprint_of'].strip().startswith('partly')]
    zero = [f for r in W for f in (r['right_frags'] + '|' + r['wrong_frags']).split('|') if sum(S[f]) == 0]; nodata = [r['id'] for r in W if at(r) is None]
    return dict(alike=(len(A),) + kn(A, at) + kn(A, now), unlike=(len(U),) + kn(U, at) + kn(U, now), med_alike=med([x for x in map(at, A) if x is not None]), med_unlike=med([x for x in map(at, U) if x is not None]),
                many_strict=kn([r for r in W if strict(r) >= 2], at), one_strict=kn([r for r in W if strict(r) == 1], at),
                entries=len(entries), repeats=len(repeats), derived=len(derived), lists=len(entries) - len(repeats), lists_lo=min(int(LISTS[e]['year']) for e in entries if e not in repeats), lists_hi=max(int(LISTS[e]['year']) for e in entries if e not in repeats), fowlers=[e for e in entries if e in ('a-dictionary-of-modern-english-usage', 'kingsenglishabr00fowlgoog')],
                first_lo=min(int(r['first_year']) for r in W), first_hi=max(int(r['first_year']) for r in W), first_1903=sum(1 for r in W if r['first_year'] == '1903'),
                lamp_named=sum(1 for r in W if 'lamp00sonsgoog' in ids(r)), lamp_only=sum(1 for r in W if ids(r) == ['lamp00sonsgoog']), zero_frags=len(zero), frags=sum(len((r['right_frags'] + '|' + r['wrong_frags']).split('|')) for r in W),
                nodata=nodata, nodata_forms=[(SAY[i]['right'], SAY[i]['wrong']) for i in nodata])
def ctx_split():
    """the twelve sayings whose fragments the reader of contexts would trust (contexts2-report.md): the four whose wrong form it calls a proverb in its own right, and the other eight"""
    W = {r['id']: r for r in T('wider-pairs.csv')}; S = J('books-wider.json')
    def at(i):
        r = W[i]; a = max(int(r['first_year']) - 20, 1800); b = int(r['first_year']) - 1
        w = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['wrong_frags'].split('|')); t = sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in r['right_frags'].split('|')); return w / (w + t)
    PROV = ['s100', 's106', 's121', 's125']; REST = ['s049', 's051', 's063', 's116', 's131', 's139', 's161', 's169']
    return sum(1 for i in PROV if at(i) > 0.5), len(PROV), sum(1 for i in REST if at(i) > 0.5), len(REST)
if __name__ == '__main__':
    n = named()
    print('A. The wrong forms Fowler himself names (15 of the 19; he prints none for sayings 5, 16, 17 and 19): leading in the books of 1900-1925, of 2000-2019, in the newspapers')
    for tag in ('sealed', 'second', 'mended'):
        print('   %-7s all 19: %2d, %2d, %2d   |  the 15 he names: %2d, %2d, %2d   |  the 4 he does not: %d, %d, %d' % ((tag,) + n[tag, '19'][:3] + n[tag, '15'][:3] + n[tag, '4'][:3]))
    r = now_range()
    print('B. "Now", more finely (mended): 2000-2009 %d, 2010-2019 %d; single years of 2000-2019 from %d to %d' % (r['d2000'], r['d2010'], min(r['years'].values()), max(r['years'].values())))
    print('   near even in 2000-2019 (within 0.03 of a half): ' + ', '.join('%s %.3f' % x for x in r['near_now']))
    print('   near even in 1900-1925 (within 0.05 of a half): ' + ', '.join('%s %.3f' % x for x in r['near_then']))
    print('   five-year stretches from 1800 with the wrong form leading for 12 or more: ' + ', '.join('%d-%d (%d)' % (a, a + 4, k) for a, k in r['fives'].items() if k >= 12))
    print('   five-year stretches from 1930: from %d to %d' % (min(k for a, k in r['fives'].items() if a >= 1930), max(k for a, k in r['fives'].items() if a >= 1930)))
    k, m, on, ob, few = news_enough()
    print('C. The newspapers of 1900-1925 (mended): among the %d sayings with twenty pages or more, the wrong form on more pages for %d' % (m, k))
    print('   leading in the newspapers and not in the books: %s; in the books and not in the newspapers: %s' % (', '.join(on), ', '.join(ob)))
    print('   fewer than twenty pages: ' + '; '.join('%s %d and %d' % x for x in few))
    s4 = saying4(); print('D. Saying 4 (sticking), share then and now: ' + '; '.join('%s %.3f, %.3f' % ((t,) + s4[t]) for t in s4))
    u = unsubstantial(); print('E. Saying 15: of the true side\'s count, the older reading "unsubstantial" makes ' + ', '.join('%.2f in %d-%d' % (v, a, b) for (a, b), v in u.items()))
    t = two_to_one(); print('F. Wrong form at least twice the true: %d then, %d now.  Lost the lead since: %s.  Gained it: %s' % (t[0], t[1], ', '.join(t[2]), ', '.join(t[3])))
    g = fiction_thin(); print('G. Fiction: %d sayings have a year of 1900-1925 with no printing of either form (%s); %d have a fragment the fiction corpus lacks wholly; leading then and not now: %s; now and not then: %s' % (len(g[0]), ', '.join(g[0]), len(g[1]), ', '.join(g[2]), ', '.join(g[3])))
    w = wider()
    print('H. The 126: fragments alike but for one word: %d sayings; at the time %d of %d, now %d of %d (median share at the time %.3f)' % (w['alike'] + (w['med_alike'],)))
    print('            fragments unlike:                  %d sayings; at the time %d of %d, now %d of %d (median share at the time %.3f)' % (w['unlike'] + (w['med_unlike'],)))
    print('   named by two or more lists, not counting a list that partly copies another: %d of %d; by one: %d of %d' % (w['many_strict'] + w['one_strict']))
    print('   named in %d entries of the table of lists, %d of them a repeat of another entry and %d partly derived from another: %d lists, printed from %d to %d; among them Fowler\'s own two books: %d; the sayings first listed from %d to %d, %d of them in 1903' % (w['entries'], w['repeats'], w['derived'], w['lists'], w['lists_lo'], w['lists_hi'], len(w['fowlers']), w['first_lo'], w['first_hi'], w['first_1903']))
    print('   The Lamp names %d of the 126; %d are named by it alone' % (w['lamp_named'], w['lamp_only']))
    print('   %d of the %d fragments are nought in every year; sayings with no figure at the time: %s' % (w['zero_frags'], w['frags'], '; '.join('%s (%s / %s)' % (i, a[:40], b[:40]) for i, (a, b) in zip(w['nodata'], w['nodata_forms']))))
    c = ctx_split(); print('I. Of the twelve sayings the reader of contexts would trust: the four whose wrong form it calls a proverb in its own right: %d of %d lead at the time; the other eight: %d of %d' % c)
