"""Role K23.  Puts result.md together from the parts, with a few replacements (each old text must stand exactly once)
and with the output files copied in at the marks {{FILE:name}}; asserts that the table of sums in the proof of
Theorem 2 has 31 rows."""
import re, sys
parts = ['text-0.md', 'text-1.md', 'text-2a.md', 'text-2b.md', 'text-3.md', 'text-45.md', 'text-67.md']
txt = '\n'.join(open(p).read().rstrip('\n') + '\n' for p in parts)
REPL = [
 ("(In (Ξ1) every one of the twenty-three elements is a single element at one of 3, 11, 13, and 3 − 11 + 13 = 5 is not the sum; in the words of `apart/apart.md` these are not sets of its kind: 13 has two classes of more than one element in (Ξ1), 11 has two in (Ξ2).)",
  "(In both configurations every one of the twenty-three elements is a single element of 3, of 11 or of 13 (2 + 10 + 11 and 2 + 9 + 12), and the sum is e_3·3 + e_11·11 + e_13·13 for the signs on S_3, S^11, S^13: −3v − 11v + 13v = −v and 3v − 11v + 13v = 5v. But in the words of `apart/apart.md` these are not sets of its kind: 13 has two classes of more than one element in (Ξ1), 11 has two in (Ξ2).)"),
 ("*A further element* (the structures with 22 elements in full groups): it lies in a third group, alone, so it is an occupied class U of one element in a group that is not full;",
  "*A further element* (the structures with 22 elements in full groups): the full groups are whole classes modulo 11^(a−1), so it lies in a group of its own and is an occupied class U of one element in a group that is not full;"),
 ("The table has all 11 + 16 + 6 + 5 + 1 + 1 nonempty sets with their sums: 4 patterns of E_357 and E_3, E_5, E_7; F_11(∅) and 4 + 4 + 4 for the three pairs, less none; F_13(∅) and 4; F_17(∅) and 3 (the set F_17({3,5}), t·(1; 1, 1) is empty: its one free element would have the sum 3t); F_19(∅); Z_23.)",
  "The table has all 31 nonempty sets with their sums: 7 of W (E_3, E_5, E_7 and the four patterns of E_357); 13 of 11 (F_11(∅) and four for each of the three pairs); 5 of 13 (F_13(∅) and four); 4 of 17 (F_17(∅) and three: the set F_17({3,5}), t·(1; 1, 1) is empty, its one free element would have the sum 3t); F_19(∅); Z_23.)"),
 ("Z_17, Z_19 (one full group with single elements): 17v′ + Σ and 19v′ + Σ are ±1 or ±5 only for 17 − 12 = 5, with P = {5,7} admissible at 17; then S_5 and S_7 lie in pieces of 17 of at least four and six elements, but with at least 15 single elements (two or more T-pieces: r ≥ 2 and 17 − r + 2r ≤ 23 with all of them in the two pieces) the pieces of 17 hold at most eight elements: no.",
  "Z_17, Z_19 (one full group with single elements): 17v′ + Σ and 19v′ + Σ are ±1 or ±5 only for 17 − 12 = 5, with P = {5,7} admissible at 17; then the ten elements of S_5 ∪ S_7 lie in at most two classes modulo 17^(a_17), and B in at most 2 + 13 = 15 classes, fewer than the seventeen of a full group: no."),
 ("The line \"the largest value by structure\" for 19 (it is complete from the top: 20, 18, 12, 12, 8, 2, 0, …) and the line 'without \"pairwise disjoint\"' show:",
  "The line \"the largest value by structure\" for 19 (sorted from the top: 20, 18, 12, …) and the line 'without \"pairwise disjoint\"' (20, 18, 12 for the three largest structures) show:"),
 ("the form of Theorem 2 with two conditions that the class sizes do not show and a formula for the count; Proposition T3's and Proposition 4's forms, which K21 has from T19's Propositions T2′ and 3′, its referees').",
  "the form of Theorem 2 with two conditions that the class sizes do not show and a formula for the count; the forms of Proposition T3 and of Proposition 4, which K21 credits to T19's Proposition T2′ (\"its second referee's\") and to T19's Proposition 3′)."),
 ("**The table of Lemma Z23**: `zq23.py`, its output is in part 2 (proof of Lemma Z23).",
  "**The table of Lemma Z23**: `zq23.py`, its output is in part 2 (proof of Lemma Z23). A second computation by another method (`zq23b.py`, `zq23b.out`): the list of structures by a second recursion, and for every structure and every placement the sets F_q(P; v, e) listed as sets of signings and their union counted:\n\n```\n{{FILE:zq23b.out}}\n```"),
 ("| Lemma Z23 | the table is computed (`zq23.py`); on multisets:",
  "| Lemma Z23 | the table is computed (`zq23.py`) and computed again by listing the sets (`zq23b.py`); on multisets:"),
]
RUNS = [l.strip() for l in open('runs.txt') if l.strip()]          # the test outputs, in the order of the text
txt = txt.replace('{{FILE:text-3-table.md}}', open('text-3-table.md').read().rstrip('\n'))
for old, new in REPL:
    assert txt.count(old) == 1, old[:80]
    txt = txt.replace(old, new)
