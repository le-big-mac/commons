#!/usr/bin/env python3
# More looks AFTER the sealed scoring: the checker's figures of its sixth report made again from my tables and from its own files (its judgments are its own).
import sys, os, csv, collections, statistics
sys.path.insert(0, os.path.expanduser('~/second')); sys.argv = ['x', 'none']
import score as S
B = os.path.expanduser('~/second/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
J1, _ = S.judged(1); J2, _ = S.judged(2)
print('== 1. The sixty pairs: the checker\'s answers (its file) beside the judges\' (my key) ==')
key = {r['pair']: r for r in rd('after/pairs-key.tsv')}; ans = {r['pair']: r for r in rd('after/checker-sixty.tsv')}
t = collections.Counter()
for k in sorted(key):
    yes = int(ans[k]['item']) > 0; t[(key[k]['both_judges'], yes)] += 1
print(f'of the 30 pairs both judges matched: the checker accepts {t[("1", True)]}, rejects {t[("1", False)]}; of the 30 neither matched: accepts {t[("0", True)]}, rejects {t[("0", False)]}')
print('  how sure it was, where it differs from the judges: ' + ', '.join(f'{k} ({ans[k]["how_sure"]})' for k in sorted(key) if (int(ans[k]['item']) > 0) != (key[k]['both_judges'] == '1')))
print(f'  the sheet\'s rule (10 or more of the 30 matched rejected): {"FIRES" if t[("1", False)] >= 10 else "does not fire"}')
print('\n== 2. The readers\' other items on the two plans drawn by lot (P02, P10): the checker\'s classes (its file), counted by me ==')
O = rd('after/checker-other-items.tsv'); c = collections.Counter((r['plan'], r['class']) for r in O)
for cl, name in (('i', 'a finding the checker made and ranked minor'), ('ii', 'a fault it did not find and would now count moderate'), ('iii', 'a fault it would count minor'), ('iv', 'not a fault, or mistaken')):
    print(f'  ({cl}) {name}: P02 {c[("P02", cl)]}, P10 {c[("P10", cl)]}, both {c[("P02", cl)] + c[("P10", cl)]}')
print(f'  items judged: {len(O)}; readers: {len(set(r["reader"] for r in O))}')
L, N = S.lists(); tot = sum(N[(p, r)] for p in ('P02', 'P10') for r in S.ARM if S.PL[r] == p)
matched = set()
for (p, g, who), v in J1.items():
    if p in ('P02', 'P10') and who in S.ARM and v > 0 and J2.get((p, g, who), 0) == v: matched.add((who, v))
print(f'  the eight readers of the two plans wrote {tot} items; both judges match {len(matched)} of them to a finding; left over {tot - len(matched)}')
for p in ('P02', 'P10'):
    fs = S.FIND[p]; had = sum(1 for fd in fs if any(J1.get((p, fd['g'], r), 0) > 0 and J2.get((p, fd['g'], r), 0) > 0 for r in S.ARM if S.PL[r] == p))
    print(f'  {p}: the checker\'s findings {len(fs)}; had by some reader {had}')
ii = collections.defaultdict(set)
for r in O:
    if r['class'] == 'ii': ii[(r['plan'], r['what'][:60])].add(r['reader'])
print(f'  class (ii) items: {sum(1 for r in O if r["class"] == "ii")}; distinct by the first 60 characters of the checker\'s description: {len(ii)} (the checker says eleven faults)')
print('\n== 3. The checker\'s marks "beyond the sheet" against what the readers named ==')
by = collections.Counter(); 
for p in S.PLANS:
    c_ = p['plan']
    for fd in S.FIND[c_]:
        n = sum(1 for r in S.ARM if S.PL[r] == c_ and J1.get((c_, fd['g'], r), 0) > 0 and J2.get((c_, fd['g'], r), 0) > 0)
        by[(fd['needs'], 'some' if n else 'none')] += 1; by[(fd['needs'], 'all four')] += (n == 4)
print(f'  marked beyond: {by[("beyond", "some")] + by[("beyond", "none")]}; named by some reader {by[("beyond", "some")]}, by all four {by[("beyond", "all four")]}; marked sheet: {by[("sheet", "some")] + by[("sheet", "none")]}; named by some reader {by[("sheet", "some")]}, by all four {by[("sheet", "all four")]}')
print('\n== 4. Minutes ==')
m = {r[0]: float(r[1]) for r in csv.reader(open(B + 'read/ids-minutes.tsv'), delimiter='\t')}; jm = {r[0]: float(r[1]) for r in csv.reader(open(B + 'judge/ids-minutes.tsv'), delimiter='\t')}
perplan = collections.defaultdict(float)
for k, v in m.items(): perplan[k.split('/')[1][:3]] += v
print(f'  a reader: middle {statistics.median(m.values()):.1f} minutes ({len(m)} readers; {sum(m.values()):.0f} in all); the four readers of a plan together: middle {statistics.median(perplan.values()):.0f}, mean {sum(perplan.values()) / len(perplan):.1f}; a judge: middle {statistics.median(jm.values()):.1f} ({sum(jm.values()):.0f} in all)')
print('  the checker\'s thirteen design reads, by its own count: 4 to 27 minutes, 11 at the middle, 188 in all (14.5 a plan)')
print('\n== 5. What each copy opened ==')
print('  readers: ' + open(B + 'out/opened-readers.out').read().strip().split('\n')[-1]); print('  judges: ' + open(B + 'out/opened-judges.out').read().strip().split('\n')[-1])
