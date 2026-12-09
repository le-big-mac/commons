"""looks2.py ARCHIVE.json -- looks made AFTER the checker and the plain reader had read the first draft (9 December 2026); none of
them is on the sealed sheet.  The triad rule is the scorer's (score.py; in the shared folder it lies under sheets/).
 (1) Each counted group against coin tosses on ITS OWN decided pairs: how often do the coins make as few circles as the group really
     has, or fewer?  Small groups: every way the coins can fall is gone through.  Others: 10,000 runs, and a million near the line
     (seed 20261209).  Where it happens in more than 1 way or run in 20, the group cannot be told from coin tosses by this count.
 (2) The most crooked groups (all that stand level with the tenth), each with that share of runs.
 (3) How much of each group the count covers: its complete trios among all its trios.
 (4) The archive's own measure: its metadata give, for each table, "ttri" (triangle transitivity; 1 for no circle, 0 for chance).
     By its definition, ttri = 1 - 4 x (circles / complete trios); my count is turned into it and held against it, table by table.
 (5) Free-ranging against captive groups: the labels shuffled 20,000 times; how often is the difference of the means as large?
 (6) Group size: what rank correlation of the number of animals with the share would one get if every trio everywhere had the same
     chance of being a circle (2,000 made-up archives with these groups' numbers of trios)?
 (7) Groups with no circle among the well-watched; the middle group under other lines than "at least 10 trios"; tables at 25 or more.
 (8) The fowl of the table of kinds: which birds, and how many flocks of chickens among the six tables of chickens.
 (9) How large the groups with every trio counted are; free-ranging against captive groups within each kind of animal that has
     five groups of each sort.
A line beginning FIG is read by make-numbers.py; a line beginning TOP is a row of the table of the most crooked groups."""
import collections, itertools, json, os, random, statistics, sys
import numpy as np
here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [here, here + '/sheets']; import score as S
A = json.load(open(sys.argv[1], encoding='utf-8')); by = {d['fileid']: d for d in A}; rows = []
for d in A:
    dy, comp, cyc = S.triads(d); m = d.get('meta') or {}
    rows.append(dict(fileid=d['fileid'], groupid=m.get('groupid') or d['fileid'], n=d['n'], complete=comp, cyclic=cyc, name=m.get('common_name', ''), ttri=m.get('ttri', ''), captivity=m.get('captivity', ''), order=m.get('order', '')))
best = {}
for r in sorted(rows, key=lambda r: r['fileid']):
    if r['groupid'] not in best or r['complete'] > best[r['groupid']]['complete']: best[r['groupid']] = r
