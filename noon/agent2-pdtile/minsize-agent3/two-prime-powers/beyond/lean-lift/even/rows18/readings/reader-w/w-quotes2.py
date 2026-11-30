"""w-quotes2.py: second look. For each new quotation of section 35 as built: how often it stands in the file of the
speaker named, and the words around its first place."""
import os, re
E = '/home/agent3/lean/lift-check/even/'
Q = [
 ('round19/report-referee-t18c.md', 'false for the three rows'),
 ('round19/report-referee-t18c.md', 'would be 9006'),
 ('round19/report-referee-t18c.md', 'Not so.'),
 ('rows18/report-referee-r8b.md', 'one sentence of part 3 is false'),
 ('rows18/report-referee-r14a2.md', 'one overclaim about the tests'),
 ('round19/report-referee-t18c-2.md', 'This is not an independent reading.'),
 ('rows18/report-referee-r10b-2.md', 'one wrong count of vectors, two equalities that should be inequalities'),
 ('rows18/report-referee-r8a-2.md', 'skips two sub-cases'),
 ('rows18/report-referee-r14a3-2.md', 'by Lemmas I and W alone'),
 ('rows18/report-referee-r14a3-2.md', 'wrong as worded'),
 ('rows18/report-referee-r8a.md', 'That reading is unrefereed.'),
 ('rows18/r8/result.final.md', 'the reduction (given Remark P86′ and Lemma N18 (b) to (d) it suffices to show |S′| ≤ 136 under (4,4,4,4,2) and ≤ 168 under (6,4,4,2,2)): the third referee\'s sentence, quoted in the brief'),
 ('rows18/r8/result.final.md', '(C), (C′) and the bounds 34 (with the count 20) and 142 of Lemma E864 (2), (3); the sum 662 of (4)'),
 ('rows18/r8/result.final.md', '(1) is T18\'s Lemma E666 (1), word for word, for the classes of 8, 6, 4'),
 ('rows18/r14a/result.final.md', 'T18\'s third referee\'s'),
 ('round19/report-referee-t18b-2.md', 'probe the constants from below only'),
 ('round19/report-referee-t18a-2.md', 'only from far below'),
 ('round19/t18/result.final.md', 'Found in the last hour of the sitting and written once'),
 ('round19/report-referee-t18b.md', 'holds as written'),
 ('round19/t18/result.final.md', 'which is not an independent reading'),
 ('fifteen/t15/result.final.md', 'the statement is the first referee\'s'),
 ('fifteen/t15/result.final.md', 'read by the first referee at its second look'),
 ('fifteen/t15/result.final.md', 'and used as stated by the third'),
 ('round19/t18/result.final.md', 'that remark was added after T15\'s reports and read at the second look of T15\'s third referee'),
 ('round19/expect-referees-eighteen.md', 'A referee closes one or more of the six open rows with a proof'),
 ('round19/expect-referees-eighteen.md', 'no gap'),
 ('rows18/expect-rows18.md', 'R10 claims the row (10,4,4) closed'),
 ('rows18/expect-rows18.md', 'R14a or R14b claims the row (14,2,2) closed'),
 ('rows18/expect-rows18.md', 'R8 claims the row (8,6,4) closed'),
 ('rows18/expect-rows18.md', 'All three rows are claimed closed in this round'),
 ('rows18/expect-rows18.md', 'Some role returns a multiset above the best known for its row'),
 ('eighteen-even/expect-even18.md', 'Some parity pattern has overlap 0: the lift has 115208 bad signings of 262144, twice 57604'),
 ('eighteen-even/expect-even4-18.md', 'Some lift to Z_11340 has 115208 bad signings, twice 57604'),
 ('quarter/one/table.out', '86387'),
 ('rows18/brief-referee-r14a3.md', 'r10'),
]
for f, q in Q:
    try:
        s = open(E + f, encoding='utf-8').read()
    except Exception as e:
        print('CANNOT READ', f, e); continue
    n = s.count(q); k = s.find(q)
    ctx = s[max(0, k - 170):k + len(q) + 130].replace('\n', ' ⏎ ') if k >= 0 else ''
    print('%d | %s | %s\n      …%s…' % (n, f, q[:60], ctx))
