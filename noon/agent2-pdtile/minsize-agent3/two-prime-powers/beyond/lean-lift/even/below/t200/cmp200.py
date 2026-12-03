# cmp200.py -- test (5): my numbers against the plan's (plan-tail/table-a.tsv and its two printed numbers),
# and the reason for every difference, by forming the table again with the plan's own two choices:
#   (s) the start of T26 (II): b(18..23) of T24's "Given", b(24) = 3206110, os the smaller of T24's and the rule's;
#   (n) sa's table AS RETURNED (np-star.as-returned.tsv) in the place of its final table.
import re, time
import inputs200, core200

PL = inputs200.BASE + '/below/plan-tail/'
given = inputs200.t24_given()
star, circ = inputs200.sa_rows()
U = {}
for line in open('u-odd.tsv').read().split('\n')[1:]:
    if line:
        f = line.split('\t')
        U[int(f[0])] = int(f[1])

# the plan's table
pe, po = {}, {}
for line in open(PL + 'table-a.tsv', encoding='utf-8').read().split('\n'):
    if not line or line.startswith('#'):
        continue
    f = line.split('\t')
    if len(f) == 19:
        pe[int(f[0])] = {'rows': int(f[1]), 'NP': int(f[2]), 'top': f[4], 'X': int(f[9]), 'share': f[10], 'closes': f[11]}
    else:
        assert len(f) == 11
        po[int(f[0])] = {'rows': int(f[1]), 'U': int(f[2]), 'b': int(f[4]), 'bat': f[6], 'os': int(f[8]), 'osat': f[10]}
print('the plan\'s table-a.tsv: even sizes %d to %d, odd sizes %d to %d' % (min(pe), max(pe), min(po), max(po)))
ptxt = open(PL + 'plan-tail.md', encoding='utf-8').read()
m_ = re.findall(r'X\(40\) = (\d+), X\(100\) = (\d+) \(choice \(a\)', ptxt)
assert len(m_) == 1
p40, p100 = int(m_[0][0]), int(m_[0][1])
assert pe[40]['X'] == p40 and pe[100]['X'] == p100
print('the plan\'s two printed numbers stand in its table: X(40) = %d, X(100) = %d' % (p40, p100))

# sa's table as returned
lines = open(inputs200.BASE + '/below/sa/np-star.as-returned.tsv', encoding='utf-8').read().rstrip('\n').split('\n')
head = lines[0].split('\t')
ret = {}
for l in lines[1:]:
    f = l.split('\t')
    ret[int(f[head.index('m')])] = int(f[head.index('NP*(m)')])
assert sorted(ret) == list(range(10, 201, 2))
dif = [m for m in range(26, 201, 2) if ret[m] != star[m]]
print('sa\'s NP*(m) as returned differs from its final NP*(m) at %d of the 88 even sizes 26 to 200: %s' % (len(dif), dif))
print('   as returned is larger at: %s; smaller at: %s' % ([m for m in dif if ret[m] > star[m]], [m for m in dif if ret[m] < star[m]]))
print('   as returned / final at 36, 40, 100, 200: ' + ', '.join('%d: %d / %d' % (m, ret[m], star[m]) for m in (36, 40, 100, 200)))
print('the plan\'s column NP, 26 to 200: equal to sa as returned at %d sizes, to sa final at %d sizes (of 88)' % (
    sum(pe[m]['NP'] == ret[m] for m in range(26, 201, 2)), sum(pe[m]['NP'] == star[m] for m in range(26, 201, 2))))
print('the plan\'s column U, 25 to 199: equal to my U(r) at %d of 88 odd sizes' % sum(po[r]['U'] == U[r] for r in range(25, 200, 2)))

t26 = open(inputs200.F_T26, encoding='utf-8').read()
b24 = re.findall(r'\(4-II\) b\(24\) = (\d+), in the coordinator', t26)
assert len(b24) == 1
b24 = int(b24[0])


