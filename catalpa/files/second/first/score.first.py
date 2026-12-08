#!/usr/bin/env python3
# Scores "which second reader?": how many of the checker's findings on a plan does a fresh reader of the plan find?
#   score.py sealed      the judges' real replies (judge/Pxx-j1.reply.txt, judge/Pxx-j2.reply.txt)
#   score.py dry         made-up judgments in five worlds, 20 sets each
# A reader HAS a finding when BOTH judges give it an item of that reader's list (the stricter count); "either" is the looser.
# Ranges for R1 and R4: the 13 plans drawn again 2,000 times with replacement (seed 20261218), 2.5th and 97.5th centiles.
# Ranges for R2 and R3, which compare: each plan gives one difference, and the range is their mean give or take t times its standard error
# (Student's t for the number of plans less one, 19 times in 20). In the dry run the redrawing of 13 plans gave ranges too narrow for these two
# (a line with nothing behind it "held" in about one set in ten); the plan-by-plan interval does not.
# How a judge's reply is read (fixed before any reply existed): a line is "G" and a number, then for each of the letters W, X, Y, Z the letter followed by
# a number; a number above 0 is a match. A finding with no line, or a letter missing from its line, counts as no match and is printed.
import csv, os, sys, re, glob, random, collections
B = os.path.expanduser('~/second/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
PLANS = rd('out/plans.tsv'); ARM = {r['reader']: r['arm'] for r in rd('out/readers.tsv')}; PL = {r['reader']: r['plan'] for r in rd('out/readers.tsv')}
FIND = {p['plan']: rd(f'findings/{p["plan"]}.tsv') for p in PLANS}
def judged(j):
    L = collections.defaultdict(dict); out = {}; bad = []
    if os.path.exists(B + 'out/lists.tsv'):
        for r in rd('out/lists.tsv'): L[r['plan']][r['letter']] = r['reader']
    for p in PLANS:
        code = p['plan']; f = B + f'judge/{code}-j{j}.reply.txt'; got = {}
        if os.path.exists(f):
            for line in open(f, encoding='utf-8'):
                m = re.match(r'^[^A-Za-z0-9]*(G\d+)\s*:?(.*)$', line.strip())
                if not m: 
                    if line.strip(): bad.append((code, j, 'not read: ' + line.strip()[:60]))
                    continue
                if m.group(1) in got: bad.append((code, j, 'a second line for ' + m.group(1))); continue
                got[m.group(1)] = {a: int(b) for a, b in re.findall(r'\b([WXYZ])\s*[:=]?\s*(\d+)\b', m.group(2))}
        for fd in FIND[code]:
            g = fd['g']
            if g not in got: bad.append((code, j, f'no line for {g}'))
            for letter in 'WXYZ':
                if g in got and letter not in got[g]: bad.append((code, j, f'{g}: no answer for list {letter}'))
                out[(code, g, L[code].get(letter, letter))] = got.get(g, {}).get(letter, 0)
    return out, bad
def rng(byplan, fn, n=2000, seed=20261218):
    R = random.Random(seed); P = sorted(byplan); got = []
    for _ in range(n):
        v = fn([x for p in (R.choice(P) for _ in P) for x in byplan[p]])
        if v is not None: got.append(v)
    got.sort()
    return (got[int(0.025 * len(got))], got[int(0.975 * len(got)) - 1]) if got else (None, None)
mean = lambda v: sum(v) / len(v) if v else None
T975 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145}
def tint(d):
    n = len(d); m = sum(d) / n; sd = (sum((x - m) ** 2 for x in d) / (n - 1)) ** 0.5; h = T975[n - 1] * sd / n ** 0.5
    return m, m - h, m + h, n
