"""Writes the paragraph of part 3 on the tests added after the two referees' reports (part3r.md) from the outputs of test13r.py
(runr-*.out) and testsmall5.py (runs5-*.out); every number comes from a file.  It also checks, on the outputs of the runs made
before the reports, the two sentences that the reports asked for (no modulus with 121 or 169; ((3,2,2,2,2); 2) in the seed-11 runs)."""
import json, glob
KIND = {'tree': 'tree-shaped random, as above', 'unif': 'uniformly random residues, as above', 'b': '3-split (11,1,1) built in, the other primes tree-shaped, as above',
        'eq': 'built for Theorem 2, as above', 'nos': 'built for Lemma F (a full group of 5 without a single element), as above',
        'p3': 'built for Proposition 3: (11,1,1); heavy at 5 and at 7 in most cases, the single elements of 3, 5, 7 apart in half of the cases (one moved in three of ten of these), at random otherwise; at 11 the structure (3,1,…,1) at a random level, or (where 121 divides the modulus, in half of the cases) eleven classes at level 2 with two outside elements, congruent modulo 121 in seven of ten of them; at 13 thirteen classes at a random level in six of ten cases',
        'h5': 'built for Remark F′: heavy at 5; modulo the power of 3 the ten elements T_5 ∪ {b_0} laid as {0,0,1,1,2,2,3,3,6,6} on Z_9 (a unit and a shift applied; one element changed in three of ten cases) in half of the cases where 9 divides the modulus, as a tree with few classes otherwise; the other single elements of 5 congruent to b_0 in nine of ten cases',
        'deep': 'built for the deeper levels: where 25 divides the modulus a chain of levels of 5 (at each level the group splits into five classes, mostly one large class and four single elements, and the chain goes on in the first class), up to three levels; where 49 divides it the same for 7, two levels; the other primes tree-shaped'}
out = []
# the two sentences about the runs made before the reports
oldmods = set(); n_old = 0
for fn in sorted(glob.glob('run-*.out')) + sorted(glob.glob('run12-*.out')):
    st = json.loads(open(fn).read().splitlines()[0]); n_old += 1
    oldmods |= set(int(x) for x in st['by_modulus'])
bad = sorted(x for x in oldmods if x % 121 == 0 or x % 169 == 0)
assert not bad, bad
seed11 = {}
for fn in sorted(glob.glob('run-*-11.out')):
    for ln in open(fn).read().splitlines()[2:]:
        if '5:((3, 2, 2, 2, 2), 2)' in ln: seed11[fn] = ln.split(') ')[-1].split()
assert list(seed11) == ['run-tree-11.out'] and seed11['run-tree-11.out'][:2] == ['1', '0'], seed11
out.append('**What the runs above could not meet (added after the first referee\'s report, its change 6).** None of the %d moduli of the %d runs above (the largest is %d) is divisible by 121 or by 169 (checked by `mkpart3r.py` on the lists of moduli in the outputs). So the structure ((1,…,1); 2) at 11, which needs a second level of 11, never had a nonempty event there, the value 4 of (B11) was never met, and |N_11| was 0 or 6 throughout. By its report the first referee\'s runs met the value 4 (its part 4); the runs below have moduli with 121 and with 169.' % (len(oldmods), n_old, max(oldmods)))
out.append('')
runs = []
for fn in sorted(glob.glob('runr-*.out')):
    lines = open(fn).read().splitlines()
    if not lines or not lines[0].startswith('{'): out.append('RUN %s HAS NO SUMMARY' % fn); continue
    runs.append((fn, json.loads(lines[0])))
out.append('**Runs added after the two referees\' reports** (`test13r.py`, made from `test13.py` by `mk_test13r.py`; the same exact counting). Every assertion of `test13.py` named above stays, with the finer statements of (E7) ((D2) as an equivalence was not asserted in these runs). Added, on every multiset: |N_11| is 6 with ((3,1,…,1); 0), 4 with ((1,…,1); 2) at a level i of 11 whose two outside elements are congruent modulo 11^i, and 0 otherwise; |N_13| is 2 with a live level of 13 and 0 otherwise; Remark F′: every first live level of 5 against the number of Remark F′ (1), (2) for its structure (the least over its full groups; 290 for ((9,1,1,1,1); 0)), and at most 1194 bad signings for a 3-split other than (11,1,1). Added, on every multiset with 3-split (11,1,1): Proposition 3 (a) (at most 1226 when not heavy at 5), (b) (at most 1254 when not heavy at 7), (c) (heavy at 5 and at 7: Y_5 = ∅, |Y_7| = 6·[(vi)], and exactly 1246 + |N_11| + |N_13| + 6·[(vi)] bad signings), and Corollary 4 (exactly 1258 if and only if its conditions hold). Not asserted: Remark F′ (3)\'s "the levels of 5 together at most 352" as a sum over the levels (each level was set against its own number, a second level against 32).')
out.append('')
out.append('| run | kind of multisets | multisets | with 3-split (11,1,1) | of these not heavy at 5: multisets, largest count (allowed 1226) | not heavy at 7: multisets, largest count (allowed 1254) | heavy at 5 and at 7 (of these with (vi)) | with exactly 1258: with (iv) and no live level of 13 / with (v) and four signings at 11 | \\|N_11\\| = 4 / = 6 | a live level of 13 | second live level of 5: multisets (event nonempty), largest event | three live levels of 5 | second live levels of 7 | largest count for another 3-split (Remark F′ allows 1194) | largest count met | failures |')
out.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
T = dict(multisets=0, split11=0, p3a=0, p3b=0, p3c=0, p3c_vi=0, n1258=0, n1258_a=0, n1258_b=0, N11_is4=0, N11_is6=0, live13=0, two_live5=0, second5_nonempty=0, three_live5=0, two_live7=0, eq=0, eq_cond=0, c11_struct=0)
mx = dict(p3a_max=0, p3b_max=0, second5_max=0, maxtotal_other=0, max_total=0)
hist = {}; sharp = {}; mods = set()
for fn, st in runs:
    for k in T: T[k] += st[k]
    for k in mx: mx[k] = max(mx[k], st[k] if k in ('p3a_max', 'p3b_max', 'second5_max') else 2 * st[k])
    for k, v in st['p3c_counts'].items(): hist[int(k)] = hist.get(int(k), 0) + v
    for k, v in st['sharp'].items():
        r = sharp.setdefault(k, [0, 0, v[2]]); r[0] += v[0]; r[1] = max(r[1], v[1]); assert r[2] == v[2]
    ms = sorted(int(x) for x in st['by_modulus']); mods |= set(ms)
    out.append('| `%s` | %s; %d moduli from %d to %d | %d | %d | %d, %s | %d, %s | %d (%d) | %d / %d | %d / %d | %d | %d (%d), %d | %d | %d | %s | %d | %d |' % (
        fn, KIND[st['mode']], len(ms), ms[0], ms[-1], st['multisets'], st['split11'], st['p3a'], st['p3a_max'] if st['p3a'] else 'none', st['p3b'], st['p3b_max'] if st['p3b'] else 'none',
        st['p3c'], st['p3c_vi'], st['n1258_a'], st['n1258_b'], st['N11_is4'], st['N11_is6'], st['live13'], st['two_live5'], st['second5_nonempty'], st['second5_max'],
        st['three_live5'], st['two_live7'], str(2 * st['maxtotal_other']) if st['maxtotal_other'] else 'none met', 2 * st['max_total'], st['failures']))
    assert st['n1258'] == st['n1258_a'] + st['n1258_b']
