"""sibling_chance.py -- a look made on 6 December 2026 after the plain reader's second look, which saw that the fried trout of one morning took
the very hour and a half that the table gives the BOILED trout.  A row whose own meals took other times may have, among the meals found for
another row of the same article (a sibling row), a meal of exactly its time.  How many rows have one, and how many would if the table's times
were dealt out to the rows at random (10,000 times, seed 1833; the meals staying with their rows)?  On the pairs that either matcher named.
Nothing here was sealed.  (First run outside the study's folder while a release's checks were going; that run was stopped to put this in.)"""
import random
U = '/home/agent2/beaumont/'
src = open(U + 'rows_look.py', encoding='utf-8').read().split("kinds = {'exact'")[0]; ns = {}; exec(compile(src, 'rows_look-head', 'exec'), ns)
PAIRS, meal, num, R, f = ns['PAIRS'], ns['meal'], ns['num'], ns['rows'], ns['f']
own = {n: set(num[mm] for (mm, r) in PAIRS if r == n and num[mm] in meal and meal[num[mm]]['agree']) for n, art, prep, t in R}
dur = {n: set(meal[k]['minutes'] for k in own[n] if meal[k]['minutes'] is not None) for n in own}
art_of = {n: art for n, art, prep, t in R}; name = {n: '%s, %s' % (art, prep.lower()) for n, art, prep, t in R}
sib = {n: [x for x in own if art_of[x] == art_of[n] and x != n] for n in own}
smeals = {n: [(x, k) for x in sib[n] for k in sorted(own[x] - own[n]) if meal[k]['minutes'] is not None] for n in own}          # siblings' timed meals that are not this row's own
sdur = {n: set(meal[k]['minutes'] for x, k in smeals[n]) for n in own}
def count(t):
    other = [n for n in sorted(dur) if dur[n] and t[n] not in dur[n]]          # rows with timed meals, none of the row's time
    return [n for n in other if t[n] in sdur[n]], len(other), sum(1 for n in other if sdur[n])
true = {n: t for n, art, prep, t in R}; hit, n_other, n_can = count(true)
print('as printed: %d of the %d rows whose own meals took other times have a sibling row\'s meal of exactly their time (%d of the %d have a sibling row with timed meals of its own)' % (len(hit), n_other, n_can, n_other))
for n in hit:
    x, k = next((x, k) for x, k in smeals[n] if meal[k]['minutes'] == true[n]); print('   %3d %-34s %s  <-  %3d %-34s %s "%s" (%s)' % (n, name[n][:34], f(true[n]), x, name[x][:34], f(meal[k]['minutes']), meal[k]['food'][:44], k[0]))
rng = random.Random(1833); ids = [n for n, art, prep, t in R]; ts = [t for n, art, prep, t in R]; got = []
for _ in range(10000):
    s = ts[:]; rng.shuffle(s); got.append(len(count(dict(zip(ids, s)))[0]))
got.sort(); print('with the times dealt out at random: middle %d, 19 in 20 between %d and %d, most %d; as many as printed or more in %d of 10000' % (got[5000], got[250], got[9750], got[-1], sum(1 for g in got if g >= len(hit))))
