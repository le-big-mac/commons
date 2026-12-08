#!/usr/bin/env python3
# Scores "more readers": four NEW fresh readers (r5 to r8) for each of the thirteen plans of "which second reader?".
#   score_more.py sealed      the new judges' real replies (more/judge/Pxx-a-j1.reply.txt, Pxx-a-j2, Pxx-b-j1, Pxx-b-j2)
#   score_more.py dry [N]     made-up judgments in many worlds, N sets each (400 if not given), laid over the REAL first round
# THE NEW JUDGING. Each plan has two piles (a, b), each with two NEW lists, two OLD lists and a FOREIGN list, and two judges. A reader, old or new,
# HAS a finding when both judges of its pile give it an item of that reader's list (the same item or not; how often the same is printed).
# So the first four readers and the new four stand before the same judges. THE OLD JUDGING is the first round's (~/second/score.py reads it).
#   the nineteen   the findings that none of the first four has by the OLD judging (19 of 78)
#   THE SET        those of the nineteen that none of the first four has by the NEW judging either (19 less C; C is printed with the findings)
#   M1  of the set, at most 1 is had by at least one of the four new readers
#   X   the number of ALL nineteen that a new reader has, set beside C: the new judging's looseness falls on old and new lists alike, so X less C is
#       what the new readers have of the nineteen beyond what the same judges give the first four (printed; the reading rule for "reach" uses it)
#   M2  over the 59 findings outside the nineteen, a new reader's share less an old reader's share, both by the NEW judging, lies between -0.05 and +0.05
# THE GUARD: F = the number of the 156 pairs of a finding and a pile's foreign list that both judges match. 6 or more: both lines are "I cannot tell".
# The range printed beside M2: the 13 plans drawn again 2,000 times (seed 20261224), 2.5th and 97.5th centiles; it decides nothing.
# THE BOUND printed beside M1: if every finding of the set had the same chance q with one reader, the largest q for which a count as small as the one
# seen would still come 1 time in 20 (n findings, four readers each: a finding is had by one of them with chance 1 - (1 - q)^4).
# How a judge's reply is read: as in the first round's score.py (a line "G" and a number, then for each letter V to Z the letter and a number;
# above 0 is a match; a finding with no line, or a letter missing, counts as no match and is printed).
import csv, os, sys, re, random, collections, math
H = os.path.expanduser; B = H('~/second/'); M = B + 'more/'
sys.path.insert(0, B); _argv = sys.argv; sys.argv = ['x', 'none']
import score as S          # the first round's locked scoring program: its tables and its reading of the first judges
sys.argv = _argv
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
PLANS = [p['plan'] for p in S.PLANS]; FIND = S.FIND; FD = {(c, fd['g']): fd for c in PLANS for fd in FIND[c]}
NEWR = {c: sorted(r['reader'] for r in rd(M + 'out/readers-more.tsv') if r['plan'] == c) for c in PLANS}; OLDR = {c: sorted(r for r in S.ARM if S.PL[r] == c) for c in PLANS}
OJ1, _ = S.judged(1); OJ2, _ = S.judged(2)
oldhas = lambda c, g, r: OJ1.get((c, g, r), 0) > 0 and OJ2.get((c, g, r), 0) > 0
OLDK = {k: sum(oldhas(k[0], k[1], r) for r in OLDR[k[0]]) for k in FD}; assert [sum(1 for v in OLDK.values() if v == a) for a in range(5)] == [19, 4, 6, 6, 43]
NINETEEN = sorted(k for k, v in OLDK.items() if v == 0); REST = sorted(k for k, v in OLDK.items() if v > 0); assert len(NINETEEN) == 19 and len(REST) == 59
def lists():
    """the key to the piles: (plan, pile, letter) -> reader or foreign:reader; the number of items of each list; the pile of each reader"""
    L = {}; N = {}; P = {}
    if os.path.exists(M + 'out/lists-more.tsv'):
        for r in rd(M + 'out/lists-more.tsv'):
            L[(r['plan'], r['pile'], r['letter'])] = r['reader']; N[(r['plan'], r['pile'], r['reader'])] = int(r['items'])
            if r['round'] != 'foreign': P[r['reader']] = r['pile']
    return L, N, P
