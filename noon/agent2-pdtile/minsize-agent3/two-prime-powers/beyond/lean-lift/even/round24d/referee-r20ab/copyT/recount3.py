# copy T: further looks at the second-run outputs (hypotheses as the statements word them)
import ast, collections
R = '/home/agent3/lean/lift-check/even/round24d/r20a/'
def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def loadout(fn): return [ast.literal_eval(l) for l in open(fn) if l.startswith('{')]
def loadin(fn):
    out = []
    for l in open(fn):
        l = l.strip()
        if not l or l.startswith('#'): continue
        lab, n, bs = [x.strip() for x in l.split('|')]
        out.append((lab, int(n), [int(x) for x in bs.split()]))
    return out
def row_order(B, n):
    j = 1
    while n % 3 ** j == 0:
        cl = collections.defaultdict(list)
        for x in B: cl[x % 3 ** j].append(x)
        if len(cl) > 1:
            parts = sorted(cl.values(), key=lambda c: -len(c))
            return j, parts[0], parts[1], parts[2]
        j += 1
def live_levels(B, n, p):
    out = []
    for l in range(1, vp(n, p) + 1):
        g = collections.defaultdict(set)
        for x in B: g[x % p ** (l - 1)].add(x % p ** l)
        if any(len(s) == p for s in g.values()): out.append(l)
    return out
def sizes(B, m): return sorted(collections.Counter(x % m for x in B).values(), reverse=True)
rows = []
for f in 'abcdefghi':
    for r, (lab, n, B) in zip(loadout(R + 'r2-fam-%s.txt.out' % f), loadin(R + 'r2-fam-%s.txt' % f)):
        r['fam'] = f; r['B'] = B; j0, r['C'], r['P'], r['Q'] = row_order(B, n); rows.append(r)
L = [r for r in rows if r.get('list5') == [6, 6, 4, 4, 4]]
al = [r for r in L if r['case'] == 'alpha']
# Lemma X7 (b+) as the statement words it: B one full group (6,4,4,4,2,2,2) at its first live level of 7, both pairs in its class of six, P (or P') a pair of equal elements
w = []
for r in al:
    if r.get('sizes7') == [6, 4, 4, 4, 2, 2, 2]:
        q = 7 ** r['l7']
        cls = collections.Counter(x % q for x in r['B'])
        inside = all(cls[x % q] == 6 for x in r['P'] + r['Q']) and len(set(x % q for x in r['P'] + r['Q'])) == 1
        if inside and (r['P'][0] == r['P'][1] or r['Q'][0] == r['Q'][1]): w.append(r)
print('(b+) as worded (one pair of equal elements is enough, any X_W):', len(w), '; S', sorted(set(r['S'] for r in w)), '; totals', sorted(set(r['total_out'] for r in w)), '; XW', sorted(set(r['XW'] for r in w)), '; with key b+:', sum(1 for r in w if 'b+' in r), '; exactly one pair equal:', sum(1 for r in w if (r['P'][0] == r['P'][1]) != (r['Q'][0] == r['Q'][1])))
print('    S > 7458:', sum(1 for r in w if r['S'] > 7458), '; total > 501578:', sum(1 for r in w if r['total_out'] > 501578))
ins = [r for r in al if r.get('sizes7') == [6, 4, 4, 4, 2, 2, 2]]
print('case alpha with B (6,4,4,4,2,2,2) at 7:', len(ins), 'S values', sorted(set(r['S'] for r in ins)), 'largest total', max(r['total_out'] for r in ins))
be = [r for r in L if r['case'] == 'beta']
print('case beta:', [(r['fam'], tuple(r['splitC']), r['total_out'], r['Z']) for r in be])
print('   case beta, C not (16,2,2): largest total', max(r['total_out'] for r in be if r['splitC'] != [16, 2, 2]), '(Theorem R24 (iii): 500598; the program asserts 500526)')
ml = [r for r in rows if len(live_levels(r['B'], r['n'], 7)) > 1]
print('multisets with more than one live level of 7 for B:', len(ml), [(r['fam'], r['n'], live_levels(r['B'], r['n'], 7), r.get('case'), r['XW']) for r in ml][:8])
tr = [r for r in al if r['XW'] > 31848]
print('lists of C modulo 7^l (l the first live level of 7 of C) where X_W > 31848:', dict(collections.Counter(tuple(sizes(r['C'], 7 ** live_levels(r['C'], r['n'], 7)[0])) if len(set(x % 7 ** (live_levels(r['C'], r['n'], 7)[0] - 1) for x in r['C'])) == 1 else 'C in more classes (shape B)' for r in tr)))
print('levels l (first live level of 7 of C) where X_W > 31848:', dict(collections.Counter(live_levels(r['C'], r['n'], 7)[0] for r in tr)))
u = [r for r in tr if r['P'][0] != r['P'][1] or r['Q'][0] != r['Q'][1]]
print('X_W > 31848 with a pair of two different elements:', [(r['fam'], r['label'][:50], [vp(abs(r['P'][0] - r['P'][1]), p) if r['P'][0] != r['P'][1] else None for p in (3, 5, 7, 11)]) for r in u])
d = [r for r in L if r['case'] == 'delta=']
print('delta=: largest S', max(r['S'] for r in d), '; largest NpA + excA or NpAb + excAb under a V22 list:', max(max((r['NpA'] + r['excA']) if 'V22A' in r else 0, (r['NpAb'] + r['excAb']) if 'V22Ab' in r else 0) for r in rows), '; largest total', max(r['total_out'] for r in d))
dd = [r for r in L if r['case'] in ('delta', 'delta=')]
print('case delta (both kinds):', len(dd), '; S <= NpA + excA asserted where A has a V22 list:', sum(1 for r in dd if 'V22A' in r), '; where A-prime has:', sum(1 for r in dd if 'V22Ab' in r), '; neither:', sum(1 for r in dd if 'V22A' not in r and 'V22Ab' not in r))
eq = [r for r in rows if r['total_out'] == 501954]
print('501954: pairs differ at the primes (exponent of the difference at 3, 5, 7, 11; None = equal pair):', [(r['n'], [vp(abs(pr[0] - pr[1]), p) if pr[0] != pr[1] else None for p in (3, 5, 7, 11)]) for r in eq for pr in (r['P'], r['Q'])][:20])
print('RESULT: printed')
