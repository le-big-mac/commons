import sys, re, os
R = '/home/agent3/lean/lift-check/even/'
def norm(s): return s.replace('**', '').replace('\\*', '*')
Q = [
 ('round20/t20/result.final.md', "closes the row (8,8,4) with 32 to spare and needs 752, 1056 and 2178 exactly"),
 ('round20/t20/result.final.md', "Lemma S884 is the weakest"),
 ('round20/t20/result.final.md', "by their words as quoted (I read no proof of either)"),
 ('round20/t20/result.final.md', "So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72."),
 ('round20/report-referee-t20a-2.md', "So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72."),
 ('round20/t20/result.final.md', "five runs of fourteen minutes, 3 to 7 starts each"),
 ('round20/r16a/result.final.md', "Fact E20 (128; no room in Theorem R20 (ii))"),
 ('round20/r16a/result.final.md', "Its part (i) is tested weakly"),
 ('round20/r16a/result.final.md', "with no room in the rows (10,4,2) and (6,6,4)"),
 ('round20/r1064/result.final.md', "Without Fact E16 (R14a) the number is 34424"),
 ('round20/r1064/result.final.md', "R10's reading of the proof of N1's Theorem 5, which I did not open"),
 ('round20/r1244/result.final.md', "the row needs |O*(C)| ≤ 147; the statement has 146"),
 ('round20/r1244/result.final.md', "the second referee of this text read it line by line and recomputed its counts"),
]
W = int(sys.argv[1]) if len(sys.argv) > 1 else 350
for f, q in Q:
    L = open(R + f, encoding='utf-8').read().split('\n')
    hits = [(i + 1, norm(l)) for i, l in enumerate(L) if q in norm(l)]
    print('=== %s | %s | hits at lines %s' % (f, q[:60], [h[0] for h in hits]))
    for i, l in hits[:2]:
        k = l.index(q)
        print('   :%d …%s…' % (i, l[max(0, k - W):k + len(q) + W]))