out.append('')
m121 = sorted(x for x in mods if x % 121 == 0); m169 = sorted(x for x in mods if x % 169 == 0)
out.append('Together %d multisets, %d of them with 3-split (11,1,1): %d not heavy at 5 (largest count %d), %d not heavy at 7 (largest %d), %d heavy at 5 and at 7, of which %d with (vi). Moduli divisible by 121: %s; by 169: %s. |N_11| = 4 was met in %d multisets (the structure ((1,…,1); 2) at 11 in %d). Exactly 1258 bad signings: %d multisets, %d with (iv) and no live level of 13, %d with (v) and four signings at 11; exactly 1260: %d, each with (i) to (vi). A second live level of 5 in %d multisets, its event nonempty in %d and never above 32 (largest met: %d); three live levels of 5 in %d multisets and a second live level of 7 in %d, the event empty each time. Largest count for a 3-split other than (11,1,1): %d.' % (
    T['multisets'], T['split11'], T['p3a'], mx['p3a_max'], T['p3b'], mx['p3b_max'], T['p3c'], T['p3c_vi'], ', '.join(map(str, m121)), ', '.join(map(str, m169)), T['N11_is4'], T['c11_struct'],
    T['n1258'], T['n1258_a'], T['n1258_b'], T['eq'], T['two_live5'], T['second5_nonempty'], mx['second5_max'], T['three_live5'], T['two_live7'], mx['maxtotal_other']))
assert T['eq'] == T['eq_cond']
out.append('')
out.append('The counts met under (i), (ii), (iii) (Proposition 3 (c)), over these runs: ' + '; '.join('%d bad signings in %d multisets' % (k, hist[k]) for k in sorted(hist)) + '.')
out.append('')
out.append('First live levels of 5 against Remark F′, over these runs (signings of 8192; the structures without a single element, and those with a single element where at least 100 signings were met):')
out.append('')
out.append('| structure of 5 | multisets | largest \\|L_(5,i)\\| met | Remark F′ allows | Lemma F allows |')
out.append('|---|---|---|---|---|')
from lib13 import lam
def parse(k):
    s, R = k.split('; '); return tuple(int(x) for x in s.strip('()').split(',')), int(R)
for k in sorted(sharp, key=lambda k: -sharp[k][1]):
    s, R = parse(k); r = sharp[k]
    if 1 in s and r[1] < 100: continue
    out.append('| (%s) | %d | %d | %s | %s |' % (k, r[0], r[1], r[2], str(lam(s, R) * 8192)))
out.append('')
s5 = []
for fn in sorted(glob.glob('runs5-*.out')):
    ln = open(fn).read().splitlines()
    if ln and ln[0].startswith('{'): s5.append((fn, json.loads(ln[0])))
    else: out.append('RUN %s HAS NO SUMMARY' % fn)
if s5:
    out.append('**Remark F′ (4), eleven and twelve elements** (`testsmall5.py`: the structure ((3,2,2,2,2); 0), or ((3,3,2,2,2); 0), built in at a random level of 5, the residues modulo the power of 3 as a tree, from a pool of two to four residues, or the classes laid over one group of 3; the event L_(5,i) counted from the definition at the divisors 5^i·3^j and set against the number of the remark):')
    out.append('')
    out.append('| run | elements | multisets | with a nonempty event | largest event met (signings) | Remark F′ (4) allows | failures |')
    out.append('|---|---|---|---|---|---|---|')
    for fn, st in s5:
        out.append('| `%s` | %d | %d | %d | %d | %d | %d |' % (fn, st['m'], st['multisets'], st['nonempty'], st['largest'], st['allowed'], st['failures']))
    out.append('')
open('part3r.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