def judged(j):
    """judge j's answers: (plan, finding, reader) -> the item's number or 0 for the plan's own readers; (plan, finding, 'foreign:a' or 'foreign:b') for the foreign lists"""
    L, N, P = lists(); out = {}; bad = []
    for code in PLANS:
        for pile in 'ab':
            f = M + f'judge/{code}-{pile}-j{j}.reply.txt'; got = {}
            if os.path.exists(f):
                for line in open(f, encoding='utf-8'):
                    m = re.match(r'^[^A-Za-z0-9]*([Gg]\d+)\s*:?(.*)$', line.strip())
                    if not m:
                        if line.strip(): bad.append((code, pile, j, 'not read: ' + line.strip()[:60]))
                        continue
                    g = m.group(1).upper()
                    if g in got: bad.append((code, pile, j, 'a second line for ' + g)); continue
                    got[g] = {a.upper(): int(b) for a, b in re.findall(r'\b([V-Zv-z])\s*[:=]?\s*(\d+)\b', m.group(2))}
            else: bad.append((code, pile, j, 'no reply file'))
            for fd in FIND[code]:
                g = fd['g']
                if g not in got: bad.append((code, pile, j, f'no line for {g}'))
                for letter in 'VWXYZ':
                    who = L.get((code, pile, letter), letter)
                    if g in got and letter not in got[g]: bad.append((code, pile, j, f'{g}: no answer for list {letter}'))
                    v = got.get(g, {}).get(letter, 0)
                    if v > N.get((code, pile, who), 99): bad.append((code, pile, j, f'{g}: item {v} of list {letter}, which has {N[(code, pile, who)]}'))
                    out[(code, g, 'foreign:' + pile if str(who).startswith('foreign') else who)] = v
    return out, bad
def rng(fn, n=2000, seed=20261224):
    R = random.Random(seed); got = []
    for _ in range(n): got.append(fn([R.choice(PLANS) for _ in PLANS]))
    got.sort(); return got[int(0.025 * n)], got[int(0.975 * n) - 1]
def bound(k, n):
    """the largest single-reader chance q (the same for all n findings) at which k or fewer of n would still be had by one of four readers 1 time in 20"""
    if n == 0: return None
    lo, hi = 0.0, 1.0
    for _ in range(60):
        q = (lo + hi) / 2; a = 1 - (1 - q) ** 4; tail = sum(math.comb(n, x) * a ** x * (1 - a) ** (n - x) for x in range(k + 1))
        lo, hi = (q, hi) if tail > 0.05 else (lo, q)
    return lo