for old, new in [tuple(b.split('\n=====>\n')) for b in open('late_repl.txt').read().split('\n#####\n') if b.strip()]:
    old = old.strip('\n'); new = new.strip('\n')
    assert txt.count(old) == 1, old[:80]
    txt = txt.replace(old, new)
# the output of zq23.py without the two lines per prime that the proof does not use
zq = []; top2 = None
for l in open('zq23.out').read().rstrip('\n').split('\n'):
    if l.startswith('   the largest |F_q(empty)| by structure') or l.startswith('   the largest value by the number of single elements'): continue
    mm = re.match(r'q = \d+: .*the values from the top: \[(\d+), (\d+)', l)
    if mm: top2 = (mm.group(1), mm.group(2))
    mv = re.match(r'   (\d+) = ', l)
    if mv and mv.group(1) not in top2: continue
    zq.append(l)
assert len([l for l in zq if l.startswith('q = ')]) == 4 and len([l for l in zq if re.match(r'   (\d+) = ', l)]) == 2 + 2 + 5 + 5
assert txt.count('ZQ23OUT') == 1
txt = txt.replace('ZQ23OUT', '\n'.join(zq))
# the runs of test_m23.py: one row of a table for each, taken from its output lines by the patterns below
PAT = [('multisets', r'in the setting M: (\d+) \('), ('pairwise disjoint', r'pairwise disjoint: (\d+); not'), ('not pairwise disjoint', r'; not: (\d+)\)'), ('divisors gone through', r'divisors gone through: (\d+)'),
       ('23 live', r'23 live: (\d+) multisets'), ('two live levels of 11', r'two live levels of a prime: (\d+) cases'),
       ('11: two full groups', r'11 with two full groups at its first live level: (\d+) multisets'), ('of them with 4', r'; 4 met (\d+) times'),
       ('11: no single element', r'11 with one full group without a single element: (\d+) multisets'), ('of them with 2050', r'; 2050 met (\d+) times'),
       ('11 and 13 live', r'multisets with 11 and 13 both live: (\d+);'), ('a signing at a divisor with 13 and 11', r'\(all levels live\): (\d+); in a configuration'),
       ('in (Ξ1) or (Ξ2)', r'in a configuration of Proposition X: (\d+) '), ('X inside W', r'of these with the two signings in W: (\d+) '),
       ('near the top (a formula asserted)', r'W disjoint from every Z_q: (\d+) multisets'), ('count 947100', r'count = 947100: (\d+) multisets'), ('count 947098', r'count = 947098: (\d+) \('),
       ('every other multiset', r'count <= 947094: (\d+) multisets'), ('largest count among these', r'the largest count met among them: (\d+)'),
       ('largest count, not pairwise disjoint', r'not disjoint: count <= 943702 \(the largest met: (\d+)\)'),
       ('structures of first live levels met', r'met at first live levels: (\d+)')]
