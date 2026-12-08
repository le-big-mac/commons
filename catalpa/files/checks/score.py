#!/usr/bin/env python3
# Scores the two raters' replies.
#   score.py sealed          the real replies (rate/A/reply-*.txt, rate/B/reply-*.txt)
#   score.py dry             made-up replies in five worlds, 20 sets each: how often each line and each reading rule fires
# A finding is "named before" when a rule fitted to it was written on an EARLIER day than the report that holds the finding.
#   by both  : the same rule is named by rater A and by rater B                    (the stricter count)
#   by either: named by A or by B                                                   (the looser count)
#   family   : A and B name the same rule, or two rules of one family (sheet/families.tsv), both written on earlier days
# Ranges: the projects (the reports' name stems: twilight, orient, ...) drawn again 2,000 times with replacement, seed 20261207; 2.5th and 97.5th
# centiles. For K1 also the reports drawn again.
# How a reply is read (fixed before any reply existed): a line is "F and four digits", then anything that is not a letter or digit, then either the word
# NONE (in any case) or rule codes "Y and two digits"; the first two codes count; marks before the F (a dash, a star, a backtick) and anything after the
# codes are passed over. A line that cannot be read so, a finding with no line, and a code that is no rule's all count as NONE and are printed. The first
# line for a finding counts.
import csv, os, sys, re, glob, random, collections
B = os.path.expanduser('~/checks/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
ALL = rd('out/all.tsv'); HAB = rd('out/habits.tsv')
KEY = {x: {h['code']: int(h['n']) for h in rd(f'out/habit-codes-{x}.tsv')} for x in 'AB'}
HDAY = {int(h['n']): h['day'] for h in HAB}; HTITLE = {int(h['n']): re.sub(r'\s*\(\d{1,2} (?:Nov|Dec) 2026[^)]*\)', '', h['title']) for h in HAB}
FAM = collections.defaultdict(set)
for r in rd('sheet/families.tsv'):
    for h in r['rules'].split(): FAM[int(h)].add(r['family'])
kin = lambda a, b: a == b or bool(FAM[a] & FAM[b])
REAL = [f for f in ALL if f['report'] not in ('planted', 'null')]; PLANT = [f for f in ALL if f['report'] == 'planted']; NULL = [f for f in ALL if f['report'] == 'null']
for f in REAL: f['day'] = f['when'][:10]; f['project'] = re.sub(r'^check-', '', re.sub(r'-\d+[a-z]*$|-7dec$|-second$|-stars$', '', f['report']))
GUESS = (41, 34, 62, 19, 42)
# the rules that count as "found" for a planted finding: its own, and the rivals the checker named in its design read (check-self-1, M7)
ALLOW = {30: {30, 12}, 34: {34, 41, 58, 94}, 41: {41, 34, 58, 94}, 62: {62, 65, 82, 88}, 87: {87, 68, 86, 94}}
LINE = re.compile(r'^[^A-Za-z0-9]*(F\d{4})[^A-Za-z0-9]+(.*)$')
def batch_of(rater):
    out = {}
    for p in glob.glob(B + f'rate/{rater}/batch-*.txt'):
        n = re.search(r'batch-(\d+)', p).group(1)
        for m in re.finditer(r'^(F\d{4}) \(', open(p, encoding='utf-8').read(), re.M): out[m.group(1)] = n
    return out
def replies(rater):
    out = {}; bad = []; known = {f['code'] for f in ALL}
    for p in sorted(glob.glob(B + f'rate/{rater}/reply-[0-9].txt')):
        for line in open(p, encoding='utf-8'):
            l = line.strip()
            if not l: continue
            m = LINE.match(l)
            if not m or m.group(1) not in known: bad.append((os.path.basename(p), 'not read: ' + l[:70])); continue
            code, rest = m.group(1), m.group(2).strip()
            if code in out: bad.append((os.path.basename(p), 'a second line for ' + code + ', passed over')); continue
            if re.match(r'^none\b', rest, re.I): out[code] = []; continue
            toks = re.findall(r'\bY\d\d\b', rest)
            if not toks: bad.append((os.path.basename(p), 'no rule code, counted NONE: ' + l[:70])); out[code] = []; continue
            got = []
            for t in toks[:2]:
                if t in KEY[rater]: got.append(KEY[rater][t])
                else: bad.append((os.path.basename(p), f'{code}: {t} is no rule\'s code, dropped'))
            if len(toks) > 2: bad.append((os.path.basename(p), f'{code}: {len(toks)} codes, the first two taken'))
            out[code] = got
    return out, bad
def rng(clusters, fn, n=2000, seed=20261207):
    R = random.Random(seed); P = sorted(clusters); got = []
    for _ in range(n):
        rows = [x for p in (R.choice(P) for _ in P) for x in clusters[p]]
        v = fn(rows)
        if v is not None: got.append(v)
    got.sort()
    return (got[int(0.025 * len(got))], got[int(0.975 * len(got)) - 1]) if got else (None, None)
def share(rows, key): return sum(1 for f in rows if f[key]) / len(rows) if rows else None
def upper(k, n, a=0.05):
    # the largest share that would still give k or fewer of n five times in a hundred (one-sided 95 per cent, exact binomial)
    from math import comb
    lo, hi = 0.0, 1.0
    for _ in range(60):
        p = (lo + hi) / 2
        if sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)) > a: lo = p
        else: hi = p
    return lo
