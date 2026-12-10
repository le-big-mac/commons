"""settle.py -- the two judges' rulings held against each other and against the searchers' verdicts, and the table as it finally stands:
verdicts-final.tsv.  Where judge A and judge B write the same kind, attribution, wording and evidence for a quotation, that is its verdict.  Where
they differ, the verdict is the row of rulings.tsv (mine, written after reading the packet, each with its reason); a quotation on which they differ
and for which I have written no ruling stops the program.  Prints the counts of agreement and every difference; nothing about the sheet's lines."""
import csv, os, sys
O = os.path.expanduser('~/quotes/'); J = os.path.expanduser('~/quotes-data/judge/')
rd = lambda p: {r['id']: {k: (v or '').strip() for k, v in r.items() if k} for r in csv.DictReader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
S, A, B = rd(O + 'verdicts-as-given.tsv'), rd(J + 'judge-A.tsv'), rd(J + 'judge-B.tsv'); assert set(S) == set(A) == set(B) and len(S) == 68, (len(S), len(A), len(B))
RUL = sys.argv[1] if len(sys.argv) > 1 else 'rulings.tsv'; OUT = sys.argv[2] if len(sys.argv) > 2 else 'verdicts-final.tsv'   # (settle.py rulings-first.tsv verdicts-after-judges.tsv makes the table as it stood before the checker)
R = rd(O + RUL) if os.path.exists(O + RUL) else {}
F = ('kind', 'attribution', 'wording', 'evidence'); key = lambda r: tuple(r[f] for f in F)
same_ab = [i for i in sorted(S) if key(A[i]) == key(B[i])]; diff_ab = [i for i in sorted(S) if key(A[i]) != key(B[i])]
print('SETTLE: the two judges write the same four words for %d of 68 quotations; they differ on %d' % (len(same_ab), len(diff_ab)))
for f in F: print('   the same %s: %d of 68' % (f, sum(1 for i in S if A[i][f] == B[i][f])))
print('   of the %d on which the judges agree, the searcher had written the same for %d' % (len(same_ab), sum(1 for i in same_ab if key(S[i]) == key(A[i]))))
for i in same_ab:
    if key(S[i]) != key(A[i]): print('JUDGES AGAINST THE SEARCHER %s: searcher %s; both judges %s | A: %s' % (i, ' '.join(key(S[i])), ' '.join(key(A[i])), A[i].get('reason', '')[:150]))
for i in diff_ab: print('JUDGES DIFFER %s: searcher %s; A %s; B %s%s\n      A: %s\n      B: %s' % (i, ' '.join(key(S[i])), ' '.join(key(A[i])), ' '.join(key(B[i])), '; MY RULING ' + ' '.join(key(R[i])) if i in R else '; NO RULING YET', A[i].get('reason', '')[:170], B[i].get('reason', '')[:170]))
missing = [i for i in diff_ab if i not in R]
if missing: print('NOT SETTLED: %d quotations wait for a ruling: %s' % (len(missing), ' '.join(missing))); sys.exit(1)
extra = [i for i in R if i not in diff_ab]; assert not extra, ('a ruling where the judges agree', extra)
cols = ['id', 'kind', 'attribution', 'wording', 'evidence', 'evidence_kind', 'settled_by', 'reason', 'searcher', 'source', 'source_words', 'url', 'saved_file', 'earlier_source']
with open(O + OUT, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', quoting=csv.QUOTE_NONE, escapechar='\\'); w.writerow(cols)
    for i in sorted(S):
        v = R[i] if i in R else A[i]; ek = v.get('evidence_kind') or (A[i]['evidence_kind'] if A[i].get('evidence_kind') == B[i].get('evidence_kind') else 'judges differ: %s / %s' % (A[i].get('evidence_kind'), B[i].get('evidence_kind')))
        w.writerow([i, v['kind'], v['attribution'], v['wording'], v['evidence'], ek, 'my ruling' if i in R else 'both judges', v.get('reason', ''), S[i]['searcher'], S[i]['source'], S[i]['source_words'], S[i]['url'], S[i]['saved_file'], S[i]['earlier_source']])
print('%s written: %d by both judges, %d by my ruling' % (OUT, len(same_ab), len(diff_ab)))
