"""reach_look.py -- a look made after the score, from the text's side: of the places where the word "pkt" or "packet" stands (not after a
number), at how many did the pattern find a price, and what stands after the word at the others?  The forms are printed by era with digits
shown as 9, so that a price the machine garbled in ONE way (a 5 read as S, a c read as another letter) shows as a common form."""
import collections, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'
ERAS = ((1890, 1904), (1906, 1918), (1920, 1936), (1938, 1950))
S5 = re.compile(r'[\s.,:;]{0,30}?[Ss§] ?(?:cts?|ets?|cents?|[c¢])(?![A-Za-z])')          # "Pkt. Sc": a 5 read as S
NOSIGN = re.compile(r'[\s.,:;]{0,30}?(\d{1,3})(?![\d$])')          # "Pkt. 5 Oz." or "Pkt. 10; oz. 25": a number with no sign of cents
DOLLAR = re.compile(r'[\s.,:;]{0,30}?\$ ?\d')
tot = collections.Counter(); print('era | places of the word (not after a number) | a price found | a number with no sign of cents | "S" before the sign of cents | a price in dollars | other')
allrows = []
for a, b in ERAS:
    c = collections.Counter(); forms = collections.Counter(); nosign = collections.Counter()
    for y in range(a, b + 1, 2):
        k = 0
        for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'):
            i, code, size, n = l.rstrip('\n').split('\t')
            if code != '200' or int(n) < 30 or k >= 10: continue
            k += 1; flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); found = {p for p, v in P.units(flat)}
            for m in P.PK.finditer(flat):
                if P.NUMWORD.search(flat[max(0, m.start() - 22):m.start()].rstrip(' -')): continue
                c['all'] += 1
                if m.start() in found: c['price'] += 1; continue
                t = flat[m.end():m.end() + 40]
                if S5.match(t): c['S'] += 1
                elif DOLLAR.match(t): c['dollar'] += 1
                elif NOSIGN.match(t): c['nosign'] += 1; nosign[NOSIGN.match(t).group(1)] += 1
                else: c['other'] += 1; forms[re.sub(r'\d', '9', re.sub(r'^[\s.,:;]+', '', t))[:9]] += 1
    c['other'] = c['all'] - c['price'] - c['S'] - c['dollar'] - c['nosign']
    print('%d-%d | %6d | %6d (%2.0f in 100) | %5d (%4.1f) | %4d (%4.1f) | %4d | %5d (%4.1f)' % (a, b, c['all'], c['price'], 100 * c['price'] / c['all'], c['nosign'], 100 * c['nosign'] / c['all'], c['S'], 100 * c['S'] / c['all'], c['dollar'], c['other'], 100 * c['other'] / c['all']))
    allrows.append((a, b, forms.most_common(14), nosign.most_common(8))); tot.update(c)
print('IN ALL: %d places; a price found at %d (%.0f in 100); a number with no sign of cents at %d (%.1f in 100); an S before the sign of cents at %d (%.1f in 100); a price in dollars at %d; other %d (%.1f in 100)' % (tot['all'], tot['price'], 100 * tot['price'] / tot['all'], tot['nosign'], 100 * tot['nosign'] / tot['all'], tot['S'], 100 * tot['S'] / tot['all'], tot['dollar'], tot['other'], 100 * tot['other'] / tot['all']))
for a, b, f, ns in allrows:
    print('%d-%d: the numbers with no sign of cents: %s' % (a, b, ', '.join('%s x%d' % kv for kv in ns))); print('   the commonest other forms after the word: ' + ' | '.join('%s x%d' % kv for kv in f))