late = lambda rows: [f for f in rows if f['day'] >= '2026-12-04']
def dz(rows):
    # reads of plans less reads of pages, day by day, each day weighted by nd*np/(nd+np): the rules on hand grow by the day, and the two kinds of read are
    # not spread alike over the days
    num = den = 0.0
    for d in set(f['day'] for f in rows):
        D = [f for f in rows if f['day'] == d and f['kind'] == 'design']; Pg = [f for f in rows if f['day'] == d and f['kind'] == 'page']
        if D and Pg: w = len(D) * len(Pg) / (len(D) + len(Pg)); num += w * (share(D, 'before_both') - share(Pg, 'before_both')); den += w
    return num / den if den else None
def tally(rows):
    lat = collections.Counter(); late_e = collections.Counter(); same = collections.Counter(); early = collections.Counter(); proj = collections.defaultdict(set)
    for f in rows:
        for h in f['A'] | f['B']:
            both = h in f['A'] and h in f['B']
            if HDAY[h] < f['day']:
                late_e[h] += 1
                if both: lat[h] += 1; proj[h].add(f['project'])
            elif HDAY[h] == f['day'] and both: same[h] += 1
            elif both: early[h] += 1
    return lat, late_e, same, early, proj
def score(A, Bb, quiet=False, nrange=2000):
    P = print if not quiet else (lambda *a, **k: None)
    for f in ALL:
        f['A'], f['B'] = set(A.get(f['code'], [])), set(Bb.get(f['code'], []))
        f['common'] = bool(f['A'] & f['B']); f['commonfam'] = any(kin(a, b) for a in f['A'] for b in f['B'])
    for f in REAL:
        a, b = f['A'], f['B']; both = a & b; either = a | b
        f['any_both'] = bool(both); f['any_either'] = bool(either); f['anyA'] = bool(a); f['anyB'] = bool(b)
        f['before_both'] = any(HDAY[h] < f['day'] for h in both); f['before_either'] = any(HDAY[h] < f['day'] for h in either)
        f['before_fam'] = any(kin(x, y) and HDAY[x] < f['day'] and HDAY[y] < f['day'] for x in a for y in b)
        f['before_A'] = any(HDAY[h] < f['day'] for h in a); f['before_B'] = any(HDAY[h] < f['day'] for h in b)
    byp = collections.defaultdict(list); byr = collections.defaultdict(list)
    for f in REAL: byp[f['project']].append(f); byr[f['report']].append(f)
    n = len(REAL)
    P(f'{n} real findings in {len(byr)} reports of {len(byp)} projects; {len(PLANT)} planted as cases of a rule, {len(NULL)} planted as cases of none')
    P('\n== The raters ==')
    P(f'rater A names a rule for {sum(f["anyA"] for f in REAL)} of {n} ({sum(f["anyA"] for f in REAL) / n:.3f}); rater B for {sum(f["anyB"] for f in REAL)} ({sum(f["anyB"] for f in REAL) / n:.3f})')
    P(f'both name none: {sum(1 for f in REAL if not f["anyA"] and not f["anyB"])}; one names a rule and the other none: {sum(1 for f in REAL if f["anyA"] != f["anyB"])}; both name rules with none in common: {sum(1 for f in REAL if f["anyA"] and f["anyB"] and not f["any_both"])}; a rule in common: {sum(f["any_both"] for f in REAL)} ({sum(f["any_both"] for f in REAL) / n:.3f}); a rule or a family in common: {sum(f["commonfam"] for f in REAL)} ({sum(f["commonfam"] for f in REAL) / n:.3f})')
    R = random.Random(20261211); ch = []
    for _ in range(200):
        bs = [f['B'] for f in REAL]; R.shuffle(bs); ch.append(sum(1 for f, b in zip(REAL, bs) if f['A'] & b) / n)
    true = sum(f['any_both'] for f in REAL) / n; dealt = sum(ch) / len(ch)
    P(f'a rule in common when rater B\'s answers are dealt again to other findings (200 deals): mean {dealt:.4f}, largest {max(ch):.4f}; the mean is {dealt / true if true else float("nan"):.3f} of the true pairing\'s {true:.4f}')
    g1 = true > 0 and dealt / true > 0.2
    P('\n== The 12 planted as cases of a rule (made up by me; plain, whole and in the rule\'s own terms) ==')
    ok = lambda f, D: any(h in ALLOW.get(int(f['label']), {int(f['label'])}) for h in D[f['code']]) if f['code'] in D else False
    ex = lambda f, D: int(f['label']) in D.get(f['code'], [])
    P(f'the planted rule itself named by A in {sum(ex(f, A) for f in PLANT)} of {len(PLANT)}, by B in {sum(ex(f, Bb) for f in PLANT)}, by both in {sum(ex(f, A) and ex(f, Bb) for f in PLANT)}')
    pb = sum(ok(f, A) and ok(f, Bb) for f in PLANT)
    P(f'the planted rule or a rival fixed beforehand: by A in {sum(ok(f, A) for f in PLANT)}, by B in {sum(ok(f, Bb) for f in PLANT)}, by both in {pb}')
    for f in sorted(PLANT, key=lambda f: int(f['label'])): P(f'  rule {f["label"]:>2}: A {sorted(f["A"])}  B {sorted(f["B"])}')
    P('\n== The 24 planted as cases of no rule (made up by me; 1 to 16 plain slips, 17 to 24 in the rules\' own words) ==')
    nc = sum(f['common'] for f in NULL); nf = sum(f['commonfam'] for f in NULL)
    P(f'rater A names a rule for {sum(1 for f in NULL if f["A"])} of {len(NULL)}, rater B for {sum(1 for f in NULL if f["B"])}; the same rule by both: {nc}; the same rule or family by both: {nf}')
    P(f'  of the plain sixteen: {sum(f["common"] for f in NULL if int(f["label"]) <= 16)}; of the eight in the rules\' words: {sum(f["common"] for f in NULL if int(f["label"]) > 16)}')
    P(f'  the largest share of findings that {nc} of {len(NULL)} still allows (one-sided, 95 in 100): {upper(nc, len(NULL)):.3f}; for the family count {nf}: {upper(nf, len(NULL)):.3f}')
    for f in sorted(NULL, key=lambda f: int(f['label'])): P(f'  none {int(f["label"]):2d}: A {sorted(f["A"])}  B {sorted(f["B"])}' + ('   <- a rule in common' if f['common'] else ''))
    g2 = nc >= 3
    P(f'GUARDS: the planted rule or its rival found by both in {pb} of 12 (fewer than 8: a weak instrument): {"WEAK" if pb < 8 else "passes"}; dealt again over true more than a fifth: {"FIRES: I CANNOT TELL" if g1 else "does not fire"}; a rule in common for 3 or more of the 24 of no rule: {"FIRES: I CANNOT TELL" if g2 else "does not fire"}')
    P('\n== Named before, by day of the report ==')
    P('day     findings  any rule: both either   named before: both family either')
    for d in sorted(set(f['day'] for f in REAL)):
        r = [f for f in REAL if f['day'] == d]
        P(f'{d[5:]}   {len(r):5d}       {share(r, "any_both"):.2f}  {share(r, "any_either"):.2f}            {share(r, "before_both"):.2f}  {share(r, "before_fam"):.2f}  {share(r, "before_either"):.2f}')
    P(f'all     {n:5d}       {share(REAL, "any_both"):.2f}  {share(REAL, "any_either"):.2f}            {share(REAL, "before_both"):.2f}  {share(REAL, "before_fam"):.2f}  {share(REAL, "before_either"):.2f}')
    L = late(REAL); k1 = share(L, 'before_both')
    lo, hi = rng(byp, lambda rows: share(late(rows), 'before_both'), nrange)
    lr = collections.defaultdict(list)
    for f in L: lr[f['report']].append(f)
    lor, hir = rng(lr, lambda rows: share(rows, 'before_both'), nrange)
    P(f'\n== K1 == findings of 4 to 7 December: {len(L)} in {len(lr)} reports of {len(set(f["project"] for f in L))} projects')
    P(f'named before by both {k1:.3f} (range over projects {lo:.3f} to {hi:.3f}; over reports {lor:.3f} to {hir:.3f}); by A {share(L, "before_A"):.3f}, by B {share(L, "before_B"):.3f}')
    for key, name in (('before_fam', 'by both, the same rule or family'), ('before_either', 'by either')):
        a, b = rng(byp, lambda rows: share(late(rows), key), nrange); c, d = rng(lr, lambda rows: share(rows, key), nrange)
        P(f'{name} {share(L, key):.3f} (range over projects {a:.3f} to {b:.3f}; over reports {c:.3f} to {d:.3f})')
    v1 = 'HELD' if 0.12 <= k1 <= 0.40 else 'FAILED'
    edge = any(x is not None and (x < 0.12 or x > 0.40) for x in (lo, hi, lor, hir))
    P(f'K1 (by both, between 0.12 and 0.40): {v1}' + (' at the edge (a range crosses 0.12 or 0.40)' if edge else ''))
    for k in ('design', 'scoring', 'page'):
        r = [f for f in L if f['kind'] == k]
        if r: P(f'   late findings from {k:8s} {len(r):4d}: by both {share(r, "before_both"):.3f}, family {share(r, "before_fam"):.3f}, either {share(r, "before_either"):.3f}')
    for pj, npj in collections.Counter(f['project'] for f in L).most_common(2):
        rest = [f for f in L if f['project'] != pj]; own = [f for f in L if f['project'] == pj]
        P(f'   the project "{pj}" holds {npj} of these {len(L)} ({npj / len(L):.2f}): by both, within it {share(own, "before_both"):.3f}, without it {share(rest, "before_both"):.3f}')
    P('\n== The rules, by findings on later days ==')
    lat, late_e, same, early, proj = tally(REAL)
    chance = {h: sum(1 for f in REAL if f['day'] > HDAY[h]) for h in HDAY}; chproj = {h: len(set(f['project'] for f in REAL if f['day'] > HDAY[h])) for h in HDAY}
    rank = sorted(HDAY, key=lambda h: (-lat[h], -late_e[h], h))
    head = 'rule  written  findings on later days (projects)  both  per 100  either  projects  same day  before the rule  families; title'
    row = lambda h: f'{h:4d}  {HDAY[h][5:]}    {chance[h]:5d} ({chproj[h]:2d})                       {lat[h]:4d}   {100 * lat[h] / chance[h] if chance[h] else 0:5.1f}   {late_e[h]:4d}     {len(proj[h]):3d}      {same[h]:3d}       {early[h]:3d}       {",".join(sorted(FAM[h])) or "-"}; {HTITLE[h][:80]}'
    back = [h for h in rank if lat[h] >= 3 and len(proj[h]) >= 2]
    P(f'COME BACK (both raters, three or more findings on later days, in two or more projects): {len(back)} rules')
    P(head)
    for h in back:
        if HDAY[h] < '2026-12-04': P(row(h))
    P('  of 4 December or later (four projects or fewer ahead of them), listed apart:')
    for h in back:
        if HDAY[h] >= '2026-12-04': P(row(h))
    P('the 25 rules with most findings on later days (both, then either):'); P(head)
    for h in rank[:25]: P(row(h))
    fam_late = collections.Counter(); fam_proj = collections.defaultdict(set)
    for f in REAL:
        fs = set()
        for x in f['A']:
            for y in f['B']:
                if kin(x, y) and HDAY[x] < f['day'] and HDAY[y] < f['day']: fs |= (FAM[x] & FAM[y]) if x != y else FAM[x]
        for fm in fs: fam_late[fm] += 1; fam_proj[fm].add(f['project'])
    P('by family (both raters name a rule of the family, both rules written on earlier days): ' + '; '.join(f'{k} {v} in {len(fam_proj[k])} projects' for k, v in fam_late.most_common()))
    P(f'rules with no later finding by both raters: {sum(1 for h in HDAY if lat[h] == 0)} of {len(HDAY)}; by either: {sum(1 for h in HDAY if late_e[h] == 0)}')
    P(f'pairs of finding and rule fitted by both raters: on a later day than the rule {sum(lat.values())}, the same day {sum(same.values())}, a day before the rule was written {sum(early.values())}')
    top = rank[0]; tie = [h for h in rank if lat[h] == lat[top]]
    v2 = 'HELD' if lat[top] > 0 and all(h in (34, 41, 58) for h in tie) else 'FAILED'
    second = [h for h in rank if lat[h] < lat[top]][:1]
    R2 = random.Random(20261207); Pj = sorted(byp); hit = 0; nd = min(nrange, 2000)
    for _ in range(nd):
        l2 = tally([x for p in (R2.choice(Pj) for _ in Pj) for x in byp[p]])[0]
        if l2:
            mx = max(l2.values()); hit += all(h in (34, 41, 58) for h in l2 if l2[h] == mx)
    P(f'\n== K2 == the rule with most later findings by both raters: {tie} with {lat[top]}; the next: {second} with {lat[second[0]] if second else 0}; in {hit} of {nd} redraws of the projects the first is one of 34, 41, 58')
    P(f'K2 (it is 34, 41 or 58; a tie must lie wholly among them): {v2}')
    top8 = [h for h in rank if lat[h] >= lat[rank[7]] and lat[h] > 0]
    P(f'my five guesses {GUESS}: among the eight with most later findings (ties let in: {len(top8)} rules): {[h for h in GUESS if h in top8]}')
    P('\n== By kind of read, all days (named before: by both, family, either) ==')
    for k in ('design', 'scoring', 'page', 'release'):
        r = [f for f in REAL if f['kind'] == k]
        if r: P(f'{k:8s} {len(r):4d}  {share(r, "before_both"):.3f}  {share(r, "before_fam"):.3f}  {share(r, "before_either"):.3f}')
    for w in ('S', 'M'):
        r = [f for f in REAL if f['weight'] == w]; P(f'weight {w} {len(r):4d}  {share(r, "before_both"):.3f}  {share(r, "before_fam"):.3f}  {share(r, "before_either"):.3f}')
    k3 = dz(REAL); lo3, hi3 = rng(byp, dz, nrange)
    v3 = 'HELD' if k3 is not None and k3 > 0 and lo3 > 0 else 'FAILED'
    P(f'\n== K3 == reads of plans less reads of pages, day by day, named before by both: {k3:+.3f} (range {lo3:+.3f} to {hi3:+.3f}); K3 (above 0, and the low end of the range above 0): {v3}')
    P('\n== Reports ==')
    for k in ('design', 'scoring', 'page'):
        rr = [v for v in byr.values() if v[0]['kind'] == k]; ll = [v for v in rr if v[0]['day'] >= '2026-12-04']
        P(f'{k:8s} reports with a serious or moderate finding: {len(rr)}; with at least one named before by both: {sum(1 for v in rr if any(f["before_both"] for f in v))}; from 4 December: {sum(1 for v in ll if any(f["before_both"] for f in v))} of {len(ll)}')
    P(f'\nVERDICTS  K1 {v1}{" (at the edge)" if edge else ""}  K2 {v2}  K3 {v3}   GUARDS  plain cases found by both {pb} of 12; dealt again {"FIRES" if g1 else "quiet"}; cases of no rule with a rule in common {nc} of 24 {"FIRES" if g2 else "quiet"}')
    return dict(v1=v1, v2=v2, v3=v3, k1=k1, k3=k3, g1=g1, g2=g2, nc=nc, back=len(back), pb=pb)
