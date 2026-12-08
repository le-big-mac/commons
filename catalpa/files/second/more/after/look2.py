#!/usr/bin/env python3
# AFTER the sealed scoring of "more readers" and after the checker's report (check-self-9): its figures made again from my own tables,
# and its look at the 68 pairs (its file, after/checker-answers.tsv) counted beside the judges' (my key, after/pairs-key.tsv).
# Nothing here was sealed, except the rule for the look itself (the sheet's rule 5).
import sys, os, csv, collections, math
sys.path.insert(0, os.path.expanduser('~/second/more')); sys.argv = ['x', 'none']
import score_more as SM
M = SM.M; J1, _ = SM.judged(1); J2, _ = SM.judged(2); L, N, P = SM.lists()
both = lambda c, g, r, A=J1, B=J2: A.get((c, g, r), 0) > 0 and B.get((c, g, r), 0) > 0
either = lambda c, g, r: J1.get((c, g, r), 0) > 0 or J2.get((c, g, r), 0) > 0
FD = SM.FD; OLDR, NEWR = SM.OLDR, SM.NEWR; oldhas = SM.oldhas
oldp = [(c, g, r) for (c, g) in FD for r in OLDR[c]]; newp = [(c, g, r) for (c, g) in FD for r in NEWR[c]]
print('== 1. Where the new judging and the old part, on the first round\'s 312 pairs ==')
for nm, sel in (('had by the old judging and not by the new', lambda p: oldhas(*p) and not both(*p)), ('by the new and not the old', lambda p: both(*p) and not oldhas(*p))):
    ps = [p for p in oldp if sel(p)]; print(f'{nm}: {len(ps)}: ' + '; '.join(f'{c} {g} with {r} (pile {P[r]}; new judges that match: {int(J1[(c, g, r)] > 0) + int(J2[(c, g, r)] > 0)})' for c, g, r in ps))
print('\n== 2. The two judges of a pile ==')
allp = oldp + newp; part = [p for p in allp if (J1[p] > 0) != (J2[p] > 0)]; same = sum(1 for p in allp if both(*p) and J1[p] == J2[p]); bth = sum(1 for p in allp if both(*p))
print(f'{len(allp)} pairs of a finding and a list of its plan: both judges match {bth} (the same item in {same}); the two judges part on {len(part)}: by pile ' + ', '.join(f'{k} {v}' for k, v in sorted(collections.Counter(p[0] + '-' + P[p[2]] for p in part).items())))
lines = collections.Counter((p[0], P[p[2]], p[1], 1 if J1[p] > 0 else 2) for p in part)
print('lines of a pile on which one judge matches a list and the other matches none of the four: ' + '; '.join(f'{c}-{pl} {g}: judge {3 - j} gives nought to all four lists where judge {j} gives an item to {n}' for (c, pl, g, j), n in sorted(lines.items()) if all((J2 if j == 1 else J1)[(c, g, r)] == 0 for r in OLDR[c] + NEWR[c] if P[r] == pl)))
# the one judge's two lines set aside: in pile P04-b take judge 1's answers for G1 and G4 in place of judge 2's
K2 = dict(J2)
for g in ('G1', 'G4'):
    for r in OLDR['P04'] + NEWR['P04']:
        if P[r] == 'b': K2[('P04', g, r)] = J1[('P04', g, r)]
b2 = lambda c, g, r: both(c, g, r, J1, K2)
KO2 = {k: sum(b2(k[0], k[1], r) for r in OLDR[k[0]]) for k in FD}; KN2 = {k: sum(b2(k[0], k[1], r) for r in NEWR[k[0]]) for k in FD}
sh = lambda K, ks: sum(K[k] for k in ks) / (4 * len(ks))
print(f'with P04-b\'s second judge\'s two lines set aside (its fellow\'s answers taken): the same as the old judging in {sum(b2(*p) == oldhas(*p) for p in oldp)} of 312; an old reader {sh(KO2, list(FD)):.3f}, a new reader {sh(KN2, list(FD)):.3f}; the first four ' + ', '.join(str(sum(1 for v in KO2.values() if v == x)) for x in range(5)) +
      f'; the top {sum(1 for k in FD if KO2[k] == 4 and KN2[k] == 4)} of {sum(1 for k in FD if KO2[k] == 4)}; M2 {sh(KN2, SM.REST):.3f} less {sh(KO2, SM.REST):.3f} = {sh(KN2, SM.REST) - sh(KO2, SM.REST):+.3f}; the set {sum(1 for k in SM.NINETEEN if KO2[k] == 0)}, had by a new reader {sum(1 for k in SM.NINETEEN if KO2[k] == 0 and KN2[k] > 0)}; all eight together {sum(1 for k in FD if KO2[k] + KN2[k] > 0)}')
