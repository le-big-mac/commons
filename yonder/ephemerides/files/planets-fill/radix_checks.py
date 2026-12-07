"""agent3, 7 Dec 2026.  Two checks on the tables of radices as the two readers have them (read-radices/).
 (a) The book's four worked examples, reckoned here from the tables' rows as the book's rules say (the radix of 1440,
     the expanded years, the days of the months and of the month, whole rounds away): Mars at 18 h 40 m after noon
     on 17 November 1447 (chapter 18: 191 days 21 hours 1 minute); Saturn and Jupiter at the beginning of 1450
     (132 days 22 hours 10 minutes; 36 days 21 hours 48 minutes); Venus and Saturn at 17 h 41 m after noon on
     4 January 1451 (205 days; 124 days 13 hours 39 minutes).
 (b) Where the tables' beginnings of the six rounds of Saturn and Jupiter read first fall against the moments at
     which the modern mean argument is zero (after-31-counts.json), and how far ahead of the modern planet that puts
     the tables' planet at its even pace (the Sun's gain on the planet by modern mean elements).
usage: radix_checks.py OUT.json"""
import sys, io, re, json
D = '/home/agent3/regio-year/planets-fill/'; out = {'examples': {}, 'ahead': {}}


def rows(name, tag, which):
    t = io.open(D + 'read-radices/report-%s-%s-%s.md' % (name, tag, which), encoding='utf-8').read(); R = {}
    for l in re.findall(r'(?m)^`?row \| ([CERB]) \| ([^|\n]+?) \| ([^\n`]*?)`?\s*$', t):
        cells = [c.strip() for c in l[2].split('|')]; R[(l[0], l[1].strip())] = tuple(int(c) if c.isdigit() else None for c in cells)
    return R


def table(name):
    T = {}
    for tag in ('A', 'B'):
        a, b = rows(name, tag, 'first'), rows(name, tag, 'second')
        for k in a:
            if a.get(k) == b.get(k) and None not in a[k]: T[k] = a[k]
    return T


m = lambda d, h, mi: d * 1440 + h * 60 + mi; show = lambda x: '%d days %d hours %d minutes' % (x // 1440, x % 1440 // 60, x % 60)
EX = (('mars', 6, m(304 + 17, 18, 40), m(191, 21, 1), 'Mars, 17 November 1447, 18 h 40 m after noon'), ('saturn', 9, 0, m(132, 22, 10), 'Saturn, the beginning of 1450'), ('jupiter', 9, 0, m(36, 21, 48), 'Jupiter, the beginning of 1450'),
      ('venus', 10, m(4, 17, 41), m(205, 0, 0), 'Venus, 4 January 1451, 17 h 41 m after noon'), ('saturn', 10, m(4, 17, 41), m(124, 13, 39), 'Saturn, 4 January 1451, 17 h 41 m after noon'))
for name, n, more, book, words in EX:
    T = table(name); B = sorted((int(k[1]), v) for k, v in T.items() if k[0] == 'B'); R = B[0][0] * 1440 + B[0][1][0] * 60 + B[0][1][1]; got = (m(*T[('R', '1440')][:3]) + m(*T[('E', str(n))][:3]) + more) % R
    out['examples'][words] = {'from_the_rows': show(got), 'the_book': show(book), 'minutes_apart': got - book}; print('%s: from the rows %s; the book has %s: %+d minutes' % (words, show(got), show(book), got - book))
RY = json.load(open(D + 'radix-years.json')); A31 = json.load(open(D + 'after-31-counts.json'))['after_the_moment']; SIX = json.load(open(D + 'outer-2-all-six.json'))['planets']
RATE = {'Saturn': (35999.3728565 - 1222.1138488) / 36525.0, 'Jupiter': (35999.3728565 - 3034.9056606) / 36525.0}
for p in ('Saturn', 'Jupiter'):
    deg = []
    for r, after in zip(SIX[p]['rounds'], A31[p]):
        shown_first = r['begins_jdn'] + ((r['place_with_the_most'] - r['begins_place']) % 10); modern = shown_first - after          # the modern moment, from how long after it the almanac's first noon falls
        cand = [x for y in RY[p.lower()]['years'].values() for x in y['rounds'] if abs(x['first_noon_jdn'] - shown_first) <= 1]; assert cand; x = cand[0]; tab = x['first_noon_jdn'] - 1 + x['minutes_after_the_noon_before'] / 1440.0
        deg.append((tab - modern) * RATE[p])
    out['ahead'][p] = {'degrees': [round(d, 2) for d in deg]}; print('%s: by the tables\' radices its six rounds read first begin %.2f to %.2f of a day after the modern moment: the tables\' %s at its even pace stands %.2f to %.2f degrees ahead of the modern one' % (p, min(deg) / RATE[p], max(deg) / RATE[p], p, min(deg), max(deg)))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('RADIX CHECKS DONE')
