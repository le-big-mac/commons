"""cubic/beyond/three-free-exact.py HUBS SURVIVORS C-PRINT-OUT OUT-STEM [KIND-II.tsv KIND-II.free.jsonl] : THE EXACT PART AND THE MERGE for
the search with the C program (three-free.c; 17 December 2026).

SURVIVORS: the skeletons of the first kind that three-free-c wrote out (transitive; none of its words has a cycle whose length
3 divides); one a line: the steps a, b, c on the cosets.  For each the order of the group they generate is worked out exactly
(sympy).  C-PRINT-OUT: the C program's one line (for the count of what it went through).  KIND-II.tsv and its .free.jsonl: the
tally and the found skeletons of three-free.py HUBS run II, if given.
Written, in three-free.py's own formats so that three-free-orders.py and the scorer read them:
  OUT-STEM.tsv                kind, |P|, "3 divides" / "3 does not divide", how, number
                              (for kind I the row "quick" counts the C program's COMBINATIONS with the third step that it
                              settled by a word, transitive or not, and those it never built because the word ab settled them
                              are not counted at all: see the C program's line; the rows "exact" count skeletons)
  OUT-STEM.free.jsonl         every skeleton with 3 not dividing |P|: kind, |P|, the steps.
(OUT-STEM is three-free-HUBS for a run that counts; another stem for a trial.)"""
import collections, json, re, sys
from sympy.combinatorics import Permutation, PermutationGroup
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG, SURV, CPRINT, STEM = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]; K2 = sys.argv[5:7] if len(sys.argv) > 6 else None
k = 4 * int(HUBS_ARG); cline = open(CPRINT, encoding='utf-8').read().strip()
m = re.search(r'kind I, (\d+) hub cosets \((\d+) cosets\), (?:pruned: (\d+) combinations of the steps a and b; the word ab has no cycle whose length 3 divides for (\d+) of them; for those, (\d+) combinations with the third step; transitive and none of the nine words has such a cycle: (\d+); nor any of twelve more words: (\d+)|every combination: (\d+) combinations; (\d+) transitive skeletons; none of the nine words has a cycle whose length 3 divides for (\d+) of them)', cline)
assert m and m.group(1) == HUBS_ARG and int(m.group(2)) == k, 'the C program\'s line is not for %s hub cosets' % HUBS_ARG
built, written = (int(m.group(5)), int(m.group(7))) if m.group(3) else (int(m.group(9)), int(m.group(10)))
tally = collections.Counter(); free = []; n = 0
for line in open(SURV, encoding='utf-8'):
    if not line.strip(): continue
    parts = [[int(x) for x in p.split()] for p in line.strip().split(';')]; assert len(parts) == 3 and all(sorted(p) == list(range(k)) for p in parts) and all(p[p[i]] == i for p in parts for i in range(k))
    n += 1; P = int(PermutationGroup([Permutation(p) for p in parts]).order()); three = '3 divides' if P % 3 == 0 else '3 does not divide'; tally[('I', P, three, 'exact')] += 1
    if P % 3: free.append({'kind': 'I', 'P': P, 'perm': {'a': parts[0], 'b': parts[1], 'c': parts[2]}})
assert n == written, 'the file holds %d skeletons, the C program\'s line says %d' % (n, written)
tally[('I', '-', '3 divides', 'quick')] = built - written
if K2:
    for l in list(open(K2[0], encoding='utf-8'))[1:]:
        r = l.rstrip('\n').split('\t'); assert r[0] == 'II'; tally[('II', int(r[1]) if r[1] != '-' else '-', r[2], r[3])] += int(r[4])
    for l in open(K2[1], encoding='utf-8'):
        rec = json.loads(l); assert rec.get('capped') or rec['kind'] == 'II'; free.append(rec)
with open(B + STEM + '.tsv', 'w', encoding='utf-8') as f:
    f.write('kind\tP\tthree\thow\tskeletons\n')
    for (kind, P, three, how), c in sorted(tally.items(), key=lambda x: (x[0][0], x[0][2], x[0][1] if isinstance(x[0][1], int) else 0)): f.write('%s\t%s\t%s\t%s\t%d\n' % (kind, P, three, how, c))
with open(B + STEM + '.free.jsonl', 'w', encoding='utf-8') as f:
    for rec in free: f.write(json.dumps(rec) + '\n')
fr = sorted((kind, P, c) for (kind, P, three, how), c in tally.items() if three == '3 does not divide')
print('%s hub cosets, the first kind: %d skeletons left by the C program\'s words; exact orders: %s' % (HUBS_ARG, n, sorted((P, c) for (kind, P, three, how), c in tally.items() if kind == 'I' and how == 'exact')))
print('%s hub cosets%s: the groups on the cosets whose order 3 DOES NOT DIVIDE (kind, order, skeletons): %s' % (HUBS_ARG, ', both kinds' if K2 else ', the first kind only', fr if fr else 'NONE'))