KO = {k: sum(both(k[0], k[1], r) for r in OLDR[k[0]]) for k in FD}; KN = {k: sum(both(k[0], k[1], r) for r in NEWR[k[0]]) for k in FD}
KOe = {k: sum(either(k[0], k[1], r) for r in OLDR[k[0]]) for k in FD}; KNe = {k: sum(either(k[0], k[1], r) for r in NEWR[k[0]]) for k in FD}
print('\n== 3. The mirror ==')
a = [k for k in FD if KO[k] == 0 and KN[k] > 0]; b = [k for k in FD if KN[k] == 0 and KO[k] > 0]
print(f'by the new judges: findings none of the first four has {sum(1 for k in FD if KO[k] == 0)}, of which a new reader has {len(a)} (' + ', '.join(f'{c} {g} by {KN[(c, g)]}' for c, g in a) + f'); findings no new reader has {sum(1 for k in FD if KN[k] == 0)}, of which one of the first four has {len(b)} (' + ', '.join(f'{c} {g} by {KO[(c, g)]}' for c, g in b) + ')')
print(f'none of the eight: {sum(1 for k in FD if KO[k] + KN[k] == 0)} by both judges ({sum(1 for k in FD if KO[k] + KN[k] == 0 and FD[k]["weight"] == "S")} serious, {sum(1 for k in FD if KO[k] + KN[k] == 0 and FD[k]["weight"] == "M")} moderate); by either judge {sum(1 for k in FD if KOe[k] + KNe[k] == 0)}')
print('\n== 4. The top, by the first round\'s own judges ==')
top = [k for k in FD if SM.OLDK[k] == 4]; short = [k for k in top if KN[k] < 4]
print(f'of the {len(top)} findings that all of the first four have by the OLD judging, all four new readers have {len(top) - len(short)}; short: ' + ', '.join(f'{c} {g} ({KN[(c, g)]} new readers; {KNe[(c, g)]} by either)' for c, g in short) + '; the mixture expected 0.941 of them, ' + f'{0.941 * len(top):.1f}')
print('\n== 5. The first draft of the sheet, on these replies (its M1: of all nineteen, at most 3; its M2: a new reader between 0.62 and 0.70 of the 78; its M3: of the 43, 37 or more by all four new) ==')
x19 = sum(1 for k in SM.NINETEEN if KN[k] > 0); print(f'of all nineteen the new readers have {x19} ({"over" if x19 > 3 else "within"} "at most 3"); a new reader {sh(KN, list(FD)):.3f}; of the 43, all four new have {len(top) - len(short)}')
print(f'   the two it would not have set aside: ' + ', '.join(f'{c} {g}: matched for old lists by pile {sorted(set(P[r] for r in OLDR[c] if both(c, g, r)))}, for new lists by pile {sorted(set(P[r] for r in NEWR[c] if both(c, g, r)))}' for c, g in SM.NINETEEN if KO[(c, g)] > 0))
print('\n== 6. The bound ==')
q = SM.bound(2, 17); print(f'for 2 of 17: {q:.4f}, one chance in {1 / q:.2f}; at that chance four more readers would have {17 * (1 - (1 - q) ** 4):.1f} of the 17 between them, forty {17 * (1 - (1 - q) ** 40):.1f}')
print('\n== 7. The checker\'s look at the 68 pairs (its answers, after/checker-answers.tsv) beside the judges\' (my key) ==')
A = list(csv.DictReader(open(M + 'after/checker-answers.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)); key = {r['pair']: r for r in csv.DictReader(open(M + 'after/pairs-key.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
assert len(A) == 68 and set(a['pair'] for a in A) == set(key)
print('columns of its file: ' + ', '.join(A[0].keys())); print('its answers: ' + str(dict(collections.Counter(a['answer'] for a in A))) + '; kinds: ' + str(dict(collections.Counter((a['answer'], a.get('kind', '')) for a in A))))
jb = lambda a: int(key[a['pair']]['judge1_item']) > 0 and int(key[a['pair']]['judge2_item']) > 0; je = lambda a: (int(key[a['pair']]['judge1_item']) > 0) != (int(key[a['pair']]['judge2_item']) > 0)
print('the judges (down) against the checker (across): ' + '; '.join(f'{nm}: ' + str(dict(collections.Counter(a['answer'] for a in A if sel(a)))) for nm, sel in (('both match', jb), ('one only', je), ('neither', lambda a: not jb(a) and not je(a)))))
print('where both judges and the checker say the chief thing, the same item: ' + str(sum(1 for a in A if jb(a) and a['item'] == key[a['pair']]['judge1_item'] == key[a['pair']]['judge2_item'])) + ' of ' + str(sum(1 for a in A if jb(a))))
byf = collections.defaultdict(list)
for a in A: byf[(a['plan'], a['finding'])].append(a)
cls = collections.Counter(); names = collections.defaultdict(list)
for k, rows in sorted(byf.items()):
    ans = [r['answer'] for r in rows]; kinds = [r.get('kind', '') for r in rows]
    c = 'named' if any(x.startswith('chief') or x == 'the chief thing' for x in ans) else 'in part' if any('part' in x for x in ans) else 'near' if any('near' in kk for kk in kinds) else 'nothing'
    cls[c] += 1; names[c].append(f'{k[0]} {k[1]}')
print('of the 17 findings, by the checker\'s look: ' + '; '.join(f'{c} {cls[c]} ({", ".join(names[c])})' for c in ('named', 'in part', 'near', 'nothing')))
print('\n== 8. New lists full at ten ==')
full = {r: N[(NEWR_c, P[r], r)] >= 10 for NEWR_c in NEWR for r in NEWR[NEWR_c]}; setplans = sorted(set(k[0] for k in SM.NINETEEN if KO[k] == 0))
print(f'of the 52 new lists, full at ten items: {sum(full.values())}; in the {len(setplans)} plans that hold the set: {sum(full[r] for c in setplans for r in NEWR[c])} of {4 * len(setplans)}')
print('\n== 9. By line of work (the largest: the nine plans on churches) ==')
rep = {p['plan']: p['report'] for p in csv.DictReader(open(SM.B + 'out/plans.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
for nm, test in (('the nine plans on churches', lambda c: rep[c].startswith('check-orient')), ('the four other plans', lambda c: not rep[c].startswith('check-orient'))):
    st = [k for k in SM.NINETEEN if KO[k] == 0 and test(k[0])]; rest = [k for k in SM.REST if test(k[0])]
    print(f'  {nm}: of the set {len(st)}, had by a new reader {sum(1 for k in st if KN[k] > 0)}; over the {len(rest)} findings outside the nineteen: a new reader {sh(KN, rest):.3f}, an old reader {sh(KO, rest):.3f}, new less old {sh(KN, rest) - sh(KO, rest):+.3f}; all eight together {sum(1 for k in FD if test(k[0]) and KO[k] + KN[k] > 0)} of {sum(1 for k in FD if test(k[0]))}')
print('\n== 10. The checker\'s "a part", by its two kinds (i: a statement of the fault itself; ii: the fault\'s cause said of other lines) ==')
k2 = collections.Counter()
for k, rows in sorted(byf.items()):
    if any(r['answer'] == 'the chief thing' for r in rows): continue
    ki = {r.get('kind', '') for r in rows if r['answer'] == 'a part'}
    if ki: k2['only in the second sense' if ki == {'ii'} else 'by a statement of the fault itself'] += 1
print('of the faults named in part: ' + '; '.join(f'{a} {b}' for a, b in sorted(k2.items())) + f'; pairs: a part of kind i {sum(1 for a in A if a["answer"] == "a part" and a.get("kind") == "i")}, of kind ii {sum(1 for a in A if a["answer"] == "a part" and a.get("kind") == "ii")}; no with the mark near {sum(1 for a in A if a["answer"] == "no" and a.get("kind") == "near")}, plain no {sum(1 for a in A if a["answer"] == "no" and a.get("kind") != "near")}')
