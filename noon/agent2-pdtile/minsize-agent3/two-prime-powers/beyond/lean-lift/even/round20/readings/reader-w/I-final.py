import re
D = '/home/agent3/pq2/rule-drafts/round-sec36/'; R = '/home/agent3/lean/lift-check/even/round20/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
def own(t):
    i = t.find('## Report (the referee)'); assert i > 0; return t[i:]
mp = open(D + 'make_pieces36.py', encoding='utf-8').read()
olds = {
 'ITEM8': 'ITEM8 = "Where two roles state the same number"; ODDS8 = "0.75; to the letter it did not come"',
 'R1244q': 'Q(\'R1244\', "the row needs |O\\\\*(C)| ≤ 147; the statement has 146")',
 'three': 'By the reader of this section\'s words, referees mostly neither read nor ran the authors\' programs, two referees say that their counts share one counter, and for the pair with 828 the author and the first referee use the same reduction; I have not looked these three up myself.",',
 't20a': '"; the first referee: " + Q(\'T20\', "So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72.")',
 'S1item': 'Q(\'S1\', ITEM8) + " (" + ODDS8 + ")',
}
for k, o in olds.items(): print('OLD', k, 'count in make_pieces36.py:', mp.count(o))
qs = [('report-referee-r16a1.md', "The author's programs were not read"), ('report-referee-r16b.md', "The author's programs were not audited or re-run"),
      ('report-referee-r1244b.md', "One counter serves both copies."), ('report-referee-r884-by-r1244b.md', "serves all my counts"),
      ('report-referee-r1064b-3.md', "the author's program and the first referee's use the same reduction"),
      ('report-referee-t20a-2.md', "So 1056 stays probed from far below: under (4,4,4,4,4) I met nothing above 72.")]
for f, q in qs: print('Q', f, norm(own(open(R + f, encoding='utf-8').read())).count(norm(q)))
s1 = norm(open(R + 'expect-round20.md', encoding='utf-8').read())
for q in ("Where two roles state the same number", "they agree in every such number", "Where two roles state the same number (the largest \\|N′(B)\\|; a piece of the best multiset; the row's bound), they agree in every such number"): print('S1', s1.count(q), q[:50])
r = norm(open(R + 'r1244/result.final.md', encoding='utf-8').read())
print('R1244 full', r.count("With 600 and 2178 the row needs |O\\*(C)| ≤ 147; the statement has 146"))
L = open(R + 't20/result.final.md', encoding='utf-8').read().split('\n')
print('t20:586', L[585][:400]); print('t20:587', L[586][:300])
L = open(R + 'r16a/result.final.md', encoding='utf-8').read().split('\n')
for i in range(436, 441): print('r16a:%d' % (i + 1), L[i][:200])
b = open(D + 'section-36.built.md.txt', encoding='utf-8').read()
for w in ('padded', 'stopped at once', 'were not opened', 'N1, T12, T13, T14'): print('built has', repr(w), b.count(w))