def dry():
    R = random.Random(7); H = sorted(HDAY)
    def world(name, nset=20):
        t = collections.Counter(); k1s = []; backs = []; ncs = []
        for s in range(nset):
            A, Bb = {}, {}
            for f in ALL:
                made = f['report'] in ('planted', 'null'); day = f['when'][:10] if not made else '2026-12-09'
                echo = None
                if f['report'] == 'planted': true = int(f['label'])
                elif f['report'] == 'null': true = None
                elif name == 'guess': true = None
                elif name == 'recur': true = R.choice(H) if R.random() < 0.5 else None            # a true rule for half the findings, any rule, whenever written
                elif name == 'work':                                                              # the rules work: a finding is never a case of a rule written on an earlier day
                    c = [h for h in H if HDAY[h] >= day]; true = R.choice(c) if c and R.random() < 0.5 else None
                elif name == 'plans': true = R.choice(H) if f['kind'] == 'design' and R.random() < 0.6 else None   # as "recur", but only findings of plan reads have a true rule
                elif name == 'echo': true = None
                if name == 'echo' and f['report'] != 'planted': echo = R.choice(H)                # no finding is a case of any rule; its words echo one rule, the same for both raters
                for D in (A, Bb):
                    got = []
                    if true is not None and R.random() < 0.7: got.append(true)
                    if echo is not None and R.random() < 0.45: got.append(echo)
                    if R.random() < (0.5 if name == 'guess' else 0.10 if name == 'echo' else 0.15): got.append(R.choice(H))
                    D[f['code']] = got[:2]
            v = score(A, Bb, quiet=True, nrange=200)
            for k in ('v1', 'v2', 'v3'): t[k] += v[k] == 'HELD'
            t['g1'] += v['g1']; t['g2'] += v['g2']; k1s.append(v['k1']); backs.append(v['back']); ncs.append(v['nc'])
        print(f'world {name:6s}: K1 held {t["v1"]:2d} of {nset}, K2 {t["v2"]:2d}, K3 {t["v3"]:2d}; K1\'s figure {min(k1s):.3f} to {max(k1s):.3f}; rules "come back" {min(backs)} to {max(backs)}; guard "dealt again" fired {t["g1"]:2d}; cases of no rule with a rule in common {min(ncs)} to {max(ncs)} of 24, guard fired {t["g2"]:2d}')
    for w in ('guess', 'recur', 'work', 'plans', 'echo'): world(w)
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry()
    elif sys.argv[1] == 'sealed':
        A, ba = replies('A'); Bb, bb = replies('B')
        for x, D, bad in (('A', A, ba), ('B', Bb, bb)):
            bo = batch_of(x); lost = collections.Counter(bo[f['code']] for f in ALL if f['code'] not in D)
            for fn, msg in bad:
                m = re.search(r'counted NONE', msg)
                if m: lost[re.search(r'reply-(\d+)', fn).group(1)] += 1
            print(f'rater {x}: {len(D)} of {len(ALL)} findings answered; lines noted {len(bad)}; findings lost (no line, or a line with no code) by batch: {dict(sorted(lost.items())) or "none"}' + ('   <- MORE THAN FIVE IN A BATCH: that batch goes once more to a fresh instance' if any(v > 5 for v in lost.values()) else ''))
            for b in bad: print('   ', b[0], b[1])
        score(A, Bb)
