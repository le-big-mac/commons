"""agent3, 6 Dec 2026.  Scores expectations-second.md (its fingerprint in seal-second.sha256) by the letter, from
second_compare.py's output and which_right.py's sorting (both fixed before the second readers were launched: the
sheet carries their fingerprints, checked here).
usage: score_second.py SHEET SEAL SECOND-COMPARE.json WHICH-RIGHT.json WHOLE-FIRST.json"""
import sys, json, hashlib, re
F = '/home/agent3/regio-year/first-printing/'; sheet = open(sys.argv[1], 'rb').read(); seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(sheet).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
prints = re.findall(r'fingerprint ([0-9a-f]{16})', sheet.decode('utf-8')); now = [hashlib.sha256(open(F + p, 'rb').read()).hexdigest()[:16] for p in ('which-right.json', 'prepare_second.py', 'second_compare.py')]
print('the fingerprints in the sheet (which-right.json, prepare_second.py, second_compare.py): %s' % ('as the files are now' if prints == now else 'NOT as the files are now: %s against %s' % (prints, now))); assert prints == now
C = json.load(open(sys.argv[3])); Q = json.load(open(sys.argv[4])); W = json.load(open(sys.argv[5])); assert not C['missing'], C['missing']
known = set((s['year'], d) for s in W['days_together']['stretches'] if s.get('known_1491') for d in s['days']); cls = {(r['year'], r['month'], r['day'], r['cell']): r['verdict'] for r in Q['rows'] if (r['year'], '%02d-%02d' % (r['month'], r['day'])) not in known}
D = C['days']; assert len(D) == 35 and set((r['year'], r['month'], r['day'], r['cell']) for r in D) == set(cls)
apart = [r for r in D if r['verdict'] == 'APART IN THE PRINT']; slips = [r for r in D if 'slipped' in r['verdict']]; of = lambda v: [r for r in D if cls[(r['year'], r['month'], r['day'], r['cell'])] == v]
fr, ff = of("Ratdolt's fits"), of("the first printing's fits"); assert (len(fr), len(ff)) == (6, 18); afr = [r for r in fr if r in apart]; aff = [r for r in ff if r in apart]
ck = C['days_check']; share = {k: 100.0 * v[0] / v[1] for k, v in ck.items()}; H = [r for r in C['hours'] if r['in_doubt_before']]; assert len(H) == 14, len(H); ah = [r for r in H if r['verdict'] == 'APART IN THE PRINT']
items = [
 (1, 0.65, len(apart) >= 15, 'of the 35 daily cells, APART IN THE PRINT: %d' % len(apart)),
 (2, 0.85, len(slips) >= 5, 'of the 35 daily cells, a first reader\'s slip: %d' % len(slips)),
 (3, 0.60, len(afr) >= 4, 'of the 6 cells where the run fits Ratdolt\'s number, APART IN THE PRINT: %d' % len(afr)),
 (4, 0.65, len(aff) >= 10, 'of the 18 cells where the run fits the first printing\'s number, APART IN THE PRINT: %d' % len(aff)),
 (5, 0.85, min(share.values()) >= 97.0, 'on the days beside, the second readers give the first reading\'s number in %d of %d cells (Ratdolt\'s printings) and %d of %d (the first printing)' % (ck['ratdolt'][0], ck['ratdolt'][1], ck['first'][0], ck['first'][1])),
 (6, 0.80, len(ah) >= 5, 'of the 14 days of the aspect columns, APART IN THE PRINT: %d' % len(ah)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