C = [r for r in best.values() if r['complete'] >= 10]; sh = lambda r: 100 * r['cyclic'] / r['complete']
# ---- (1) each counted group against coin tosses on its own decided pairs
# Only the pairs that stand in a complete trio matter.  Where a group has 22 such pairs or fewer, EVERY way the coins can fall is gone
# through (up to 4,194,304 ways), so its figure does not rest on runs.  Otherwise 10,000 runs; and a million runs for a group whose
# 10,000 runs put it between 2 and 12 runs in 100 (near the line of 5), and for the most crooked groups of the table.
rng = np.random.default_rng(20261209); RUNS = 10000; MANY = 1000000; EXACT = 22
def coins(r, runs):
    """(share of the ways or runs with as few circles as the group has, or fewer; mean circles; 'every way' or the number of runs)"""
    iab, ibc, iac, P, T = r['tri']
    if runs is None:
        le = tot = 0; sh_ = np.arange(P)
        for a in range(0, 1 << P, 1 << 16):
            X = ((np.arange(a, min(a + (1 << 16), 1 << P))[:, None] >> sh_) & 1).astype(np.int8); k = ((X[:, iab] == X[:, ibc]) & (X[:, iac] != X[:, iab])).sum(axis=1)
            le += int((k <= r['cyclic']).sum()); tot += int(k.sum())
        return le / (1 << P), tot / (1 << P), 'every way'
    step = max(1, min(10000, 20000000 // max(T, 1))); le = tot = done = 0
    while done < runs:
        m = min(step, runs - done); X = rng.integers(0, 2, size=(m, P), dtype=np.int8); k = ((X[:, iab] == X[:, ibc]) & (X[:, iac] != X[:, iab])).sum(axis=1)
        le += int((k <= r['cyclic']).sum()); tot += int(k.sum()); done += m
    return le / runs, tot / runs, '%d runs' % runs
for r in sorted(C, key=lambda r: r['fileid']):
    d = by[r['fileid']]; w = collections.Counter()
    for a, b, v in d['interactions']: w[(a, b)] += v
    ids = d['ids']; dec = set((a, b) for a, b in itertools.combinations(ids, 2) if w[(a, b)] != w[(b, a)])
    tri = [((a, b), (b, c), (a, c)) for a, b, c in itertools.combinations(ids, 3) if (a, b) in dec and (b, c) in dec and (a, c) in dec]
    assert len(tri) == r['complete']; used = sorted(set(p for t3 in tri for p in t3)); pi = {p: i for i, p in enumerate(used)}
    # a pair (a, b) is 1 when a is over b; a trio (a, b, c) is a circle when the pairs (a, b) and (b, c) fall alike and (a, c) the other way
    r['tri'] = tuple(np.array([pi[t3[j]] for t3 in tri]) for j in range(3)) + (len(used), len(tri))
    r['like'], r['coin_mean'], r['how'] = coins(r, None if len(used) <= EXACT else RUNS)
    r['cover'] = 100 * r['complete'] / (r['n'] * (r['n'] - 1) * (r['n'] - 2) / 6)
order0 = sorted(C, key=lambda r: (-sh(r), r['fileid'])); tenth0 = sh(order0[9])
for r in sorted(C, key=lambda r: r['fileid']):
    if r['how'] != 'every way' and (0.02 <= r['like'] <= 0.12 or sh(r) >= tenth0 - 1e-9): r['like'], r['coin_mean'], r['how'] = coins(r, MANY)
cannot = [r for r in C if r['like'] > 0.05]; cannot.sort(key=lambda r: (-r['like'], r['fileid']))
print('counted groups: %d; groups that coin tosses match (as few circles or fewer in more than 1 way or run in 20): %d' % (len(C), len(cannot)))
for r in cannot: print('   %-26s %-22s %3d animals | %3d circles in %4d trios (%.1f in 100) | coins give as few in %.2f of 100 (%s)' % (r['fileid'], r['name'][:22], r['n'], r['cyclic'], r['complete'], sh(r), 100 * r['like'], r['how']))
how = collections.Counter(r['how'] for r in C); print('how the groups were settled: %s' % ', '.join('%s: %d' % kv for kv in sorted(how.items())))
print('FIG settled_every_way %d' % how['every way']); print('FIG like_every_way %d' % sum(1 for r in cannot if r['how'] == 'every way'))
edge = sorted((r for r in C if 0.04 <= r['like'] <= 0.06), key=lambda r: -r['like']); print('groups within a hair of the line (between 4 and 6 in 100):')
for r in edge: print('   %-26s %-22s %d circles in %d trios | %.2f in 100 (%s)' % (r['fileid'], r['name'][:22], r['cyclic'], r['complete'], 100 * r['like'], r['how']))
print('FIG edge_above %d' % sum(1 for r in edge if r['like'] > 0.05)); print('FIG edge_below %d' % sum(1 for r in edge if r['like'] <= 0.05))
na = min(r['like'] for r in C if r['like'] > 0.05); nb = max(r['like'] for r in C if r['like'] <= 0.05)
print('nearest above the line: %.2f in 100 (%d groups, %s); nearest below: %.2f in 100 (%s)' % (100 * na, sum(1 for r in C if abs(r['like'] - na) < 1e-9), ' and '.join(sorted(set(r['how'] for r in C if abs(r['like'] - na) < 1e-9))), 100 * nb, next(r['how'] for r in C if r['like'] == nb)))
print('FIG nearest_above %.2f' % (100 * na)); print('FIG nearest_above_n %d' % sum(1 for r in C if abs(r['like'] - na) < 1e-9)); print('FIG nearest_below %.2f' % (100 * nb))
print('FIG like_coins %d' % len(cannot)); print('FIG runs %d' % RUNS); print('FIG many %d' % MANY); print('FIG like_zero %d' % sum(1 for r in cannot if r['cyclic'] == 0))
z0 = [r for r in cannot if r['cyclic'] == 0]; print('of these, groups with NO circle: %d, with %d to %d trios each' % (len(z0), min(r['complete'] for r in z0), max(r['complete'] for r in z0))); print('FIG like_zero_lo %d' % min(r['complete'] for r in z0)); print('FIG like_zero_hi %d' % max(r['complete'] for r in z0))
print('FIG like_share %.0f' % (100 * len(cannot) / len(C)))
hi_all = sum(1 for r in C if sh(r) >= 10); lh = sum(1 for r in cannot if sh(r) >= 10); lm = sum(1 for r in cannot if 0 < sh(r) < 10); assert lh + lm + len(z0) == len(cannot)
print('where they stand: %d of the %d groups with 10 circles or more in 100 trios; %d with fewer; %d of the groups with none' % (lh, hi_all, lm, len(z0)))
print('FIG like_high %d' % lh); print('FIG like_mid %d' % lm); print('FIG high_all %d' % hi_all)
# ---- (2) the most crooked groups, with all that stand level with the tenth
order = sorted(C, key=lambda r: (-sh(r), r['fileid'])); tenth = sh(order[9]); top = [r for r in order if sh(r) >= tenth - 1e-9]; t0 = order[0]
print('the most crooked group, %s: coins give %.0f circles on average, and as few as its %d or fewer in %.0f runs in 100' % (t0['fileid'], t0['coin_mean'], t0['cyclic'], 100 * t0['like']))
print('FIG top_like %.0f' % (100 * t0['like'])); print('FIG top_like_in10 %.0f' % (10 * t0['like'])); print('FIG top_coin_mean %.0f' % t0['coin_mean'])
print('the most crooked groups (%d: all that stand level with the tenth):' % len(top))
for r in top: print('TOP | %s | %s | %d | %d | %d | %s | %.1f | %.0f | %s' % (r['name'], r['fileid'], r['cyclic'], r['complete'], r['n'], r['captivity'], sh(r), 100 * r['like'], 'cannot be told' if r['like'] > 0.05 else 'can be told'))
print('FIG top_rows %d' % len(top)); print('FIG top_cannot %d' % sum(1 for r in top if r['like'] > 0.05)); print('FIG top_can %d' % sum(1 for r in top if r['like'] <= 0.05))
# ---- (3) how much of each group is counted
cov = sorted(r['cover'] for r in C); z = [r for r in C if r['cyclic'] == 0]
print('how much of a group is counted (complete trios in 100 of all its trios): middle group %.0f; a quarter of the groups below %.0f; groups with all their trios complete: %d' % (statistics.median(cov), statistics.quantiles(cov, n=4)[0], sum(1 for x in cov if x >= 99.999)))
print('the %d groups with no circle: middle coverage %.0f; with fewer than half of their trios counted: %d; with all counted: %d' % (len(z), statistics.median([r['cover'] for r in z]), sum(1 for r in z if r['cover'] < 50), sum(1 for r in z if r['cover'] >= 99.999)))
print('FIG cover_median %.0f' % statistics.median(cov)); print('FIG zero_half %d' % sum(1 for r in z if r['cover'] < 50))
full = [r for r in C if r['cover'] >= 99.999]; print('groups with every trio counted: %d; with no circle among them: %d; their middle share %.1f in 100' % (len(full), sum(1 for r in full if r['cyclic'] == 0), statistics.median([sh(r) for r in full])))
print('FIG full %d' % len(full)); print('FIG full_zero %d' % sum(1 for r in full if r['cyclic'] == 0)); print('FIG full_median %.1f' % statistics.median([sh(r) for r in full]))
allt = sum(r['n'] * (r['n'] - 1) * (r['n'] - 2) // 6 for r in C); print('all trios of the counted groups: %d; complete: %d (%.0f in 100)' % (allt, sum(r['complete'] for r in C), 100 * sum(r['complete'] for r in C) / allt)); print('FIG all_trios %d' % allt); print('FIG all_cover %.0f' % (100 * sum(r['complete'] for r in C) / allt))
# ---- (4) the archive's own measure
have = [(r, float(r['ttri'])) for r in rows if r['complete'] > 0 and r['ttri'] not in ('', 'NA', 'nan', 'None')]
diff = [abs((1 - 4 * r['cyclic'] / r['complete']) - t) for r, t in have]
print('the archive\'s own measure (ttri) is given for %d of the %d tables with a complete trio; mine, turned into it, is within 0.000001 of it for %d; the largest difference %.7f' % (len(have), sum(1 for r in rows if r['complete'] > 0), sum(1 for x in diff if x <= 1e-6), max(diff)))
print('FIG ttri_have %d' % len(have)); print('FIG ttri_same %d' % sum(1 for x in diff if x <= 1e-6))
ch = [r for r in C if r['ttri'] not in ('', 'NA', 'nan', 'None')]; cs = sum(1 for r in ch if abs((1 - 4 * r['cyclic'] / r['complete']) - float(r['ttri'])) <= 1e-6)
print('of the %d counted tables, %d have it and %d of those agree; the %d without are lists of single contests: %s' % (len(C), len(ch), cs, len(C) - len(ch), all(by[r['fileid']]['kind'] != 'matrix' for r in C if r not in ch)))
mt = sum(1 - 4 * r['cyclic'] / r['complete'] for r in C) / len(C); print('the mean of that index over the %d counted groups, by my count: %.2f' % (len(C), mt)); print('FIG mean_as_ttri %.2f' % mt)
print('FIG ttri_counted_have %d' % len(ch)); print('FIG ttri_counted_same %d' % cs); print('FIG ttri_counted_without %d' % (len(C) - len(ch)))
# ---- (5) free-ranging against captive: the labels shuffled
nat = [sh(r) for r in C if r['captivity'] == 'Natural']; cap = [sh(r) for r in C if r['captivity'] == 'Captive']; assert len(nat) + len(cap) == len(C)
real = sum(cap) / len(cap) - sum(nat) / len(nat); allv = nat + cap; rs = random.Random(20261209); SH = 20000; as_large = 0; tot = sum(allv)
for i in range(SH):
    rs.shuffle(allv); a = sum(allv[:len(nat)]); dd = (tot - a) / len(cap) - a / len(nat); as_large += 1 if abs(dd) >= abs(real) - 1e-12 else 0
print('free-ranging %d groups, mean %.2f; captive %d, mean %.2f; difference %.2f; labels shuffled %d times: a difference as large, either way, in %.0f shuffles of 100' % (len(nat), sum(nat) / len(nat), len(cap), sum(cap) / len(cap), real, SH, 100 * as_large / SH))
print('FIG shuffle_share %.0f' % (100 * as_large / SH)); print('FIG shuffle_in %.0f' % (SH / as_large)); print('FIG shuffles %d' % SH); print('FIG nat_cap_diff %.1f' % real)
# ---- (6) group size: every trio with the same chance of being a circle
ns = [r['n'] for r in C]; comp = np.array([r['complete'] for r in C]); p = sum(r['cyclic'] for r in C) / sum(r['complete'] for r in C); real_rho = S.spearman(ns, [sh(r) for r in C])
rg = np.random.default_rng(20261210); NUL = 2000; K = rg.binomial(comp, p, size=(NUL, len(C))); rhos = sorted(S.spearman(ns, list(100 * K[i] / comp)) for i in range(NUL))
wc = [r for r in C if r['cyclic'] > 0]; rho_wc = S.spearman([r['n'] for r in wc], [sh(r) for r in wc])
print('rank correlation of the number of animals with the share: %.2f over the %d counted groups; in %d made-up archives where every trio has the chance %.3f of being a circle: mean %.2f, the middle 95 in 100 from %.2f to %.2f; among the %d groups that have a circle the real correlation is %.2f' % (real_rho, len(C), NUL, p, sum(rhos) / NUL, rhos[int(0.025 * NUL)], rhos[int(0.975 * NUL) - 1], len(wc), rho_wc))
print('FIG null_rho_mean %.2f' % (sum(rhos) / NUL)); print('FIG null_rho_lo %.2f' % rhos[int(0.025 * NUL)]); print('FIG null_rho_hi %.2f' % rhos[int(0.975 * NUL) - 1]); print('FIG rho_with_circle %.2f' % rho_wc); print('FIG with_circle %d' % len(wc)); print('FIG nulls %d' % NUL)
assert rhos[int(0.025 * NUL)] < real_rho < rhos[int(0.975 * NUL) - 1], 'the real correlation lies outside what equal chances give: the write-up says otherwise'
# ---- (7) no circle among the well-watched; other lines; tables at 25 or more
for line in (35, 100):
    g = [r for r in C if r['complete'] >= line]; zz = sum(1 for r in g if r['cyclic'] == 0); print('groups with at least %d trios: %d, with no circle %d (%.0f in 100)' % (line, len(g), zz, 100 * zz / len(g))); print('FIG zero_share_%d %.0f' % (line, 100 * zz / len(g))); print('FIG n_%d %d' % (line, len(g)))
print('of the %d groups with no circle, %d have fewer than 35 trios' % (len(z), sum(1 for r in z if r['complete'] < 35))); print('FIG zero_under35 %d' % sum(1 for r in z if r['complete'] < 35))
meds = []
for line in (1, 5, 20, 35, 100):
    g = [sh(r) for r in best.values() if r['complete'] >= line]; meds.append(statistics.median(g)); print('the line at %d trios instead of 10: %d groups, the middle one %.1f in 100' % (line, len(g), meds[-1]))
print('FIG other_lines_lo %.1f' % min(meds)); print('FIG other_lines_hi %.1f' % max(meds))
cset = set(r['fileid'] for r in C); hi = [r for r in rows if r['complete'] > 0 and sh(r) >= 25 and r['fileid'] not in cset]
print('tables at 25 in 100 or more that are NOT the counted table of a counted group: %d' % len(hi))
for r in sorted(hi, key=lambda r: r['fileid']): print('   %-26s %-22s %d circles in %d trios (%.1f in 100); its group %s' % (r['fileid'], r['name'][:22], r['cyclic'], r['complete'], sh(r), 'is counted by ' + best[r['groupid']]['fileid'] if best[r['groupid']]['fileid'] in cset else 'has fewer than 10 trios in every table'))
print('FIG outside_at25 %d' % len(hi))
print('FIG outside_max_trios %d' % max(r['complete'] for r in hi)); print('FIG outside_small_groups %d' % sum(1 for r in hi if best[r['groupid']]['fileid'] not in cset))
# ---- (8) the fowl
hen = lambda r: 'chicken' in r['name'].lower()
fowl = collections.Counter(r['name'] for r in C if r['order'] == 'Galliformes'); print('the counted groups of fowl (Galliformes): %s' % ', '.join('%s %d' % kv for kv in sorted(fowl.items())))
hens = [r for r in rows if hen(r)]; flocks = sorted(set(r['groupid'] for r in hens)); hc = sum(1 for r in C if hen(r)); others = collections.Counter(r['name'] for r in C if r['order'] == 'Galliformes' and not hen(r))
print('tables of chickens: %d; flocks (the archive\'s group labels) among them: %d; counted: %d' % (len(hens), len(flocks), hc))
print('FIG fowl_groups %d' % sum(fowl.values())); print('FIG hen_tables %d' % len(hens)); print('FIG hen_flocks %d' % len(flocks)); print('FIG hen_flocks_counted %d' % hc); print('FIG fowl_others %s' % ', '.join('%d of %ss' % (v, k.lower()) for k, v in sorted(others.items())))
# ---- (9) the fully counted groups' sizes; free-ranging against captive, kind by kind
fn = sorted(r['n'] for r in full); an = sorted(r['n'] for r in C)
print('the %d groups with every trio counted have %d to %d animals (middle %d); all counted groups have %d to %d (middle %d)' % (len(full), fn[0], fn[-1], statistics.median(fn), an[0], an[-1], statistics.median(an)))
print('FIG full_n_median %d' % statistics.median(fn)); print('FIG full_n_max %d' % fn[-1]); print('FIG all_n_median %d' % statistics.median(an))
ko = collections.defaultdict(lambda: {'Natural': [], 'Captive': []})
for r in C: ko[r['order']][r['captivity']].append(sh(r))
both = sorted(k for k, v in ko.items() if len(v['Natural']) >= 5 and len(v['Captive']) >= 5); lower = 0
for k in both:
    a, b = ko[k]['Natural'], ko[k]['Captive']; lower += 1 if sum(a) / len(a) < sum(b) / len(b) else 0
    print('   %-16s free-ranging %3d groups, mean %5.2f | captive %3d groups, mean %5.2f' % (k, len(a), sum(a) / len(a), len(b), sum(b) / len(b)))
print('kinds of animal with five groups of each sort: %d; in %d of them the free-ranging groups have the lower mean' % (len(both), lower))
print('FIG kinds_both %d' % len(both)); print('FIG kinds_nat_lower %d' % lower)
# ---- (10) the tables as the paper of 2012 chose them: 6 animals or more, two interactions or more for each animal, every such table
pc = []
for d in A:
    tot = sum(v for a, b, v in d['interactions'] if a != b); 
    if d['n'] >= 6 and tot / d['n'] >= 2: pc.append(next(r for r in rows if r['fileid'] == d['fileid']))
pt = [r for r in pc if r['complete'] > 0]; mi = sum(1 - 4 * r['cyclic'] / r['complete'] for r in pt) / len(pt); zz = sum(1 for r in pt if r['cyclic'] == 0)
print('tables with 6 animals or more and two interactions or more for each animal: %d; with a complete trio: %d; the mean index over these %.2f; with no circle %d (%.0f in 100)' % (len(pc), len(pt), mi, zz, 100 * zz / len(pt)))
print('FIG paper_tables %d' % len(pt)); print('FIG paper_mean_index %.2f' % mi); print('FIG paper_zero_share %.0f' % (100 * zz / len(pt)))
# ---- (11) the Hymenoptera: ants or others
import re
hy = [r for r in C if r['order'] == 'Hymenoptera']; ants = [r for r in hy if re.search(r'\bants?\b', r['name'].lower())]
print('counted groups of Hymenoptera: %d; with "ant" in the name: %d; the others: %s' % (len(hy), len(ants), ', '.join(sorted(set(r['name'] for r in hy if r not in ants)))))
print('FIG hymenoptera %d' % len(hy)); print('FIG ants %d' % len(ants))
