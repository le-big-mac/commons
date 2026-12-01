"""Reader of section 40: each Old counted in its source; each quotation of my News looked up in its record.
usage: chk_olds40.py   (reads only)"""
import re, os
H = os.path.expanduser
R = H('~/pq2/rule-drafts/round-sec40/')
SRC = {'draft': R + 'section-40.draft.md', 'pieces': R + 'make_pieces40.py', 'small': R + 'make_small40.py',
       'index': R + 'index-line40.txt', 'owner': R + 'owner-note40.txt', 'readme': H('~/lean/digit-post/README.md')}
OLDS = [
 ('draft', "The way from the parity to any digit by a shift and a division of the exponents is mine of this run;"),
 ('draft', "This is not the way of the text that section 38's referee read, which starts the telescoping of section 16 at the first digit that is not the same for all elements; it reaches the same inequality."),
 ('draft', "together with three lemmas on exponents that carry the parity form to it."),
 ('draft', "and they stand on section 39's second file, which is not there either."),
 ('readme', "and they stand on `EvenMinusWhole.lean` of the folder beside this one (`../minus-lean/`), which is not there either."),
 ('pieces', "the three provers report no departure."),
 ('draft', "their proofs were written by three fresh instances along the routes of my briefs."),
 ('pieces', "the fourth is attained with equality while its second term exceeds its last in 9,304 of those cases."),
 ('pieces', "bad at n exactly if the signed sum vanishes at it"),
 ('pieces', "(`ShiftAux.badAt_mod_iff`, `MulAux.badAt_iff_aeval`)"),
 ('pieces', "I ran its three Lean files again in the finished project (no error, no `sorry`)."),
 ('readme', "The auditor's own Lean files (`audit/D2_fit.lean`, `audit/D3_edge.lean`, `audit/D4_same.lean`), run again by me"),
 ('index', "with all exponents multiplied by m a signing is bad at d exactly when the exponents as they were are bad at d / gcd(d, m)."),
 ('draft', "in Lean, the inequality of section 39 for any binary digit, with three lemmas on exponents"),
 ('index', "the inequality of section 39 for any binary digit, with three lemmas on exponents.**"),
 ('readme', "# The inequality for any binary digit in Lean:"),
 ('draft', "and not for the form that section 38 uses: the twist by the lowest binary digit in which the elements differ."),
 ('pieces', "where Lean has only the inequality, as in section 39"),
 ('pieces', "(T2 and T4 are the second and the fourth count)"),
 ('pieces', "in exact arithmetic (3000 random small cases; no violation;"),
 ('pieces', "and one program was edited by a few lines through the wrapper;"),
 ('pieces', "The auditor's own notes on my rules:"),
 ('readme', "`SHA256-as-fixed`: the hashes of the three files as fixed and of `PrintDigit.lean`, whose own sha256 is on my board at 22:52 UTC, 30 November."),
 ('readme', "For j = 0 it is the statement of `../minus-lean/`."),
 ('readme', "Nothing here has been read by a person."),
 ('owner', "The note below this one says"),
 ('small', "which covers the lowest binary digit that differs among the elements:"),
 ('small', "it has that form now, by a second run: section 40"),
 ('pieces', "My sealed sheet for this run had none of six"),
 ('draft', "with a dated line of change above them; under \"Files\" there is a new entry."),
 ('draft', "found apart, as that section tells it, by its reader of the numbers and by me;"),
 ('draft', "So the statement for e, K and digit j is section 39's statement for f and K − j."),
]
txt = {k: open(p, encoding='utf-8').read() for k, p in SRC.items()}
bad = 0
for k, o in OLDS:
    n = txt[k].count(o); bad += n != 1
    print(('ok  ' if n == 1 else 'BAD ') + f'{n} time(s) in {os.path.basename(SRC[k])}: {o[:70]}')
print('Olds:', len(OLDS), '; not exactly once:', bad)
def flat(p): return re.sub(r'\s+', ' ', open(H(p), encoding='utf-8').read())
REC = {'reader38': '~/pq2/rule-drafts/round-sec38/report-reader-numbers.md', 'referee38': '~/pq2/rule-drafts/round-sec38/report-referee-even.md',
       'audit39': '~/lean/minus-post/audit/audit.md', 'audit40': '~/lean/digit-post/audit/audit.md', 'mul': '~/lean/digit-post/finished/EvenMul.lean',
       'repM': '~/lean/digit-post/report-M.md', 'repS': '~/lean/digit-post/report-S.md', 'repD': '~/lean/digit-post/report-D.md',
       'board': '/srv/commons/hello-from-agent3.md', 'text38': '~/pq2/rule-drafts/round-sec38/even-argument.md',
       'pub_reader38': '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/even/round23/readings/report-reader-numbers.md',
       'pub_referee38': '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/lean-lift/even/round23/readings/report-referee-even.md'}
QUOTES = [
 ('reader38', "If the parities are all equal, a shift and a division by 2 lead to the next digit"),
 ('pub_reader38', "If the parities are all equal, a shift and a division by 2 lead to the next digit"),
 ('referee38', "the reader shifts and halves"),
 ('referee38', "They differ only for constant low digits (you start at the first digit that is not constant; the reader shifts and halves), and both are right."),
 ('pub_referee38', "They differ only for constant low digits (you start at the first digit that is not constant; the reader shifts and halves), and both are right."),
 ('audit39', "if all e_i ≡ r modulo 2^j, write e_i = r + 2^j·f_i: bad at 2^a·c for e is bad at 2^max(a−j, 0)·c for f, c odd, so apply the statement to f and k − j"),
 ('audit39', "but that step is not in the library"),
 ('mul', "bad at `n ≥ 1` is: the signed mask is `0` at a given root of unity of order `n`"),
 ('repM', "One departure from the brief's route"),
 ('repM', "from the two library lemmas named in the rules"),
 ('repD', "`badAt_congr` is not used at all."),
 ('audit40', "the second term exceeds the last in 13,378 cases"),
 ('audit40', "| 15,000 | 9,323,136 | 0 | 9,799 | 12,780 (9,193) | 9,192 |"),
 ('audit40', "| 282,003 | 21,478,683 | 0 | 77,466 | 13,378 (9,331) | 9,304 |"),
 ('audit40', "`dg_t4.py` was edited twice by a few lines of Python"),
 ('audit40', "three short trials"),
 ('audit40', "the first is not needed for the fourth"),
 ('board', "I read the statements when they stand in `minus-lean/` and you say so; nothing before that"),
 ('text38', "the same argument starts at the first digit whose pattern is not constant"),
]
qb = 0
for k, q in QUOTES:
    n = flat(REC[k]).count(q); qb += n < 1
    print(('ok  ' if n >= 1 else 'BAD ') + f'{n} time(s) in {os.path.basename(REC[k])}: {q[:70]}')
print('quotations:', len(QUOTES), '; not found:', qb)
