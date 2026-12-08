#!/usr/bin/env python3
# Scores "which second reader?": how many of the checker's findings on a plan does a fresh reader of the plan find?
#   score.py sealed      the judges' real replies (judge/Pxx-j1.reply.txt, judge/Pxx-j2.reply.txt)
#   score.py dry         made-up judgments in eight worlds, 40 sets each
# A reader HAS a finding when BOTH judges give it an item of that reader's list (the stricter count); "either" is the looser.
# THE FOREIGN LIST: each judge's batch holds a fifth list, a reader's list for another plan. Both judges matching a finding to it is a false match.
#   F = the number of such false matches among the 78 pairs of a finding and its foreign list; f = F / 78.
#   If F is 4 or more, the judging matches by likeness: R1 and R4 are told as "I cannot tell".
#   Otherwise R1 is told with f beside it, and R4 holds CLEAR only if its figure less four times f is a half or more.
# Ranges for R1 and R4: the 13 plans drawn again 2,000 times with replacement (seed 20261218), 2.5th and 97.5th centiles.
# Ranges for R2 and R3, which compare: each plan gives one difference, and the range is their mean give or take t times its standard error
# (Student's t for the number of plans less one, 19 times in 20). In the first dry run the redrawing of 13 plans gave ranges too narrow for these two.
# R3 is over the findings the checker marked "sheet" (a reader with the sheet alone could name what is wrong); the figure over all findings is printed beside it.
# How a judge's reply is read (fixed before any reply existed): a line is "G" and a number (capital or small), then for each of the letters V to Z the
# letter followed by a number; a number above 0 is a match. A finding with no line, or a letter missing from its line, counts as no match and is printed.
import csv, os, sys, re, random, collections, statistics
B = os.path.expanduser('~/second/')
rd = lambda p: list(csv.DictReader(open(B + p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
PLANS = rd('out/plans.tsv'); ARM = {r['reader']: r['arm'] for r in rd('out/readers.tsv')}; PL = {r['reader']: r['plan'] for r in rd('out/readers.tsv')}
FIND = {p['plan']: rd(f'findings/{p["plan"]}.tsv') for p in PLANS}; NF = sum(len(v) for v in FIND.values())
def lists():
    L = collections.defaultdict(dict); N = {}
    if os.path.exists(B + 'out/lists.tsv'):
        for r in rd('out/lists.tsv'): L[r['plan']][r['letter']] = r['reader']; N[(r['plan'], r['reader'])] = int(r['items'])
    return L, N
def judged(j):
    L, N = lists(); out = {}; bad = []
    for p in PLANS:
        code = p['plan']; f = B + f'judge/{code}-j{j}.reply.txt'; got = {}
        if os.path.exists(f):
            for line in open(f, encoding='utf-8'):
                m = re.match(r'^[^A-Za-z0-9]*([Gg]\d+)\s*:?(.*)$', line.strip())
                if not m:
                    if line.strip(): bad.append((code, j, 'not read: ' + line.strip()[:60]))
                    continue
                g = m.group(1).upper()
                if g in got: bad.append((code, j, 'a second line for ' + g)); continue
                got[g] = {a.upper(): int(b) for a, b in re.findall(r'\b([V-Zv-z])\s*[:=]?\s*(\d+)\b', m.group(2))}
        for fd in FIND[code]:
            g = fd['g']
            if g not in got: bad.append((code, j, f'no line for {g}'))
            for letter in 'VWXYZ':
                who = L[code].get(letter, letter)
                if g in got and letter not in got[g]: bad.append((code, j, f'{g}: no answer for list {letter}'))
                v = got.get(g, {}).get(letter, 0)
                if v > N.get((code, who), 99): bad.append((code, j, f'{g}: item {v} of list {letter}, which has {N[(code, who)]}'))
                out[(code, g, who)] = v
    return out, bad
def rng(byplan, fn, n=2000, seed=20261218):
    R = random.Random(seed); P = sorted(byplan); got = []
    for _ in range(n):
        v = fn([(c, k) for k, c in enumerate(R.choice(P) for _ in P)])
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
    pairs = []; foreign = []          # one row for each finding and each reader of its plan; and one for each finding and its plan's foreign list
    for p in PLANS:
        code = p['plan']
        for fd in FIND[code]:
            for rid in [r for r in ARM if PL[r] == code]:
                a, b = J1.get((code, fd['g'], rid), 0), J2.get((code, fd['g'], rid), 0)
                pairs.append(dict(plan=code, g=fd['g'], reader=rid, arm=ARM[rid], weight=fd['weight'], group=fd['group'], needs=fd['needs'], both=int(a > 0 and b > 0), either=int(a > 0 or b > 0), j1=int(a > 0), j2=int(b > 0), same=int(a > 0 and a == b)))
            fk = [k for k in J1 if k[0] == code and k[1] == fd['g'] and str(k[2]).startswith('foreign')]
            for k in fk: foreign.append(int(J1[k] > 0 and J2.get(k, 0) > 0))
    byplan = collections.defaultdict(list)
    for x in pairs: byplan[x['plan']].append(x)
    sh = lambda rows, k='both': mean([x[k] for x in rows])
    plain = lambda rows: [x for x in rows if x['arm'] == 'plain']; lst = lambda rows: [x for x in rows if x['arm'] == 'list']
    rows_of = lambda draw: [x for c, k in draw for x in byplan[c]]
    P(f'{len(PLANS)} plans, {NF} findings of the checker, {len(ARM)} readers, {len(pairs)} pairs of a finding and a reader of its plan')
    P(f'the judges: both say the reader has the finding in {sum(x["both"] for x in pairs)} pairs (the same item of the list in {sum(x["same"] for x in pairs)}), one of them only in {sum(x["either"] - x["both"] for x in pairs)}, neither in {sum(1 - x["either"] for x in pairs)}; judge 1 says yes in {sum(x["j1"] for x in pairs)}, judge 2 in {sum(x["j2"] for x in pairs)}')
    F = sum(foreign); f = F / len(foreign) if foreign else 0.0; cannot = F >= 4
    P(f'\n== THE FOREIGN LISTS == {len(foreign)} pairs of a finding and a list written for another plan; both judges match {F} of them (f = {f:.3f}); 4 or more means the judging matches by likeness: {"FIRES: R1 and R4 are I CANNOT TELL" if cannot else "does not fire"}')
    r1 = sh(plain(pairs)); lo, hi = rng(byplan, lambda d: sh(plain(rows_of(d))), nr)
    P(f'\n== R1 == a plain reader has, of the checker\'s findings: by both judges {r1:.3f} (range {lo:.3f} to {hi:.3f}); by either {sh(plain(pairs), "either"):.3f}; with f = {f:.3f} beside it')
    v1 = 'HELD' if 0.10 <= r1 <= 0.35 else 'FAILED'; P(f'R1 (by both, between 0.10 and 0.35): {v1}' + (' at the edge (a bound lies inside the range)' if (lo < 0.10 <= hi or lo <= 0.35 < hi) else '') + (' -- but the foreign lists fire: I CANNOT TELL' if cannot else ''))
    d2 = [sh(lst(byplan[c])) - sh(plain(byplan[c])) for c in sorted(byplan)]; r2, lo2, hi2, n2 = tint(d2)
    P(f'\n== R2 == a reader given the lists has {sh(lst(pairs)):.3f} (by either {sh(lst(pairs), "either"):.3f}); the lists less plain, plan by plan ({n2} plans): {r2:+.3f} (range {lo2:+.3f} to {hi2:+.3f}); plans where the lists\' readers have more: {sum(1 for x in d2 if x > 0)}, fewer: {sum(1 for x in d2 if x < 0)}, the same: {sum(1 for x in d2 if x == 0)}')
    v2 = 'HELD' if r2 > 0 and lo2 > 0 else 'FAILED'; P(f'R2 (above 0, and the low end of the range above 0): {v2}')
    def groupdiff(rows_by_plan, only_sheet):
        d = []
        for c in sorted(rows_by_plan):
            rr = [x for x in rows_by_plan[c] if x['needs'] == 'sheet' or not only_sheet]
            a_, b_ = [x for x in rr if x['group'] == 'nothing'], [x for x in rr if x['group'] != 'nothing']
            if a_ and b_: d.append(sh(a_) - sh(b_))
        return d
    d3 = groupdiff(byplan, True); r3, lo3, hi3, n3 = tint(d3); d3a = groupdiff(byplan, False); r3a, lo3a, hi3a, n3a = tint(d3a)
    S_ = [x for x in pairs if x['needs'] == 'sheet']
    P(f'\n== R3 == of the findings a reader with the sheet alone could name ({sum(1 for v in FIND.values() for q in v if q["needs"] == "sheet")}): the group "a test that can pass with nothing there" ({sum(1 for v in FIND.values() for q in v if q["needs"] == "sheet" and q["group"] == "nothing")} findings) is had by a reader {sh([x for x in S_ if x["group"] == "nothing"]):.3f}; the others ({sum(1 for v in FIND.values() for q in v if q["needs"] == "sheet" and q["group"] != "nothing")}) {sh([x for x in S_ if x["group"] != "nothing"]):.3f}; the difference, plan by plan ({n3} plans with both kinds): {r3:+.3f} (range {lo3:+.3f} to {hi3:+.3f})')
    P(f'   over all {NF} findings, with no line on it: {sh([x for x in pairs if x["group"] == "nothing"]):.3f} against {sh([x for x in pairs if x["group"] != "nothing"]):.3f}; plan by plan ({n3a} plans) {r3a:+.3f} (range {lo3a:+.3f} to {hi3a:+.3f})')
    v3 = 'HELD' if r3 < 0 and hi3 < 0 else 'FAILED'; P(f'R3 (below 0, and the high end of the range below 0): {v3}')
    def union(rows, arms=('plain', 'list'), k='both'):
        got = collections.defaultdict(int)
        for x in rows: got[(x['plan'], x['g'], x.get('_k', 0))] |= (x[k] if x['arm'] in arms else 0)
        return mean(list(got.values()))
    def union_draw(draw):
        rows = []
        for c, k in draw: rows += [dict(x, _k=k) for x in byplan[c]]
        return union(rows)
    r4 = union(pairs); lo4, hi4 = rng(byplan, union_draw, nr)
    P(f'\n== R4 == all four readers of a plan together have, of its findings: {r4:.3f} ({round(r4 * NF)} of {NF}; range {lo4:.3f} to {hi4:.3f}); by either judge {union(pairs, k="either"):.3f}; less four times f: {r4 - 4 * f:.3f}; the two plain readers together {union(pairs, ("plain",)):.3f}; the two given the lists {union(pairs, ("list",)):.3f}')
    v4 = 'HELD' if r4 >= 0.5 else 'FAILED'
    P(f'R4 (a half or more): {v4}' + (' at the edge (0.5 lies inside the range)' if lo4 < 0.5 <= hi4 else '') + ((' and CLEAR of the judges\' false matches' if r4 - 4 * f >= 0.5 else ' but NOT CLEAR of the judges\' false matches (less four times f it is under a half)') if v4 == 'HELD' and not cannot else '') + (' -- but the foreign lists fire: I CANNOT TELL' if cannot else ''))
    P('\n== Printed with no line ==')
    P(f'over the {len(S_) // 4} findings a reader with the sheet alone could name: a plain reader has {sh(plain(S_)):.3f}, one given the lists {sh(lst(S_)):.3f}, all four together {union(S_):.3f}; over the {(len(pairs) - len(S_)) // 4} that need more than the sheet: a reader has {sh([x for x in pairs if x["needs"] != "sheet"]):.3f}, all four together {union([x for x in pairs if x["needs"] != "sheet"]):.3f}')
    for w in ('S', 'M'): P(f'the checker\'s {"serious" if w == "S" else "moderate"} findings ({sum(1 for v in FIND.values() for q in v if q["weight"] == w)}): had by a reader {sh([x for x in pairs if x["weight"] == w]):.3f}; by all four together {union([x for x in pairs if x["weight"] == w]):.3f}')
    for gname in ('nothing', 'other', 'none'): P(f'group "{gname}" ({sum(1 for v in FIND.values() for q in v if q["group"] == gname)} findings): had by a plain reader {sh([x for x in pairs if x["group"] == gname and x["arm"] == "plain"]):.3f}, by one given the lists {sh([x for x in pairs if x["group"] == gname and x["arm"] == "list"]):.3f}, by all four together {union([x for x in pairs if x["group"] == gname]):.3f}')
    L, N = lists()
    if N:
        for a in ('plain', 'list'):
            ns = [N[(PL[r], r)] for r in ARM if ARM[r] == a and (PL[r], r) in N]
            hit = collections.defaultdict(set)
            for (c, g, who), v in J1.items():
                if who in ARM and ARM[who] == a and v > 0 and J2.get((c, g, who), 0) == v: hit[who].add(v)
            tot = sum(ns); P(f'lists of the arm "{a}": {len(ns)} lists; items in a list: middle {statistics.median(ns)}, mean {mean(ns):.1f}; of their {tot} items, {sum(len(v) for v in hit.values())} are matched to a finding by both judges (the same item): {sum(len(v) for v in hit.values()) / tot:.3f}')
    P('plan  findings  plain  lists  all four together  (by both judges)')
    for p in PLANS:
        c = p['plan']; P(f'{c}   {len(FIND[c]):2d}       {sh(plain(byplan[c])):.2f}   {sh(lst(byplan[c])):.2f}   {union(byplan[c]):.2f}')
    had = collections.defaultdict(int)
    for x in pairs: had[(x['plan'], x['g'])] += x['both']
    P('findings had by 0, 1, 2, 3, 4 of the four readers: ' + ', '.join(str(sum(1 for v in had.values() if v == k)) for k in range(5)))
    P(f'\nVERDICTS  R1 {v1}  R2 {v2}  R3 {v3}  R4 {v4}   THE FOREIGN LISTS: {F} of {len(foreign)} matched by both judges, {"FIRES (R1 and R4: I cannot tell)" if cannot else "quiet"}')
    return dict(v1=v1, v2=v2, v3=v3, v4=v4, r1=r1, r2=r2, r3=r3, r4=r4, F=F, cannot=cannot, clear=(r4 - 4 * f >= 0.5))
def dry():
    R = random.Random(11)
    def world(name, nset=40):
        t = collections.Counter(); r1s = []; Fs = []
        for s in range(nset):
            J1, J2 = {}, {}
            for p in PLANS:
                c = p['plan']
                for fd in FIND[c]:
                    hard = R.random()          # how hard this finding is to see: shared by the four readers
                    for rid in [r for r in ARM if PL[r] == c] + ['foreign:x']:
                        fo = rid.startswith('foreign')
                        if name in ('chance', 'alike0.05', 'alike0.12') or fo: pr = 0.0
                        elif name == 'quarter': pr = 0.25
                        elif name == 'lists+0.08': pr = 0.25 + (0.08 if ARM[rid] == 'list' else 0)
                        elif name == 'lists+0.15': pr = 0.25 + (0.15 if ARM[rid] == 'list' else 0)
                        elif name == 'nothing-0.15': pr = 0.30 - (0.15 if fd['group'] == 'nothing' and fd['needs'] == 'sheet' else 0)
                        elif name == 'twothirds': pr = 0.65
                        has = (hard < pr * 1.6) and R.random() < 1 / 1.6 if pr else False          # findings differ in hardness: the readers' hits go together
                        alike = R.random() < {'alike0.05': 0.05, 'alike0.12': 0.12}.get(name, 0.0)          # both judges make the same false match
                        for J in (J1, J2):
                            yes = alike or (has and R.random() < 0.9) or (R.random() < 0.04)          # a judge misses one true match in ten and gives one false in twenty-five
                            J[(c, fd['g'], rid)] = 1 if yes else 0
            v = score(J1, J2, quiet=True, nr=300)
            for k in ('v1', 'v2', 'v3', 'v4'): t[k] += v[k] == 'HELD'
            t['cannot'] += v['cannot']; t['r1told'] += (v['v1'] == 'HELD' and not v['cannot']); t['r4clear'] += (v['v4'] == 'HELD' and v['clear'] and not v['cannot'])
            r1s.append(v['r1']); Fs.append(v['F'])
        print(f'world {name:13s}: R1 held {t["v1"]:2d} of {nset} (and told, the guard quiet: {t["r1told"]:2d}), R2 {t["v2"]:2d}, R3 {t["v3"]:2d}, R4 {t["v4"]:2d} (held clear: {t["r4clear"]:2d}); R1\'s figure {min(r1s):.3f} to {max(r1s):.3f}; foreign lists matched by both judges {min(Fs)} to {max(Fs)} of 78, the guard fired in {t["cannot"]:2d}')
    for w in ('chance', 'alike0.05', 'alike0.12', 'quarter', 'lists+0.08', 'lists+0.15', 'nothing-0.15', 'twothirds'): world(w)
if __name__ == '__main__':
    if sys.argv[1] == 'dry': dry()
    else:
        J1, b1 = judged(1); J2, b2 = judged(2)
        print(f'judge 1: {len(b1)} things noted; judge 2: {len(b2)}')
        for b in b1 + b2: print('   ', b)
        score(J1, J2)
