#!/usr/bin/env python3
# Scores "more readers": four NEW fresh readers (r5 to r8) for each of the thirteen plans of "which second reader?", judged as the first four were.
#   score_more.py sealed      the new judges' real replies (more/judge/Pxx-j1.reply.txt, Pxx-j2.reply.txt)
#   score_more.py dry         made-up judgments in eight worlds, 40 sets each, laid over the REAL first round
# A reader HAS a finding when BOTH judges give it an item of that reader's list, as in the first round.
# From the first round (its locked output): for each of the checker's 78 findings, how many of the plan's first four readers have it (0 to 4): 19, 4, 6, 6, 43.
#   M1  of the 19 findings that none of the first four has, at most 3 are had by at least one of the four new readers
#   M2  a new reader has between 0.62 and 0.70 of the 78 findings (the share over all 312 pairs of a finding and a new reader of its plan)
#   M3  of the 43 findings that all of the first four have, 37 or more are had by all four new readers
# THE FOREIGN LIST, as before: each judge's pile holds a fifth list, a new reader's list for another plan. F = the number of the 78 pairs of a finding
#   and its foreign list that both judges match. If F is 4 or more the judging matches by likeness and all three lines are "I cannot tell".
# The range printed beside M2: the 13 plans drawn again 2,000 times (seed 20261224), 2.5th and 97.5th centiles. M1 and M3 are counts; what they do
#   with nothing there, or with the judges looser or stricter, is in the dry run.
# How a judge's reply is read: as in the first round's score.py (a line "G" and a number, then for each letter V to Z the letter and a number;
#   above 0 is a match; a finding with no line, or a letter missing, counts as no match and is printed).
import csv, os, sys, re, random, collections, math
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'
sys.path.insert(0, B); _argv = sys.argv; sys.argv = ['x', 'none']
import score as S          # the first round's locked scoring program: its tables and its reading of the first judges
sys.argv = _argv
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
PLANS = [p['plan'] for p in S.PLANS]; FIND = S.FIND; NEW = {r['reader']: r['plan'] for r in rd(M + 'out/readers-more.tsv')}
OJ1, _ = S.judged(1); OJ2, _ = S.judged(2)
OLD = {(c, fd['g']): sum(1 for r in S.ARM if S.PL[r] == c and OJ1.get((c, fd['g'], r), 0) > 0 and OJ2.get((c, fd['g'], r), 0) > 0) for c in PLANS for fd in FIND[c]}
assert [sum(1 for v in OLD.values() if v == k) for k in range(5)] == [19, 4, 6, 6, 43]
def lists():
    L = collections.defaultdict(dict); N = {}
    if os.path.exists(M + 'out/lists-more.tsv'):
        for r in rd(M + 'out/lists-more.tsv'): L[r['plan']][r['letter']] = r['reader']; N[(r['plan'], r['reader'])] = int(r['items'])
    return L, N
def judged(j):
    L, N = lists(); out = {}; bad = []
    for code in PLANS:
        f = M + f'judge/{code}-j{j}.reply.txt'; got = {}
        if os.path.exists(f):
            for line in open(f, encoding='utf-8'):
                m = re.match(r'^[^A-Za-z0-9]*([Gg]\d+)\s*:?(.*)$', line.strip())
                if not m:
                    if line.strip(): bad.append((code, j, 'not read: ' + line.strip()[:60]))
                    continue
                g = m.group(1).upper()
                if g in got: bad.append((code, j, 'a second line for ' + g)); continue
                got[g] = {a.upper(): int(b) for a, b in re.findall(r'\b([V-Zv-z])\s*[:=]?\s*(\d+)\b', m.group(2))}
        else: bad.append((code, j, 'no reply file'))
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
def rng(fn, n=2000, seed=20261224):
    R = random.Random(seed); got = []
    for _ in range(n): got.append(fn([R.choice(PLANS) for _ in PLANS]))
    got.sort(); return got[int(0.025 * n)], got[int(0.975 * n) - 1]
