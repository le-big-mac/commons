# quotes3.py -- the quotations and look-ups of the changed sentences, each at its source (white space reduced,
# the markdown escape before * taken out); prints the place with context.
import re, sys
E = '/home/agent3/lean/lift-check/even/'
def norm(s):
    return re.sub(r'\s+', ' ', s).replace('\\*', '*')
cache = {}
def T(f):
    if f not in cache:
        cache[f] = norm(open(E + f, encoding='utf-8').read())
    return cache[f]
def look(f, q, ctx=220, maxhits=3, fold=False):
    t = T(f); qq = norm(q)
    tt, q2 = (t.lower(), qq.lower()) if fold else (t, qq)
    hits = [m.start() for m in re.finditer(re.escape(q2), tt)]
    print('## %-38s | %s | hits: %d' % (f, qq[:90], len(hits)))
    for h in hits[:maxhits]:
        print('     … ' + t[max(0, h - ctx):h] + '>>>' + t[h:h + len(qq)] + '<<<' + t[h + len(qq):h + len(qq) + ctx] + ' …')
    return len(hits)

FIN = norm(open(E + 'below/sa/result.final.md', encoding='utf-8').read())
Q = [
 ('below/report-referee-sab.md', "In my part the text stands: Lemma A5, Lemma A6, Proposition A7 (b), (c), (d) and Theorem A are proved as written, given the lemmas they name (`kconst/one`'s Lemmas N and R, P2's Lemma J (ii) and J′, `root/one`'s Lemma B and the tail) and given Lemma A4 and Direct from the first half, which were not mine to referee."),
 ('below/report-referee-saa-2.md', "The revision is sound in its mathematics: every one of my six changes is made, the new proofs hold, and the rows of Theorem B come out again with my own tables for the prime powers."),
 ('below/report-referee-sab-2.md', "The revision stands in what it proves: my changes are made, the tail from 38 and NP*(36) = 115552024 hold, U°(m) is proved by the proof of Theorem A, and Proposition A7 (0) and both examples of two least divisors hold."),
 ('below/report-referee-sac-2.md', "the new numbers all hold by my own program, and none of my changes made a neighbouring sentence false."),
 ('kconst/two/result.md', 'at least two i with ρ_i ≥ 1 and at least two with γ_i ≥ 1'),
 ('kpairs/p2/result.final.md', 'Let L be odd, p ≠ q primes ≥ 5, p^a·q^b | L (a, b ≥ 1), d = p^a·q^b, k = k(d)'),
 ('kpairs/p2/result.final.md', 'integers if a is integral'),
 ('below/report-referee-sac-2.md', 'so this row does not give (S1) at 26 (the row NP* does)'),
 ('below/report-referee-saa-2.md', 'of mine or of referees sab and sac'),
]
print('==== quotations: in the final text, and at the source')
for f, q in Q:
    print('in final text:', norm(q) in FIN)
    look(f, q, ctx=260)
print('\n==== look-ups')
look('kpairs/p2/result.final.md', '2.24·10', ctx=300)
look('kpairs/p2/result.final.md', '§2.1', ctx=120, maxhits=2)
look('kpairs/p2/result.final.md', '2.1.', ctx=200, maxhits=2)
look('kconst/two/result.md', 'q + r − 4', ctx=400, maxhits=3)
look('root/one/result.md', '0.607', ctx=500)
look('root/one/result.md', '0.5783', ctx=300)
look('root/one/result.md', '(u + 1)', ctx=300)
look('below/j/result.final.md', '0.0046355', ctx=200, maxhits=4)
look('below/j/result.final.md', '311082', ctx=200)
look('below/message-sa-last.txt', 'minutes', ctx=250, maxhits=6)
for f in ('below/report-referee-saa.md', 'below/report-referee-sab.md', 'below/report-referee-sac.md'):
    look(f, 'A8', ctx=260, maxhits=6)
look('below/report-referee-sab.md', '10⁻¹²', ctx=300, maxhits=4)
look('below/report-referee-sab.md', '10⁻¹³', ctx=300, maxhits=4)
look('below/report-referee-sab.md', '301', ctx=300, maxhits=4)
look('below/report-referee-sab-2.md', '301', ctx=200, maxhits=4)