rowsT = []; tot = {}; names = []
for f in RUNS:
    out = open(f).read().rstrip('\n'); first = out.split('\n')[0]
    m = re.match(r'seed (\d+)( \((\w+)\))?, (\d+) s', first); assert m, f
    names.append('`test_m23.py %s 840%s` (`%s`)' % (m.group(1), (' ' + m.group(3)) if m.group(3) else '', f))
    vals = []
    for k, pat in PAT:
        g = re.findall(pat, out); assert len(g) == 1, (f, k, g)
        vals.append(int(g[0]))
        if 'largest' not in k and 'structures' not in k: tot[k] = tot.get(k, 0) + int(g[0])
        else: tot[k] = max(tot.get(k, 0), int(g[0]))
    rowsT.append(vals)
    assert 'Traceback' not in open(f.replace('.out', '.err')).read() and open(f.replace('.out', '.err')).read() == '', f
assert tot['multisets'] == tot['pairwise disjoint'] + tot['not pairwise disjoint'] == tot['near the top (a formula asserted)'] + tot['every other multiset']
print('a signing at a divisor with 13 and 11:', tot['a signing at a divisor with 13 and 11'], '; in a configuration:', tot['in (Ξ1) or (Ξ2)'])
tab = ['| | ' + ' | '.join('run %d' % (i + 1) for i in range(len(RUNS))) + ' | together |', '|---|' + '---|' * (len(RUNS) + 1)]
for j, (k, pat) in enumerate(PAT):
    tab.append('| %s | %s | %s |' % (k, ' | '.join(str(r[j]) for r in rowsT), ('%d' % tot[k]) if ('largest' not in k and 'structures' not in k) else ('largest %d' % tot[k])))
runs_txt = 'The runs: ' + '; '.join('run %d: %s' % (i + 1, nm) for i, nm in enumerate(names)) + '. Each row of the table is taken from the output lines by `assemble.py` (one pattern for each row; each must match once):\n\n' + '\n'.join(tab)
assert txt.count('{{TESTRUNS}}') == 1 and txt.count('{{TOTALS}}') == 1
txt = txt.replace('{{TESTRUNS}}', runs_txt)
txt = txt.replace('{{TOTALS}}', 'No assertion failed in these %d runs: %d multisets, %d divisors gone through. The output files have every line in full, with more counts than the table: by the pair P at each prime, by the pattern (j, [k_0 ∈ T_13], [S_3 ⊂ T_19], h) near the top, by the set of the primes with a live level, by the kinds built in the mode special.' % (len(RUNS), tot['multisets'], tot['divisors gone through']))
def put(m):
    s = open(m.group(1)).read().rstrip("\n")
    if m.group(1) == "bymod23.out":           # of the 32 lines "Pi = ..." five are shown
        keep = ("Pi = ()  ", "Pi = (11, 13)  ", "Pi = (11, 23)  ", "Pi = (11, 13, 17, 19)  ", "Pi = (11, 13, 17, 19, 23) "); ls = s.split("\n")
        out = [l for l in ls if not l.startswith("  Pi = ") or l.strip().startswith(keep)]
        assert len(ls) - len(out) == 27, len(ls) - len(out)
        s = "\n".join(out)
    return s
txt = re.sub(r'\{\{FILE:([^}]+)\}\}', put, txt)
rows = [l for l in txt.split('\n') if re.match(r'^\| (23t|21t|19t|17t|15t|13t|11t|9t|7t|5t|3t|t) \|', l)]
assert len(rows) == 31, len(rows)
assert '{{' not in txt and 'TODO' not in txt
open('result.md', 'w').write(txt)
print('result.md: %d characters, %d bytes, %d words, %d lines; the table of sums has %d rows; runs: %s' % (len(txt), len(txt.encode()), len(txt.split()), txt.count('\n'), len(rows), RUNS))
print('together:', tot)