def score(J1, J2, quiet=False, nr=2000):
    say = (lambda *a: None) if quiet else print
    readers = {c: sorted(r for r in NEW if NEW[r] == c) for c in PLANS}
    both = lambda c, g, r: J1.get((c, g, r), 0) > 0 and J2.get((c, g, r), 0) > 0
    either = lambda c, g, r: J1.get((c, g, r), 0) > 0 or J2.get((c, g, r), 0) > 0
    NK = {(c, fd['g']): sum(both(c, fd['g'], r) for r in readers[c]) for c in PLANS for fd in FIND[c]}          # how many of the four NEW readers have it
    NKe = {(c, fd['g']): sum(either(c, fd['g'], r) for r in readers[c]) for c in PLANS for fd in FIND[c]}
    fo = [(c, fd['g'], w) for c in PLANS for fd in FIND[c] for w in set(k[2] for k in J1 if k[0] == c and k[1] == fd['g']) if str(w).startswith('foreign')]
    F = sum(1 for c, g, w in fo if both(c, g, w)); Fe = sum(1 for c, g, w in fo if either(c, g, w)); cannot = F >= 4
    pairs = [(c, fd['g'], r) for c in PLANS for fd in FIND[c] for r in readers[c]]
    yy = sum(both(*p) for p in pairs); one = sum(either(*p) and not both(*p) for p in pairs); same = sum(both(*p) and J1[p] == J2[p] for p in pairs)
    say(f'{len(PLANS)} plans, {len(NK)} findings of the checker, {sum(len(v) for v in readers.values())} new readers, {len(pairs)} pairs of a finding and a new reader of its plan')
    say(f'the judges: both say the reader has the finding in {yy} pairs (the same item of the list in {same}), one of them only in {one}, neither in {len(pairs) - yy - one}')
    say(f'\n== THE FOREIGN LISTS == {len(fo)} pairs of a finding and a list written for another plan; both judges match {F} of them (either judge {Fe}); 4 or more means the judging matches by likeness: ' + ('FIRES: all three lines are "I cannot tell"' if cannot else 'does not fire'))
    zero = [k for k, v in OLD.items() if v == 0]; four = [k for k, v in OLD.items() if v == 4]
    m1 = sum(1 for k in zero if NK[k] > 0); m1e = sum(1 for k in zero if NKe[k] > 0); v1 = 'HELD' if m1 <= 3 else 'FAILED'
    say(f'\n== M1 == of the {len(zero)} findings that none of the first four readers has, the four new readers between them have {m1} (by either judge {m1e}); pairs of such a finding and a new reader that both judges match: {sum(NK[k] for k in zero)} of {4 * len(zero)}')
    for k in zero:
        if NKe[k] > 0:
            fd = [f for f in FIND[k[0]] if f['g'] == k[1]][0]; say(f'   {k[0]} {k[1]} ({fd["needs"]}{":" + fd["kind"] if fd["kind"] else ""}; {fd["weight"]}): had by {NK[k]} of the four new readers by both judges, {NKe[k]} by either')
    say(f'M1 (at most 3): {v1}')
    share = lambda ps: sum(NK[(c, fd["g"])] for c in ps for fd in FIND[c]) / (4 * sum(len(FIND[c]) for c in ps))
    m2 = yy / len(pairs); lo, hi = rng(share, nr); v2 = 'HELD' if 0.62 <= m2 <= 0.70 else 'FAILED'
    say(f'\n== M2 == a new reader has, of the checker\'s findings: by both judges {m2:.3f} ({yy} of {len(pairs)}; range {lo:.3f} to {hi:.3f}); by either {(yy + one) / len(pairs):.3f}; the first four readers had 0.660 (206 of 312)')
    say(f'M2 (between 0.62 and 0.70): {v2}')
    m3 = sum(1 for k in four if NK[k] == 4); v3 = 'HELD' if m3 >= 37 else 'FAILED'
    say(f'\n== M3 == of the {len(four)} findings that all of the first four readers have, all four new readers have {m3}; three of them {sum(1 for k in four if NK[k] == 3)}, two {sum(1 for k in four if NK[k] == 2)}, one {sum(1 for k in four if NK[k] == 1)}, none {sum(1 for k in four if NK[k] == 0)}')
    say(f'M3 (37 or more): {v3}')
    if not quiet:
        print('\n== Printed with no line ==')
        print('the first four readers (down) against the four new readers (across: 0, 1, 2, 3, 4 of them have the finding):')
        for a in range(5): print(f'   {a} of the first four: ' + '  '.join(f'{sum(1 for k in OLD if OLD[k] == a and NK[k] == b):2d}' for b in range(5)) + f'   ({sum(1 for k in OLD if OLD[k] == a)} findings)')
        tot = {k: OLD[k] + NK[k] for k in OLD}
        print('findings had by 0, 1, ... 8 of the eight readers: ' + ', '.join(str(sum(1 for v in tot.values() if v == a)) for a in range(9)))
        print(f'the four new readers of a plan together have {sum(1 for v in NK.values() if v > 0)} of 78 ({sum(1 for v in NK.values() if v > 0) / 78:.3f}; the first four had 59, 0.756); all eight together {sum(1 for v in tot.values() if v > 0)} of 78 ({sum(1 for v in tot.values() if v > 0) / 78:.3f})')
        print('how the share grows with the number of readers (the mean over every choice of so many of a plan\'s eight): ' + ', '.join(f'{m}: {sum(1 - math.comb(8 - v, m) / math.comb(8, m) for v in tot.values()) / 78:.3f}' for m in range(1, 9)))
        f1 = sum(1 for v in tot.values() if v == 1); f2 = sum(1 for v in tot.values() if v == 2)
        print(f'the old way from print (Chao), on all eight: named once {f1}, twice {f2}: findings nameable and not yet named ' + (f'{f1 * f1 / (2 * f2):.1f}' if f2 else 'not defined') + f'; the checker\'s list holds {sum(1 for v in tot.values() if v == 0)} that none of the eight has')
        print('by the checker\'s mark before the first lock, findings none of the eight has: ' + '; '.join(f'{nm}: {sum(1 for k in tot if tot[k] == 0 and sel([f for f in FIND[k[0]] if f["g"] == k[1]][0]))} of {sum(1 for k in tot if sel([f for f in FIND[k[0]] if f["g"] == k[1]][0]))}' for nm, sel in (('needing the program', lambda f: f['kind'] == 'program'), ('the others', lambda f: f['kind'] != 'program'))))
        print('plan  findings  a new reader  the four new together  all eight together')
        for c in PLANS:
            n = len(FIND[c]); print(f'{c}   {n:2d}       {sum(NK[(c, fd["g"])] for fd in FIND[c]) / (4 * n):.2f}          {sum(1 for fd in FIND[c] if NK[(c, fd["g"])] > 0) / n:.2f}                {sum(1 for fd in FIND[c] if tot[(c, fd["g"])] > 0) / n:.2f}')
        L, N = lists(); items = sum(v for (c, w), v in N.items() if not str(w).startswith('foreign')); used = set((p[0], p[2], J1[p]) for p in pairs if both(*p) and J1[p] == J2[p])
        print(f'the new readers\' lists: {items} items; matched to a finding by both judges (the same item): {len(used)} ({len(used) / items:.3f})' if items else '')
        print(f'\nVERDICTS  M1 {v1}  M2 {v2}  M3 {v3}   THE FOREIGN LISTS: {F} of {len(fo)} matched by both judges, ' + ('THE GUARD FIRES: all three are "I cannot tell"' if cannot else 'quiet'))
    return dict(v1=v1, v2=v2, v3=v3, m1=m1, m2=m2, m3=m3, F=F, cannot=cannot)