def score(J1, J2, quiet=False, nr=2000):
    P = print if not quiet else (lambda *a, **k: None)
    pairs = []          # one row for each finding and each reader of its plan
    for p in PLANS:
        code = p['plan']
        for fd in FIND[code]:
            for rid in [r for r in ARM if PL[r] == code]:
                a, b = J1.get((code, fd['g'], rid), 0), J2.get((code, fd['g'], rid), 0)
                pairs.append(dict(plan=code, g=fd['g'], reader=rid, arm=ARM[rid], weight=fd['weight'], group=fd['group'], both=int(a > 0 and b > 0), either=int(a > 0 or b > 0), j1=int(a > 0), j2=int(b > 0)))
    byplan = collections.defaultdict(list)
    for x in pairs: byplan[x['plan']].append(x)
    nf = sum(len(v) for v in FIND.values())
    P(f'{len(PLANS)} plans, {nf} findings of the checker, {len(ARM)} readers, {len(pairs)} pairs of a finding and a reader')
    P(f'the judges: both say the reader has the finding in {sum(x["both"] for x in pairs)} pairs, one of them only in {sum(x["either"] - x["both"] for x in pairs)}, neither in {sum(1 - x["either"] for x in pairs)}; judge 1 says yes in {sum(x["j1"] for x in pairs)}, judge 2 in {sum(x["j2"] for x in pairs)}')
    sh = lambda rows, k='both': mean([x[k] for x in rows])
    plain = lambda rows: [x for x in rows if x['arm'] == 'plain']; lst = lambda rows: [x for x in rows if x['arm'] == 'list']
    r1 = sh(plain(pairs)); lo, hi = rng(byplan, lambda rows: sh(plain(rows)), nr)
    P(f'\n== R1 == a plain reader has, of the checker\'s findings: by both judges {r1:.3f} (range {lo:.3f} to {hi:.3f}); by either {sh(plain(pairs), "either"):.3f}')
    v1 = 'HELD' if 0.10 <= r1 <= 0.35 else 'FAILED'; P(f'R1 (by both, between 0.10 and 0.35): {v1}' + (' at the edge (the range crosses 0.10 or 0.35)' if (lo < 0.10 <= hi or lo <= 0.35 < hi) else ''))
    sh2 = lambda rows, k='both': mean([x[k] for x in rows])
    d2 = [sh(lst(byplan[c])) - sh(plain(byplan[c])) for c in sorted(byplan)]; r2, lo2, hi2, n2 = tint(d2)
    P(f'\n== R2 == a reader given the lists has {sh(lst(pairs)):.3f} (by either {sh(lst(pairs), "either"):.3f}); the lists less plain, plan by plan ({n2} plans): {r2:+.3f} (range {lo2:+.3f} to {hi2:+.3f}); plans where the lists\' readers have more: {sum(1 for x in d2 if x > 0)}, fewer: {sum(1 for x in d2 if x < 0)}, the same: {sum(1 for x in d2 if x == 0)}')
    v2 = 'HELD' if r2 > 0 and lo2 > 0 else 'FAILED'; P(f'R2 (above 0, and the low end of the range above 0): {v2}')
    d3 = []
    for c in sorted(byplan):
        a_, b_ = [x for x in byplan[c] if x['group'] == 'nothing'], [x for x in byplan[c] if x['group'] != 'nothing']
        if a_ and b_: d3.append(sh(a_) - sh(b_))
    r3, lo3, hi3, n3 = tint(d3)
    P(f'\n== R3 == findings of the group "a test that can pass with nothing there" ({sum(1 for v in FIND.values() for f in v if f["group"] == "nothing")} findings): had by a reader {sh([x for x in pairs if x["group"] == "nothing"]):.3f}; the other findings {sh([x for x in pairs if x["group"] != "nothing"]):.3f}; the difference, plan by plan ({n3} plans with both kinds): {r3:+.3f} (range {lo3:+.3f} to {hi3:+.3f})')
    v3 = 'HELD' if r3 < 0 and hi3 < 0 else 'FAILED'; P(f'R3 (below 0, and the high end of the range below 0): {v3}')
    def union(rows, arms=('plain', 'list'), k='both'):
        got = collections.defaultdict(int)
        for x in rows:
            key = (x['plan'], x['g'], id(x) if False else 0)
            got[(x['plan'], x['g'])] |= (x[k] if x['arm'] in arms else 0)
        return mean(list(got.values()))
    def union_r(rows, arms=('plain', 'list'), k='both'):          # under redrawing a plan can come twice: count its findings each time
        tot = n = 0
        seen = collections.defaultdict(list)
        for x in rows: seen[x['plan']].append(x)
        cnt = collections.Counter(x['plan'] for x in rows)
        for c, xs in seen.items():
            times = cnt[c] // (len(FIND[c]) * 4)
            got = collections.defaultdict(int)
            for x in xs: got[x['g']] |= (x[k] if x['arm'] in arms else 0)
            tot += times * sum(got.values()); n += times * len(got)
        return tot / n if n else None
    r4 = union(pairs); lo4, hi4 = rng(byplan, union_r, nr)
    P(f'\n== R4 == all four readers of a plan together have, of its findings: {r4:.3f} ({round(r4 * nf)} of {nf}; range {lo4:.3f} to {hi4:.3f}); by either judge {union(pairs, k="either"):.3f}; the two plain readers together {union(pairs, ("plain",)):.3f}; the two given the lists {union(pairs, ("list",)):.3f}')
    v4 = 'HELD' if r4 >= 0.5 else 'FAILED'; P(f'R4 (a half or more): {v4}' + (' at the edge (the range crosses 0.5)' if lo4 < 0.5 <= hi4 else ''))
    P('\n== Printed with no line ==')
    for w in ('S', 'M'): P(f'the checker\'s {"serious" if w == "S" else "moderate"} findings ({sum(1 for v in FIND.values() for f in v if f["weight"] == w)}): had by a reader {sh([x for x in pairs if x["weight"] == w]):.3f}; by all four together {union([x for x in pairs if x["weight"] == w]):.3f}')
    for gname in ('nothing', 'other', 'none'): P(f'group "{gname}" ({sum(1 for v in FIND.values() for f in v if f["group"] == gname)} findings): had by a plain reader {sh([x for x in pairs if x["group"] == gname and x["arm"] == "plain"]):.3f}, by one given the lists {sh([x for x in pairs if x["group"] == gname and x["arm"] == "list"]):.3f}, by all four together {union([x for x in pairs if x["group"] == gname]):.3f}')
    P('plan  findings  plain  lists  all four together  (by both judges)')
    for p in PLANS:
        c = p['plan']; P(f'{c}   {len(FIND[c]):2d}       {sh(plain(byplan[c])):.2f}   {sh(lst(byplan[c])):.2f}   {union(byplan[c]):.2f}')
    nobody = [(x['plan'], x['g']) for x in pairs]; had = collections.defaultdict(int)
    for x in pairs: had[(x['plan'], x['g'])] += x['both']
    P('findings had by 0, 1, 2, 3, 4 of the four readers: ' + ', '.join(str(sum(1 for v in had.values() if v == k)) for k in range(5)))
    P(f'\nVERDICTS  R1 {v1}  R2 {v2}  R3 {v3}  R4 {v4}')
    return dict(v1=v1, v2=v2, v3=v3, v4=v4, r1=r1, r2=r2, r3=r3, r4=r4)