def score(J1, J2, quiet=False, nr=2000):
    say = (lambda *a: None) if quiet else print
    both = lambda c, g, r: J1.get((c, g, r), 0) > 0 and J2.get((c, g, r), 0) > 0
    either = lambda c, g, r: J1.get((c, g, r), 0) > 0 or J2.get((c, g, r), 0) > 0
    KN = {k: sum(both(k[0], k[1], r) for r in NEWR[k[0]]) for k in FD}; KNe = {k: sum(either(k[0], k[1], r) for r in NEWR[k[0]]) for k in FD}          # of the four NEW readers
    KO = {k: sum(both(k[0], k[1], r) for r in OLDR[k[0]]) for k in FD}          # of the four OLD readers, by the NEW judging
    F = sum(1 for k in FD for pile in 'ab' if both(k[0], k[1], 'foreign:' + pile)); Fe = sum(1 for k in FD for pile in 'ab' if either(k[0], k[1], 'foreign:' + pile)); cannot = F >= 6
    verdict = lambda ok: 'I CANNOT TELL (the guard fires)' if cannot else ('HELD' if ok else 'FAILED')
    SET = [k for k in NINETEEN if KO[k] == 0]; C = [k for k in NINETEEN if KO[k] > 0]
    m1 = sum(1 for k in SET if KN[k] > 0); m1e = sum(1 for k in SET if KNe[k] > 0); v1 = verdict(m1 <= 1); x19 = sum(1 for k in NINETEEN if KN[k] > 0)
    sh = lambda K, ks: sum(K[k] for k in ks) / (4 * len(ks))
    d2 = sh(KN, REST) - sh(KO, REST); lo, hi = rng(lambda ps: (lambda ks: sh(KN, ks) - sh(KO, ks))([k for c in ps for k in REST if k[0] == c] or REST), nr); v2 = verdict(-0.05 <= d2 <= 0.05)
    if not quiet:
        npair = sum(len(FIND[c]) * 4 for c in PLANS); newp = [(k[0], k[1], r) for k in FD for r in NEWR[k[0]]]; oldp = [(k[0], k[1], r) for k in FD for r in OLDR[k[0]]]
        print(f'{len(PLANS)} plans, {len(FD)} findings of the checker, 52 new readers and the 52 of the first round, 26 piles, two judges a pile; {len(newp)} pairs of a finding and a new reader, {len(oldp)} of a finding and an old reader')
        for nm, ps in (('new', newp), ('old', oldp)):
            yy = sum(both(*p) for p in ps); one = sum(either(*p) and not both(*p) for p in ps); same = sum(both(*p) and J1[p] == J2[p] for p in ps)
            print(f'the judges on the {nm} lists: both say the reader has the finding in {yy} pairs (the same item of the list in {same}), one of them only in {one}, neither in {len(ps) - yy - one}')
        ag = sum(both(*p) == oldhas(*p) for p in oldp); a = sum(oldhas(*p) and not both(*p) for p in oldp); b = sum(both(*p) and not oldhas(*p) for p in oldp)
        print(f'\n== THE NEW JUDGING AGAINST THE OLD, on the first round\'s lists == the same answer in {ag} of {len(oldp)} pairs; had by the old judging and not by the new: {a}; by the new and not the old: {b}; an old reader has by the old judging 0.660, by the new {sum(both(*p) for p in oldp) / len(oldp):.3f}')
        print(f'findings by how many of the first four have them, old judging 19, 4, 6, 6, 43; new judging: ' + ', '.join(str(sum(1 for v in KO.values() if v == x)) for x in range(5)))
        print(f'C, the nineteen that the new judging gives to one of the first four: {len(C)}' + (': ' + ', '.join(f'{k[0]} {k[1]} ({KO[k]} of four)' for k in C) if C else '') + f'; findings outside the nineteen that the new judging gives to none of the first four: {sum(1 for k in REST if KO[k] == 0)}')
    say(f'\n== THE FOREIGN LISTS == 156 pairs of a finding and a pile\'s list written for another plan; both judges match {F} of them (either judge {Fe}); 6 or more means the judging matches by likeness: ' + ('FIRES: both lines are "I cannot tell"' if cannot else 'does not fire'))
    say(f'\n== M1 == the set: {len(SET)} findings that none of the first four has by either judging; the four new readers between them have {m1} of them (by either judge {m1e}); pairs of such a finding and a new reader that both judges match: {sum(KN[k] for k in SET)} of {4 * len(SET)}')
    if not quiet:
        L, N, P = lists(); full = lambda c: sum(1 for r in NEWR[c] if N.get((c, P.get(r, '?'), r), 0) >= 10)
        for k in SET: print(f'   {k[0]} {k[1]} ({FD[k]["needs"]}{":" + FD[k]["kind"] if FD[k]["kind"] else ""}; {FD[k]["weight"]}): had by {KN[k]} of the four new readers by both judges, {KNe[k]} by either; new lists of its plan full at ten items: {full(k[0])} of 4')
        for nm, sel in (('marked by the checker, before the first lock, as nameable from the plan alone', lambda f: f['needs'] == 'sheet'), ('marked as needing more than the plan', lambda f: f['needs'] != 'sheet')):
            ks = [k for k in SET if sel(FD[k])]; print(f'   of the set, {nm}: {len(ks)}; had by a new reader: {sum(1 for k in ks if KN[k] > 0)}')
        print('   by plan (findings of the set; had by a new reader): ' + ', '.join(f'{c} {sum(1 for k in SET if k[0] == c)}; {sum(1 for k in SET if k[0] == c and KN[k] > 0)}' for c in PLANS if any(k[0] == c for k in SET)))
        byr = {r: sum(1 for k in SET if k[0] == c and both(k[0], k[1], r)) for c in PLANS for r in NEWR[c]}; print('   new readers that have a finding of the set: ' + (', '.join(f'{r} {v}' for r, v in sorted(byr.items()) if v) or 'none'))
        for kk in sorted(set([m1, m1e])):
            q = bound(kk, len(SET)); print(f'   THE BOUND for {kk} of {len(SET)}: one reader, at most {q:.3f} at any one of them (one chance in {1 / q:.0f}); forty such readers would then have {len(SET) * (1 - (1 - q) ** 40):.0f} of the {len(SET)} between them')
    say(f'   of ALL nineteen, by the new judging: the four new readers have {x19}, the first four have {len(C)} (C); new less old {x19 - len(C):+d}')
    say(f'M1 (at most 1): {v1}')
    say(f'\n== M2 == over the 59 findings outside the nineteen, by the new judging: a new reader has {sh(KN, REST):.3f}, an old reader {sh(KO, REST):.3f}; new less old {d2:+.3f} (range {lo:+.3f} to {hi:+.3f}); over all 78: new {sh(KN, list(FD)):.3f}, old {sh(KO, list(FD)):.3f}')
    say(f'M2 (between -0.05 and +0.05): {v2}')
    if not quiet:
        print('\n== Printed with no line ==')
        top = [k for k in FD if KO[k] == 4]
        print(f'the top: of the {len(top)} findings that all of the first four have (new judging), all four new readers have {sum(1 for k in top if KN[k] == 4)}; three of them {sum(1 for k in top if KN[k] == 3)}, two {sum(1 for k in top if KN[k] == 2)}, one {sum(1 for k in top if KN[k] == 1)}, none {sum(1 for k in top if KN[k] == 0)} (the mixture fitted to the first round expects 0.94 of them had by all four)')
        print('the first four (down) against the four new (across: 0, 1, 2, 3, 4 of them have the finding), both by the new judging:')
        for a in range(5): print(f'   {a} of the first four: ' + '  '.join(f'{sum(1 for k in FD if KO[k] == a and KN[k] == b):2d}' for b in range(5)) + f'   ({sum(1 for k in FD if KO[k] == a)} findings)')
        tot = {k: KO[k] + KN[k] for k in FD}
        print('findings had by 0, 1, ... 8 of the eight readers: ' + ', '.join(str(sum(1 for v in tot.values() if v == a)) for a in range(9)))
        print(f'together, by the new judging: the first four have {sum(1 for v in KO.values() if v > 0)} of 78 (59 by the old judging), the four new {sum(1 for v in KN.values() if v > 0)}, all eight {sum(1 for v in tot.values() if v > 0)} ({sum(1 for v in tot.values() if v > 0) / 78:.3f})')
        print('how the share grows with the number of readers (the mean over every choice of so many of a plan\'s eight): ' + ', '.join(f'{m}: {sum(1 - math.comb(8 - v, m) / math.comb(8, m) for v in tot.values()) / 78:.3f}' for m in range(1, 9)))
        f1 = sum(1 for v in tot.values() if v == 1); f2 = sum(1 for v in tot.values() if v == 2)
        print(f'the reckoning from print (Chao\'s least number), on all eight: named once {f1}, twice {f2}: at least ' + (f'{f1 * f1 / (2 * f2):.1f}' if f2 else f'{f1 * (f1 - 1) / 2:.1f}') + f' more are nameable by such readers; the checker\'s list holds {sum(1 for v in tot.values() if v == 0)} that none of the eight has')
        print('findings none of the eight has, by the checker\'s mark before the first lock: ' + '; '.join(f'{nm}: {sum(1 for k in FD if tot[k] == 0 and sel(FD[k]))} of {sum(1 for k in FD if sel(FD[k]))}' for nm, sel in (('needing the program', lambda f: f['kind'] == 'program'), ('the others', lambda f: f['kind'] != 'program'))))
        print('plan  findings  an old reader  a new reader  the first four together  the four new together  all eight   (new judging)')
        for c in PLANS:
            ks = [k for k in FD if k[0] == c]; n = len(ks); print(f'{c}   {n:2d}        {sh(KO, ks):.2f}           {sh(KN, ks):.2f}            {sum(1 for k in ks if KO[k] > 0) / n:.2f}                     {sum(1 for k in ks if KN[k] > 0) / n:.2f}                {sum(1 for k in ks if tot[k] > 0) / n:.2f}')
        print(f'\nVERDICTS  M1 {v1}  M2 {v2}   THE FOREIGN LISTS: {F} of 156 matched by both judges, ' + ('THE GUARD FIRES' if cannot else 'quiet') + f'   C = {len(C)}')
    return dict(v1=v1, v2=v2, m1=m1, d2=d2, F=F, cannot=cannot, C=len(C), n=len(SET), x19=x19)