def dry():
    R = random.Random(12)
    # The chance that one new reader has a finding, given how many of the first four had it: drawn from the mixture of chances that fits the first
    # round's five counts best, no shape assumed (as model.py; it puts nearly all findings near 0, near a half, or near 1).
    import numpy as np
    n = np.array([19, 4, 6, 6, 43]); P = np.linspace(0.0, 1.0, 101); Bm = np.array([[math.comb(4, k) * q ** k * (1 - q) ** (4 - k) for q in P] for k in range(5)]); w = np.ones(101) / 101
    for _ in range(20000):
        post = Bm * w; post /= post.sum(1, keepdims=True); w = (n[:, None] * post).sum(0) / 78
    post = Bm * w; post /= post.sum(1, keepdims=True); PL_ = [float(x) for x in P]; POST = [[float(x) for x in post[k]] for k in range(5)]
    mid = [(q, x) for q, x in zip(PL_, POST[0])]          # for the worlds that make the nineteen reachable, the others stay as fitted
    def world(name, nset=40):
        t = collections.Counter(); m1s, m2s, m3s, Fs = [], [], [], []
        for s in range(nset):
            J1, J2 = {}, {}
            for c in PLANS:
                for fd in FIND[c]:
                    k = OLD[(c, fd['g'])]; p = R.choices(PL_, weights=POST[k])[0]
                    if name == 'smooth': p = R.betavariate(0.23 + k, 0.12 + 4 - k)          # one smooth spread of chances, fitted to the first round
                    if name == 'reach0.10' and k == 0: p = 0.10
                    if name == 'reach0.25' and k == 0: p = 0.25
                    if name == 'reach0.50' and k == 0: p = 0.50
                    if name == 'weaker': p *= 0.85          # the new readers a little worse than the first
                    for rid in [r for r in NEW if NEW[r] == c] + ['foreign:x']:
                        has = (not rid.startswith('foreign')) and R.random() < p
                        alike = R.random() < {'looser0.03': 0.03, 'looser0.08': 0.08}.get(name, 0.0)          # both judges make the same false match
                        miss = name == 'stricter' and R.random() < 0.15          # both judges pass over the same true match
                        for J in (J1, J2):
                            yes = alike or (has and not miss and R.random() < 0.995) or (R.random() < 0.003)          # a judge alone: misses one true match in two hundred, gives three false in a thousand (in the first round the two differed in 4 pairs of 312)
                            J[(c, fd['g'], rid)] = 1 if yes else 0
            v = score(J1, J2, quiet=True, nr=200)
            for kk in ('v1', 'v2', 'v3'): t[kk] += v[kk] == 'HELD'
            t['cannot'] += v['cannot']; t['said'] += (v['v1'] == 'HELD' and v['v2'] == 'HELD' and not v['cannot'])
            m1s.append(v['m1']); m2s.append(v['m2']); m3s.append(v['m3']); Fs.append(v['F'])
        print(f'world {name:11s}: M1 held {t["v1"]:2d} of {nset}, M2 {t["v2"]:2d}, M3 {t["v3"]:2d}; "more readers do not reach the rest" said (M1 and M2 held, the guard quiet) in {t["said"]:2d}; the guard fired in {t["cannot"]:2d}; '
              f'M1\'s count {min(m1s)} to {max(m1s)} (middle {sorted(m1s)[nset // 2]}), M2\'s share {min(m2s):.3f} to {max(m2s):.3f}, M3\'s count {min(m3s)} to {max(m3s)}, foreign matches {min(Fs)} to {max(Fs)}')
    for w in ('structural', 'smooth', 'reach0.10', 'reach0.25', 'reach0.50', 'weaker', 'stricter', 'looser0.03', 'looser0.08'): world(w)
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'dry': dry()
    elif len(sys.argv) > 1 and sys.argv[1] == 'sealed':
        J1, b1 = judged(1); J2, b2 = judged(2); print(f'judge 1: {len(b1)} things noted; judge 2: {len(b2)}')
        for b in b1 + b2: print('   ', *b)
        score(J1, J2)
