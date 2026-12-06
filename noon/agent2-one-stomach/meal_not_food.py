"""meal_not_food.py -- a look made on 6 December 2026 AFTER the plain reader's report, because of its last remark: "almost any food eaten at
his ordinary meals would come out near three and three-quarter hours, because the clock is timing the meal, not the food."  Nothing here was
sealed beforehand.  It asks three things of the pairs that either matcher named (join.py):
 1. how long the book's timed meals took, all together, the mixed ones and those of one article;
 2. for the rows with three or more timed meals: how far apart the rows' averages lie, against how far apart the table's times for the same
    rows lie; and whether a row with a longer time in the table has meals that took longer (Spearman's rank correlation, with the table's
    times dealt anew to the same rows 20,000 times);
 3. the same for groups of rows that share exactly the same meals;
 4. and the same with one unit for each article of diet (sibling rows of one article, such as salted pork raw, stewed, broiled, fried and
    boiled, draw on one pool of meals, so the rows are not independent)."""
import random, re, statistics as st
U = '/home/agent2/beaumont/'
rd = lambda p: [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#')]
hm = lambda t: int(t.split(':')[0]) * 60 + int(t.split(':')[1]); f = lambda m: '%d:%02d' % (int(m + 0.5) // 60, int(m + 0.5) % 60)
rows = [(int(e[0]), e[2], e[3], hm(e[4])) for e in rd(U + 'table-1838.tsv') if e[4] != '-']
meal = {}
for m in rd(U + 'meals.tsv'):
    if m[5] in ('NONE', '') or m[6] in ('NONE', ''): continue
    fl = lambda s: set(x.strip() for x in s.split(',') if x.strip() not in ('-', ''))
    meal[(m[0], m[1])] = dict(agree=m[15] == 'yes', minutes=int(m[16]) if m[16] else None, mixed='mixed' in fl(m[11]) and 'mixed' in fl(m[12]), string='string' in fl(m[11]) or 'string' in fl(m[12]))
num = {n[0]: (n[1], n[2]) for n in rd(U + 'meal-numbers.tsv')}
ns_ = {}; exec(compile(open(U + 'join.py', encoding='utf-8').read(), 'join.py', 'exec'), ns_); PAIRS = ns_['pairs']('either')
timed = [m for m in meal.values() if m['agree'] and m['minutes'] is not None]
def say(name, xs): print('   %-58s %3d meals; average %s; the middle one %s; the middle half from %s to %s' % (name, len(xs), f(st.mean(xs)), f(st.median(xs)), f(st.quantiles(xs, n=4)[0]), f(st.quantiles(xs, n=4)[2])))
print('1. THE BOOK\'S TIMED MEALS (both readings agree on them; a time by the clock or in words)')
say('all', [m['minutes'] for m in timed]); say('eaten, of several things (both readers: mixed)', [m['minutes'] for m in timed if m['mixed'] and not m['string']])
say('eaten, of one article', [m['minutes'] for m in timed if not m['mixed'] and not m['string']]); say('put in on a string or in a bag', [m['minutes'] for m in timed if m['string']])
per = []
for n, art, prep, t in rows:
    ks = sorted(set(num[mm] for (mm, r) in PAIRS if r == n and num[mm] in meal and meal[num[mm]]['agree'] and meal[num[mm]]['minutes'] is not None))
    if len(ks) >= 3: per.append((n, art, prep, t, st.mean(meal[k]['minutes'] for k in ks), tuple(ks)))
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0.0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def rho(a, b):
    ra, rb = rank(a), rank(b); ma, mb = st.mean(ra), st.mean(rb); sa = sum((x - ma) ** 2 for x in ra) ** .5; sb = sum((y - mb) ** 2 for y in rb) ** .5
    return sum((x - ma) * (y - mb) for x, y in zip(ra, rb)) / (sa * sb) if sa and sb else 0.0
def look(title, units):
    T = [u[0] for u in units]; M = [u[1] for u in units]; r = rho(T, M); rng = random.Random(1833); hits = 0; N = 20000
    for _ in range(N):
        S = T[:]; rng.shuffle(S)
        if rho(S, M) >= r: hits += 1
    print('   %s: %d' % (title, len(units)))
    print('      the table\'s times for them: from %s to %s; average %s; standard deviation %d minutes' % (f(min(T)), f(max(T)), f(st.mean(T)), round(st.pstdev(T))))
    print('      their meals\' averages:      from %s to %s; average %s; standard deviation %d minutes' % (f(min(M)), f(max(M)), f(st.mean(M)), round(st.pstdev(M))))
    print('      the table below the meals\' average by more than a quarter of an hour: %d; above it by more: %d; within: %d' % (sum(1 for t, m in units if t < m - 15), sum(1 for t, m in units if t > m + 15), sum(1 for t, m in units if abs(t - m) <= 15)))
    print('      rank correlation of the table\'s time with the meals\' average: %.2f; as high or higher in %d of %d dealings of the same times to the same units' % (r, hits, N))
print(); print('2. ROWS WITH THREE OR MORE TIMED MEALS (pairs that either matcher named)')
look('rows', [(p[3], p[4]) for p in per])
grp = {}
for p in per: grp.setdefault(p[5], []).append(p)
print(); print('3. THE SAME, ONE UNIT FOR EACH SET OF MEALS (rows that draw on exactly the same meals count once, with the average of their times in the table)')
look('groups of rows with the same meals', [(st.mean(q[3] for q in g), g[0][4]) for g in grp.values()])
art = {}
for p in per: art.setdefault(p[1], []).append(p)
print(); print('4. ONE UNIT FOR EACH ARTICLE OF DIET (its rows\' times in the table averaged; the average of all the timed meals named for any of its rows)')
look('articles (groups of rows of one article)', [(st.mean(q[3] for q in g), st.mean(meal[k]['minutes'] for k in sorted(set(k for q in g for k in q[5])))) for g in art.values()])
print(); print('THE ROWS (the table\'s time | the average of the meals | how many timed meals)')
for p in sorted(per, key=lambda p: p[3]): print('   %3d %-30s %-11s %5s | %5s | %3d' % (p[0], p[1][:30], p[2][:11], f(p[3]), f(p[4]), len(p[5])))