def dry():
    R = random.Random(11)
    def world(name, nset=40):
        t = collections.Counter(); r1s = []
        for s in range(nset):
            J1, J2 = {}, {}
            for p in PLANS:
                c = p['plan']
                for fd in FIND[c]:
                    hard = R.random()          # how hard this finding is to see: shared by the four readers
                    for rid in [r for r in ARM if PL[r] == c]:
                        if name == 'chance': pr = 0.0
                        elif name == 'quarter': pr = 0.25
                        elif name == 'lists+0.08': pr = 0.25 + (0.08 if ARM[rid] == 'list' else 0)
                        elif name == 'lists+0.15': pr = 0.25 + (0.15 if ARM[rid] == 'list' else 0)
                        elif name == 'nothing-0.15': pr = 0.30 - (0.15 if fd['group'] == 'nothing' else 0)
                        elif name == 'twothirds': pr = 0.65
                        has = (hard < pr * 1.6) and R.random() < 1 / 1.6 if pr else False          # findings differ in hardness: the readers' hits go together
                        for J in (J1, J2):
                            yes = (has and R.random() < 0.9) or (R.random() < 0.04)          # a judge misses one true match in ten and gives one false in twenty-five
                            J[(c, fd['g'], rid)] = 1 if yes else 0
            v = score(J1, J2, quiet=True, nr=300)
            for k in ('v1', 'v2', 'v3', 'v4'): t[k] += v[k] == 'HELD'
            r1s.append(v['r1'])
        print(f'world {name:13s}: R1 held {t["v1"]:2d} of {nset}, R2 {t["v2"]:2d}, R3 {t["v3"]:2d}, R4 {t["v4"]:2d}; R1\'s figure {min(r1s):.3f} to {max(r1s):.3f}')
    for w in ('chance', 'quarter', 'lists+0.08', 'lists+0.15', 'nothing-0.15', 'twothirds'): world(w)
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry()
    else:
        J1, b1 = judged(1); J2, b2 = judged(2)
        print(f'judge 1: {len(b1)} things noted; judge 2: {len(b2)}')
        for b in b1 + b2: print('   ', b)
        score(J1, J2)