def compare(name, res, lo_even):
    dx = [m for m in range(lo_even, 201, 2) if res[m]['X'] != pe[m]['X']]
    db = [r for r in range(25, 200, 2) if res[r]['b'] != po[r]['b']]
    do = [r for r in range(25, 200, 2) if res[r]['os'] != po[r]['os']]
    dt = [m for m in range(lo_even, 201, 2) if str(res[m]['toprow']) != pe[m]['top']]
    dn = [m for m in range(lo_even, 201, 2) if res[m]['rows'] != pe[m]['rows']] + [r for r in range(25, 200, 2) if res[r]['rows'] != po[r]['rows']]
    print('%s:' % name)
    print('   X(m) differs from the plan\'s at %d of the %d even sizes %d to 200%s' % (
        len(dx), len(range(lo_even, 201, 2)), lo_even, (': ' + str(dx[:8]) + (' ...' if len(dx) > 8 else '')) if dx else ''))
    if dx:
        big = [m for m in dx if res[m]['X'] > pe[m]['X']]
        print('   mine larger at %d sizes (%s), mine smaller at %d sizes (%s)' % (
            len(big), ('%d to %d' % (min(big), max(big))) if big else '-', len(dx) - len(big),
            ('%d to %d' % (min(set(dx) - set(big)), max(set(dx) - set(big)))) if len(dx) > len(big) else '-'))
        for m in (40, 100):
            print('   X(%d): mine %d, the plan\'s %d, mine minus the plan\'s %d (%.3g of it)' % (
                m, res[m]['X'], pe[m]['X'], res[m]['X'] - pe[m]['X'], (res[m]['X'] - pe[m]['X']) / pe[m]['X']))
    print('   b(r) differs at %d of 88 odd sizes, os(r) at %d of 88; the largest row differs at %d even sizes %s; '
          'numbers of rows differ at %d sizes' % (len(db), len(do), len(dt), dt[:12], len(dn)))
    return dx, db, do


t0 = time.time()
r1 = core200.recursion(given, star, U, 200, near=False)
d1 = compare('(1) MY STATEMENT (I*): start at eighteen as T26 (I), sa final', r1, 26)
r2 = core200.recursion(given, star, U, 200, near=False, form='II', b24=b24, start=25)
d2 = compare('(2) start of T26 (II) (b(18..24) given, b(24) = %d), sa final' % b24, r2, 26)
r3 = core200.recursion(given, ret, U, 200, near=False, form='II', b24=b24, start=25)
d3 = compare('(3) start of T26 (II), sa AS RETURNED: the plan\'s own choices', r3, 26)
r4 = core200.recursion(given, ret, U, 200, near=False)
d4 = compare('(4) start at eighteen as T26 (I), sa AS RETURNED', r4, 26)
print('with the plan\'s two choices my program gives the plan\'s whole column X (26 to 200), b and os (25 to 199): %s' % (
    'YES' if not (d3[0] or d3[1] or d3[2]) else 'NO'))
# the two causes one by one, at 40 and 100
for m in (40, 100):
    print('X(%d): (I*) %d; with the start of (II) %d (difference %d); with sa as returned %d (difference %d); with both %d = the plan\'s %d: %s' % (
        m, r1[m]['X'], r2[m]['X'], r2[m]['X'] - r1[m]['X'], r4[m]['X'], r4[m]['X'] - r1[m]['X'], r3[m]['X'], pe[m]['X'], r3[m]['X'] == pe[m]['X']))
same12 = [m for m in range(26, 201, 2) if r1[m]['X'] == r2[m]['X']]
print('sizes 26 to 200 where the start alone changes nothing in X: %s' % (same12 if len(same12) < 30 else len(same12)))
same14 = [m for m in range(26, 201, 2) if r1[m]['X'] == r4[m]['X']]
print('sizes 26 to 200 where sa\'s revision alone changes nothing in X: %s' % same14)
print('closing with the plan\'s choices at every even size 26 to 200: %s; seconds %.1f' % (all(r3[m]['closes'] for m in range(26, 201, 2)), time.time() - t0))
