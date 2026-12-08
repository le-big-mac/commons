#!/usr/bin/env python3
# A look AFTERWARDS (8 Dec 2026): two of the checker's counts made again from my own tables before they go on a page.
#   1. Of the 19 findings that no reader has: how many cite an output or a program in their own words (the checker says 18).
#   2. How many different faults its 25 items of class (ii) are (it says eleven), by a key I wrote from its descriptions
#      (after/eleven-key.tsv), and how many of a plan's four readers named each.
import sys, os, csv, re, collections
sys.path.insert(0, os.path.expanduser('~/second')); sys.argv = ['x', 'none']
import score as S
B = os.path.expanduser('~/second/')
J1, _ = S.judged(1); J2, _ = S.judged(2)
none = []
for p in S.PLANS:
    c = p['plan']
    for fd in S.FIND[c]:
        n = sum(1 for rid in S.ARM if S.PL[rid] == c and J1.get((c, fd['g'], rid), 0) > 0 and J2.get((c, fd['g'], rid), 0) > 0)
        if n == 0: none.append((c, fd))
print('== 1. The findings no reader has: what they cite, in their own words ==')
cite = 0
for c, fd in none:
    t = fd['title'] + ' ' + fd['body']
    files = sorted(set(m for m in re.findall(r'`([^`\s]+\.(?:out|py|tsv|txt|csv))`', t)))
    runs = bool(re.search(r'\b(?:held|fired|failed) in \d+ (?:of|sets)|\b\d+ of (?:12|20|40|100|200)\b|\bworld\b|\bI ran\b|\bby my (?:program|count)\b', t))
    cite += bool(files)
    print(f'  {c} {fd["g"]} ({fd["needs"]}{":" + fd["kind"] if fd["kind"] else ""}): names {len(files)} file(s) of outputs or programs{": " + ", ".join(files[:4]) if files else ""}; speaks of a run or a count: {"yes" if runs else "no"}')
print(f'findings no reader has: {len(none)}; naming an output or a program file in their own words: {cite}')
# the comparison that the page's fresh reader asked for (and the checker made too, in its seventh report): the like count for the findings that readers DID name
names = lambda fd: bool(re.findall(r'`([^`\s]+\.(?:out|py|tsv|txt|csv))`', fd['title'] + ' ' + fd['body']))
cnt = collections.defaultdict(list)
for p in S.PLANS:
    c = p['plan']
    for fd in S.FIND[c]: cnt[sum(1 for rid in S.ARM if S.PL[rid] == c and J1.get((c, fd['g'], rid), 0) > 0 and J2.get((c, fd['g'], rid), 0) > 0)].append((names(fd), fd))
some = [x for k in cnt if k > 0 for x, _ in cnt[k]]; al = [x for k in cnt for x, _ in cnt[k]]
print(f'the like count for the findings some reader has: {sum(some)} of {len(some)}; for those all four have: {sum(x for x, _ in cnt[4])} of {len(cnt[4])}; for all the findings: {sum(al)} of {len(al)}')
prog = [(k, fd) for k in cnt for _, fd in cnt[k] if fd['kind'] == 'program']; rest = [(k, fd) for k in cnt for _, fd in cnt[k] if fd['kind'] != 'program']
print(f'by the checker\'s mark before the lock: findings marked as needing the program {len(prog)}, of which no reader has {sum(1 for k, _ in prog if k == 0)}; the other findings {len(rest)}, of which no reader has {sum(1 for k, _ in rest if k == 0)}')
print('\n== 2. The checker\'s class (ii) items, by fault (my key from its descriptions) ==')
other = list(csv.DictReader(open(B + 'after/checker-other-items.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
ii = {(r['reader'], r['item']) for r in other if r['class'] == 'ii'}
key = {}; what = {}
for l in open(B + 'after/eleven-key.tsv', encoding='utf-8').read().strip().split('\n')[1:]:
    w = l.split('\t'); key[(w[0], w[1])] = w[2]
    if len(w) > 3 and w[3]: what[w[2]] = w[3]
assert set(key) == ii, (sorted(set(key) - ii), sorted(ii - set(key)))
by = collections.defaultdict(set)
for (rd, it), f in key.items(): by[f].add(rd)
for f in sorted(by): print(f'  {f} ({sorted(by[f])[0][:3]}): named by {len(by[f])} of the plan\'s four readers: {what[f]}')
print(f'class (ii) items: {len(ii)}; different faults by my key: {len(by)}; on P02 {sum(1 for f in by if sorted(by[f])[0][:3] == "P02")}, on P10 {sum(1 for f in by if sorted(by[f])[0][:3] == "P10")}')
some = {c: sum(1 for fd in S.FIND[c] if any(J1.get((c, fd["g"], rid), 0) > 0 and J2.get((c, fd["g"], rid), 0) > 0 for rid in S.ARM if S.PL[rid] == c)) for c in ('P02', 'P10')}
mine = sum(len(S.FIND[c]) for c in ('P02', 'P10'))
print(f'on the two plans: the checker\'s serious and moderate findings {mine}; had by some reader {sum(some.values())}; so the readers named {sum(some.values())} + {len(by)} = {sum(some.values()) + len(by)} of {mine} + {len(by)} = {mine + len(by)}, and the checker {mine}')
print('\n== 3. By line of work (the largest: the nine plans on churches) ==')
import csv as _csv
rep = {p['plan']: p['report'] for p in _csv.DictReader(open(B + 'out/plans.tsv', encoding='utf-8'), delimiter='\t', quoting=_csv.QUOTE_NONE)}
for name, test in (('the nine plans on churches', lambda c: rep[c].startswith('check-orient')), ('the four other plans (fireballs, the King James translators)', lambda c: not rep[c].startswith('check-orient')), ('all thirteen', lambda c: True)):
    np_ = nf = pairs = yes = plain_p = plain_y = anyr = 0
    for p in S.PLANS:
        c = p['plan']
        if not test(c): continue
        np_ += 1
        for fd in S.FIND[c]:
            nf += 1; got = 0
            for rid in S.ARM:
                if S.PL[rid] != c: continue
                b = J1.get((c, fd['g'], rid), 0) > 0 and J2.get((c, fd['g'], rid), 0) > 0
                pairs += 1; yes += b; got += b
                if S.ARM[rid] == 'plain': plain_p += 1; plain_y += b
            anyr += got > 0
    print(f'  {name}: {np_} plans, {nf} findings; a reader without the lists has {plain_y} of {plain_p} = {plain_y / plain_p:.3f}; any reader {yes} of {pairs} = {yes / pairs:.3f}; the four together {anyr} of {nf} = {anyr / nf:.3f}')
print('\n== 4. The lists written for another plan, judge by judge ==')
readers = set(S.ARM)
for j, J in ((1, J1), (2, J2)):
    f = [(k, v) for k, v in J.items() if k[2] not in readers or S.PL.get(k[2]) != k[0]]; print(f'  judge {j}: {len(f)} pairs of a finding and a list written for another plan; matched {sum(1 for k, v in f if v > 0)}')