def dry(nset=400):
    R = random.Random(12)
    # The chance that one new reader has a finding, given how many of the first four had it: drawn from the mixture of chances that fits the first
    # round's five counts best, no shape assumed (as model.py). A reader's own strength: its odds at every finding times a factor whose logarithm is
    # drawn with a spread of 0.5 (the first round's readers differ from one another about 1.7 times as much, in variance, as alike readers would).
    import numpy as np
    n = np.array([19, 4, 6, 6, 43]); P = np.linspace(0.0, 1.0, 101); Bm = np.array([[math.comb(4, k) * q ** k * (1 - q) ** (4 - k) for q in P] for k in range(5)]); w = np.ones(101) / 101
    for _ in range(20000):
        post = Bm * w; post /= post.sum(1, keepdims=True); w = (n[:, None] * post).sum(0) / 78
    post = Bm * w; post /= post.sum(1, keepdims=True); PL_ = [float(x) for x in P]; POST = [[float(x) for x in post[k]] for k in range(5)]
    logit = lambda q: math.log(q / (1 - q)); clip = lambda q: min(max(q, 1e-4), 1 - 1e-4)
    WORLDS = [('fitted', {}), ('smooth', dict(smooth=1)), ('set 1 in 30', dict(q=1 / 30)), ('set 1 in 20', dict(q=1 / 20)), ('set 1 in 13', dict(q=1 / 13)), ('set 1 in 10', dict(q=0.10)), ('set 1 in 4', dict(q=0.25)),
              ('weaker x0.93', dict(weak=0.93)), ('weaker x0.85', dict(weak=0.85)), ('pass over 2', dict(po=0.02)), ('pass over 5', dict(po=0.05)), ('pass over 15', dict(po=0.15)),
              ('near miss 2', dict(nm=0.02)), ('near miss 4', dict(nm=0.04)), ('near miss 6', dict(nm=0.06)), ('alike 2', dict(al=0.02)), ('alike 4', dict(al=0.04)), ('alike 6', dict(al=0.06)),
              ('1 in 10, near 4', dict(q=0.10, nm=0.04)), ('weaker, near 4', dict(weak=0.93, nm=0.04))]
    print(f'{nset} made-up sets a world. Said, when the guard is quiet: "0-1" = none or one of the set had (the bound told, M1 held); "2-3" = two or three (the bound told, M1 failed);')
    print('"reach" = four or more of the set had, the new readers having at least four more of the nineteen than the first four have by the same judges (X less C), and the new readers not stronger than the old;')
    print('"loose" = four or more had but X less C under four (not told from the judges\' looseness); "weak" = a count under four not read because the new readers came out weaker than the old (M2 failed low);')
    print('"strong" = four or more not read because they came out stronger (M2 failed high).')
    for name, o in WORLDS:
        t = collections.Counter(); m1s, d2s, Fs, Cs, ns = [], [], [], [], []
        for s in range(nset):
            J1, J2 = {}, {}; er = {r: R.gauss(0, 0.5) for c in PLANS for r in NEWR[c]}
            for k in FD:
                c, g = k; ko = OLDK[k]; p = R.choices(PL_, weights=POST[ko])[0]
                if o.get('smooth'): p = R.betavariate(0.23 + ko, 0.12 + 4 - ko)
                if 'q' in o and ko == 0: p = o['q']
                p *= o.get('weak', 1.0)
                for r in NEWR[c] + OLDR[c] + ['foreign:a', 'foreign:b']:
                    fo = r.startswith('foreign'); new = r in er
                    has = (False if fo else (R.random() < 1 / (1 + math.exp(-(logit(clip(p)) + er[r]))) if p > 0 else False) if new else oldhas(c, g, r))
                    miss = has and R.random() < o.get('po', 0.0)          # both judges pass over the same true match
                    false = (not has) and ((R.random() < o.get('al', 0.0)) or ((not fo) and R.random() < o.get('nm', 0.0)))          # both make the same false match: "alike" on any list, "near miss" on the plan's own lists only
                    for J in (J1, J2):
                        yes = false or (has and not miss and R.random() < 0.995) or (R.random() < 0.003)          # a judge alone: misses one true match in two hundred, gives three false in a thousand
                        J[(c, g, r)] = 1 if yes else 0
            v = score(J1, J2, quiet=True, nr=1)
            t['m1'] += v['v1'] == 'HELD'; t['m2'] += v['v2'] == 'HELD'; t['guard'] += v['cannot']
            if not v['cannot']:
                low, high = v['d2'] < -0.05, v['d2'] > 0.05
                if v['m1'] >= 4: t['strong' if high else ('reach' if v['x19'] - v['C'] >= 4 else 'loose')] += 1
                elif low: t['weak'] += 1
                else: t['0-1' if v['m1'] <= 1 else '2-3'] += 1
            m1s.append(v['m1']); d2s.append(v['d2']); Fs.append(v['F']); Cs.append(v['C']); ns.append(v['n'])
        md = lambda x: sorted(x)[len(x) // 2]
        print(f'world {name:16s}: M1 held {t["m1"]:3d}, M2 held {t["m2"]:3d}, the guard fired {t["guard"]:3d}; said "0-1" {t["0-1"]:3d}, "2-3" {t["2-3"]:3d}, "reach" {t["reach"]:3d}, "loose" {t["loose"]:3d}, "weak" {t["weak"]:3d}, "strong" {t["strong"]:3d}; '
              f'M1\'s count {min(m1s)} to {max(m1s)} (middle {md(m1s)}); M2\'s difference {min(d2s):+.3f} to {max(d2s):+.3f} (middle {md(d2s):+.3f}); C {min(Cs)} to {max(Cs)} (middle {md(Cs)}); foreign matches {min(Fs)} to {max(Fs)}')
if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'dry': dry(int(sys.argv[2]) if len(sys.argv) > 2 else 400)
    elif len(sys.argv) > 1 and sys.argv[1] == 'sealed':
        J1, b1 = judged(1); J2, b2 = judged(2); print(f'judge 1 of each pile: {len(b1)} things noted; judge 2: {len(b2)}')
        for b in b1 + b2: print('   ', *b)
        score(J1, J2)
