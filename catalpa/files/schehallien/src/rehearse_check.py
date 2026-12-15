#!/usr/bin/env python3
"""rehearse_check.py FOLDER: hold what the replay said of a made-up print (FOLDER/rehearse.json) against what
madeup.py planted there (FOLDER/planted.json).
PASS asks, for the first print, the second, and the second read on its face:
  every planted slip fails the checks it should, at its stage, table and ring, and NO other check fails;
  the count of WRONG FIGURES (failed checks joined) is the count of planted slips;
  the "supported change" names the planted cell and its right figure, and no other off row shows one;
  the H list holds the planted cells (and, where the made-up rule's noise is 0.03 or less, nothing else);
  the starred row is "not judged"; the prints differ in as many figures as were planted;
  the answer: with nothing planted X1 within the rounding of X0 and X2 equal to X1; with slips planted X1 less X2
  equal to what the planted sums give; with a ring in one table only, not told.
(v2 after check-self-73, finding 11.)"""
import sys, json

d = sys.argv[1].rstrip('/') + '/'
J = json.load(open(d + 'rehearse.json')); E = json.load(open(d + 'planted.json'))
ok = True


def say(good, text):
    global ok
    ok = ok and good
    print(('   ok   ' if good else '   FAIL ') + text)


def key_of(e):
    return (e['stage'], e['table'], e['ring'] if e['table'] is not None else e['what'])


for lab, key, exp in (('first print', 'a1778', E['a']), ('second print', 'b1812', E['b']), ('second print on its face', 'b1812_face', E['b_face'])):
    if exp is None:
        continue
    if key not in J:
        say(False, '%s: the replay has no such run' % lab); continue
    R = J[key]; print(lab + ':')
    failed = set(key_of(e) for e in R['checks'] if e['cls'] == 'off')
    want = set((f[0], f[1], f[2]) for f in exp['failed'])
    say(failed == want, 'failed checks: planted %d, found %d; planted and not found %s; found and not planted %s' % (len(want), len(failed), sorted(want - failed, key=str) or 'none', sorted(failed - want, key=str) or 'none'))
    say(R['counts']['A_to_E'] == exp['wrongAE'] and R['counts']['F'] == exp['wrongF'], 'wrong figures: A to E %d (planted %d), the collection %d (planted %d)' % (R['counts']['A_to_E'], exp['wrongAE'], R['counts']['F'], exp['wrongF']))
    hl = set((h['table'], h['ring'], h['col'], h['cls'].split(' (')[0]) for h in R['H']['list']); hw = set(tuple(h) for h in exp['H'])
    say(hw <= hl and (E['noise'] > 0.03 or hl == hw), 'H list: planted %d, listed %d; planted and not listed %s%s' % (len(hw), len(hl), sorted(hw - hl) or 'none', '' if E['noise'] > 0.03 else '; listed and not planted %s' % (sorted(hl - hw) or 'none')))
    sup = {}
    for e in R['checks']:
        if e['stage'] in ('A', 'A1') and e['cls'] == 'off':
            for s in e.get('supported_changes', []):
                sup[(e['table'], e['ring'], s['col'])] = s['changed']
    sw = {(s[0], s[1], s[2]): s[3] for s in exp['supported']}
    say(sup == sw, 'supported changes: planted %s, found %s' % (sorted(sw.items()), sorted(sup.items())))
    if key == 'b1812':
        st = set(key_of(e) for e in R['checks'] if e['cls'] == 'starred' and e['stage'] != 'R'); sw_ = set(tuple(s) for s in E['starred'])
        say(st == sw_, 'checks not judged for a star: planted %s, found %s' % (sorted(sw_, key=str), sorted(st, key=str)))
    if exp.get('told') is False:
        say('X' not in R, 'the answer is not told while a ring stands in one table only')
    elif 'X' not in R:
        say(False, 'the answer is wanting')
    else:
        X = R['X']; bt = X['by_table']; nb = sum(1 for e in R['checks'] if e['stage'] == 'B')
        if E['mode'] == 'none':
            say(abs(X['X1'] - X['X0']) <= 0.0005 * nb and abs(X['X2'] - X['X1']) < 1e-9, 'nothing planted: X0 %.4f, X1 %.4f (within the rounding of %d quotients), X2 equal to X1' % (X['X0'], X['X1'], nb))
            say(abs((X['X0'] - X['X3']) - sum(X['parts'])) < 1e-6, 'the parts (five and the collection) add up to X0 less X3 (%.5f)' % (X['X0'] - X['X3']))
        else:
            got = sum(bt[n]['X1'] - bt[n]['X2'] for n in bt)
            say(abs(got - exp['x1_less_x2']) < 1e-9, 'X1 less X2 over the tables %.6f, what the planted sums give %.6f' % (got, exp['x1_less_x2']))
            say(abs((X['X0'] - X['X3']) - sum(X['parts'])) < 1e-6, 'the parts (five and the collection) add up to X0 less X3 (%.5f)' % (X['X0'] - X['X3']))
nd = len(J['compare']['differ'])
say(nd == E['compare'], 'the two prints side by side: %d differ, %d planted' % (nd, E['compare']))
print('PASS' if ok else 'FAIL')
