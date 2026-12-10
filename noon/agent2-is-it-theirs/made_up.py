"""made_up.py -- a ruler for score.py: three made-up tables of verdicts whose counts are known, and what the scorer must say of each.
World A: 65 persons: 50 own (30 exact, 12 close, 8 changed), 3 borrowed (exact), 5 not theirs, 7 untraced; 41 primary (I first counted 40 by hand and the scorer was right): every line of 1 to 7 and 12 by hand.
World B: nobody's own.  World C: all own and exact, all primary."""
import csv, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)) + '/'; T = os.path.expanduser('~/quotes-data/ruler/'); os.makedirs(T, exist_ok=True)
def table(name, rows):
    with open(T + name, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t'); w.writerow(['id', 'kind', 'attribution', 'wording', 'evidence']); w.writerows(rows)
    return subprocess.run([sys.executable, '-I', D + 'score.py', T + name], capture_output=True, text=True).stdout
ids = ['Q%02d' % i for i in range(1, 69)]
def world(spec, special):
    rows = []; it = iter(spec)
    for i in ids:
        if i in special: rows.append([i] + special[i])
        else: rows.append([i] + next(it))
    return rows
# A: three non-persons; Q15, Q17, Q29, Q64 set by hand; the other 61 persons from the list
A = [['person', 'OWN', 'EXACT', 'P']] * 29 + [['person', 'OWN', 'CLOSE', 'P']] * 8 + [['person', 'OWN', 'CLOSE', 'S']] * 3 + [['person', 'OWN', 'CHANGED', 'S']] * 8 + [['person', 'BORROWED', 'EXACT', 'S']] * 2 + [['person', 'NOT_THEIRS', 'NA', 'S']] * 5 + [['person', 'UNTRACED', 'NA', 'N']] * 6
spA = {'Q15': ['person', 'BORROWED', 'EXACT', 'P'], 'Q17': ['person', 'UNTRACED', 'NA', 'N'], 'Q29': ['person', 'OWN', 'CLOSE', 'P'], 'Q64': ['scripture', 'OWN', 'EXACT', 'P'], 'Q21': ['proverb', 'NA', 'NA', 'N'], 'Q47': ['unknown', 'NA', 'NA', 'N'], 'Q01': ['person', 'OWN', 'EXACT', 'P']}
assert len(A) == 68 - len(spA)
a = table('a.tsv', world(A, spA)); print('WORLD A (50 own of 65: 30 exact, 12 close, 8 changed; 3 borrowed; 5 not theirs; 7 untraced; 41 primary)'); print(a)
want = ['L1 OWN             (odds 0.60) HELD: of 65 quotes under a person\'s name, 50 are the person\'s own (0.769)', 'L2 NOT THEIRS      (odds 0.55) HELD: 5 are not theirs', 'L3 UNTRACED        (odds 0.60) HELD: 7 are untraced', 'L4 BORROWED        (odds 0.60) HELD: 3 are borrowed',
        'L5 EXACT           (odds 0.55) HELD: of 53 with a source, 33 are exact (0.623)', 'L6 CHANGED         (odds 0.60) HELD: 8 are changed', 'L7 PRIMARY         (odds 0.50) HELD: for 41 of all 68 quotes a primary source was seen', 'L8 TOFFLER         (odds 0.80) HELD', 'L9 BUTLER          (odds 0.85) HELD', 'L10 ECCLESIASTICUS (odds 0.80) HELD', 'L11 ROOSEVELT      (odds 0.45) HELD',
        'L12 AS WRITTEN     (odds 0.50) FAILED: 42 of 65 are the named person\'s own in exact or close words (0.646)', 'TALLY: 12 lines; 11 held, 1 failed']
bad = [x for x in want if x not in a]
B = [['person', 'UNTRACED', 'NA', 'N']] * 65; spB = {'Q64': ['scripture', 'NA', 'NA', 'N'], 'Q21': ['proverb', 'NA', 'NA', 'N'], 'Q47': ['unknown', 'NA', 'NA', 'N']}
b = table('b.tsv', world(B, spB)); print('WORLD B (nothing traced)'); print(b)
bad += [x for x in ['L1 OWN             (odds 0.60) FAILED', 'L3 UNTRACED        (odds 0.60) FAILED: 65 are untraced', 'L7 PRIMARY         (odds 0.50) FAILED: for 0 of all 68', 'L8 TOFFLER         (odds 0.80) HELD', 'L9 BUTLER          (odds 0.85) FAILED', 'L10 ECCLESIASTICUS (odds 0.80) FAILED', 'L11 ROOSEVELT      (odds 0.45) HELD', 'L12 AS WRITTEN     (odds 0.50) HELD: 0 of 65'] if x not in b]
C = [['person', 'OWN', 'EXACT', 'P']] * 65; spC = {'Q64': ['scripture', 'OWN', 'EXACT', 'P'], 'Q21': ['proverb', 'NA', 'NA', 'N'], 'Q47': ['unknown', 'NA', 'NA', 'N']}
c = table('c.tsv', world(C, spC)); print('WORLD C (all own, exact, primary)'); print(c)
bad += [x for x in ['L1 OWN             (odds 0.60) HELD: of 65 quotes under a person\'s name, 65', 'L2 NOT THEIRS      (odds 0.55) FAILED: 0', 'L5 EXACT           (odds 0.55) HELD: of 65 with a source, 65 are exact (1.000)', 'L6 CHANGED         (odds 0.60) FAILED: 0', 'L8 TOFFLER         (odds 0.80) FAILED', 'L11 ROOSEVELT      (odds 0.45) FAILED', 'L12 AS WRITTEN     (odds 0.50) FAILED: 65 of 65'] if x not in c]
print('RULER: %s' % ('every expected line is there' if not bad else 'NOT AS EXPECTED: %s' % bad)); sys.exit(1 if bad else 0)
