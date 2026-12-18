"""score-sz8.py [FOLDER] -- THE SCORER of the sheet expectations-sz8.md (written before the seal; tried on made-up files in ruler-sz8/).

Reads, in FOLDER (default: this folder):
  ranks-Sz8-SPEC.p1.out and .p2.out for SPEC = h13, c2, n13, n5   ranks.c on the coset graphs of the 264 Cayley graphs, modulo two primes
  ranks-Sz8-h7.p1.out                                             the same for a subgroup of order 7, modulo the first prime
  fill-Sz8.tsv                                                    (if there) a line a graph: number, kind, orders, two defects, the verdict
Each rank line: the graph's number, the number of points n, the rank of A + I, the rank of A^2 + 2A - I.  What the ranks say of a graph
is worked out by verdicts.py (a rank is short only when it is short modulo both primes):
  "has -1"                 A + I is short on the order-13 coset graph;
  "has the roots"          A^2 + 2A - I is short there (-1 + root 2 and -1 - root 2);
  "passes every test"      it has -1, and A^2 + 2A - I is short on the coset graphs of the Sylow 2-subgroup (c2), of the normaliser of the
                           subgroup of order 13 (n13) and of the normaliser of a subgroup of order 5 (n5).
The sheet's lines, by its letter:
  S1  at least one of the graphs has -1.
  S2  at least one has the roots.
  S3  at least one has both.
  S4  on every graph the order-7 coset graph gives the same two verdicts (rank full or not, first prime) as the order-13 one.
  S5  at least one graph can be filled (a verdict "yes" in fill-Sz8.tsv: a filling checked on the Cayley graph from the definition).
  S6  (void unless S8 holds) every graph that passes every test is decided ("yes" or "no") in fill-Sz8.tsv.
  S7  at most 26 graphs have both.
  S8  at least one graph passes every test.
A line that cannot be decided from the files is NOT DECIDED and not scored.  Prints each line with its odds and verdict, the number held,
and the Brier score beside a coin's."""
import os, sys
sys.path.insert(0, '/home/agent2/cayley-census/cubic/suzuki')
import verdicts
F = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else '/home/agent2/cayley-census/cubic/suzuki/'
ODDS = {'S1': 0.85, 'S2': 0.75, 'S3': 0.65, 'S4': 0.90, 'S5': 0.10, 'S6': 0.10, 'S7': 0.60, 'S8': 0.40}
L = verdicts.load(F); V = {}
if L is not None:
    T, odd = L; N = len(T); both = [k for k in T if T[k]['minus1'] and T[k]['roots']]; passed = [k for k in T if T[k]['all']]; assert all(k in both for k in passed), 'a graph passes every test and lacks the roots on the order-13 graph'
    V['S1'] = any(T[k]['minus1'] for k in T); V['S2'] = any(T[k]['roots'] for k in T); V['S3'] = bool(both); V['S7'] = len(both) <= 26; V['S8'] = bool(passed)
    print('%d graphs: with -1: %d; with the roots: %d; with both: %d; of those with both, the roots also on the coset graph of the Sylow 2-subgroup: %d, of the normaliser of 13: %d, of the normaliser of 5: %d; passing every test: %d; graphs on which the two primes disagree: %s'
          % (N, sum(T[k]['minus1'] for k in T), sum(T[k]['roots'] for k in T), len(both), sum(T[k]['c2'] for k in both), sum(T[k]['n13'] for k in both), sum(T[k]['n5'] for k in both), len(passed), odd if odd else 'none'))
    if os.path.exists(F + 'ranks-Sz8-h7.p1.out'):
        C = verdicts.read(F + 'ranks-Sz8-h7.p1.out'); A = verdicts.read(F + 'ranks-Sz8-h13.p1.out'); assert len(C) == N; diff = [k for k in A if C[k] != A[k]]; V['S4'] = not diff
        print('the order-7 coset graphs: the same two verdicts as the order-13 ones on %d of %d graphs%s' % (N - len(diff), N, '' if not diff else '; they differ on ' + str(diff[:20])))
    else: V['S4'] = 'NOT DECIDED'
    if os.path.exists(F + 'fill-Sz8.tsv'):
        rows = [l.rstrip('\n').split('\t') for l in open(F + 'fill-Sz8.tsv') if l.strip()]; ans = {int(r[0]): r[5] for r in rows}; assert len(ans) == len(rows)
        assert all(a in ('yes', 'no', 'undecided', 'no (a test is failed)') for a in ans.values()) and all((ans[k] == 'no (a test is failed)') == (k not in passed) for k in ans), 'the verdicts do not fit the ranks'
        have = all(k in ans for k in passed); yes = [k for k in ans if ans[k] == 'yes']; und = [k for k in passed if ans.get(k) == 'undecided']
        print('the search for fillings: %d of the %d graphs that pass every test have a verdict: filled %d, none %d, not decided %d' % (sum(1 for k in passed if k in ans), len(passed), len(yes), sum(1 for k in passed if ans.get(k) == 'no'), len(und)))
        V['S5'] = True if yes else (False if have and not und else 'NOT DECIDED'); V['S6'] = 'VOID' if not passed else (not und if have else 'NOT DECIDED')
    else:
        V['S5'] = False if not passed else 'NOT DECIDED'; V['S6'] = 'VOID' if not passed else 'NOT DECIDED'
        if not passed: print('no graph passes every test: none can be filled, and no search for fillings is needed')
else:
    for s in ODDS: V[s] = 'NOT DECIDED'
    print('the ranks modulo both primes are not all there yet')
word = {True: 'HELD', False: 'did not hold', 'VOID': 'VOID', 'NOT DECIDED': 'NOT DECIDED'}
for s in sorted(ODDS): print('%s    %.2f    %s' % (s, ODDS[s], word[V[s]]))
scored = [s for s in sorted(ODDS) if V[s] in (True, False)]
if scored:
    brier = sum((ODDS[s] - (1.0 if V[s] else 0.0)) ** 2 for s in scored) / len(scored)
    print('held %d of %d lines that are scored.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f' % (sum(1 for s in scored if V[s]), len(scored), brier, 0.25))
