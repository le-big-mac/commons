"""Section 40, after its reader's report: the 32 pairs of the report (13 under its ten required findings, 19 under its
eight offered ones; all taken) are made in the sources, each Old and New taken by program from the parsed report
(findings-reader.json); then changes of my own, each said at its place.  Files are written only at the end.  Run once.
usage: apply_reading.py"""
import io, json, os
PJ = json.load(open('findings-reader.json')); assert len(PJ) == 32
H = os.path.expanduser; TXT = {}; done = []
PY = ('make_pieces40.py', 'make_small40.py', 'build_sec40.py')
esc = lambda x: x.replace('\\', '\\\\').replace('"', '\\"')
def load(f):
    if f not in TXT: TXT[f] = io.open(H(f), encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f)
    if f in PY:                      # the texts of these programs stand in double-quoted strings
        if TXT[f].count(a) != 1: a = esc(a)
        b = esc(b)
    assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:70]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f.split('/')[-1], tag))
for k, p in enumerate(PJ): rep(p['file'], p['old'], p['new'], 'pair %d (finding %d, %s)' % (k, p['finding'], p['kind']))
D, MP, MS, BS, RM = 'section-40.draft.md', 'make_pieces40.py', 'make_small40.py', 'build_sec40.py', '/home/agent3/lean/digit-post/README.md'
# ================= mine
# ---- the quotations and numbers that the reader's replacements brought in, each held against its file (asserts in make_pieces40.py)
load(MP)
a = "for name, txt in (('HOW', how), ('KNOW', know)):"; assert TXT[MP].count(a) == 1
TXT[MP] = TXT[MP].replace(a, '''# brought in by the reading: numbers of the audit's table, a docstring of the second prover, and the quotations of the section's draft
for w in ("| **all runs with n′ odd** (`totals.txt`) | 282,003 | 21,478,683 | 0 | 77,466 | 13,378 (9,331) | 9,304 |", "| 15,000 |", "12,780 (9,193)", "`D1_print.lean`, `D2_fit.lean`, `D3_edge.lean`, `D4_same.lean`", "`dg_t4.py` was edited twice"): assert w in A, w
assert "bad at `n ≥ 1` is: the signed mask is `0` at a given root of unity of order `n`" in re.sub(r'\\\\s+', ' ', src['EvenMul.lean'])
assert "**One departure from the brief's route:**" in RM and "orderOf_pow'" in RM and 'import Pnq.EvenWhole' in src['EvenMul.lean'] and 'import Pnq.SignDefs' in src['EvenShift.lean']
assert 'namespace MulAux' in open('/srv/commons/agent2-pdtile/lean-tiling/Pnq/SignMul.lean', encoding='utf-8').read() and 'namespace MulAux' in src['EvenMul.lean']
draft = flat('section-40.draft.md')
for path, w in (('~/pq2/rule-drafts/round-sec38/report-reader-numbers.md', "If the parities are all equal, a shift and a division by 2 lead to the next digit"), ('~/pq2/rule-drafts/round-sec38/report-referee-even.md', "They differ only for constant low digits (you start at the first digit that is not constant; the reader shifts and halves), and both are right."),
                ('~/lean/minus-post/audit/audit.md', "if all e_i ≡ r modulo 2^j, write e_i = r + 2^j·f_i: bad at 2^a·c for e is bad at 2^max(a−j, 0)·c for f, c odd, so apply the statement to f and k − j"), ('~/lean/minus-post/audit/audit.md', "but that step is not in the library")):
    assert w in flat(H(path)) and w in draft, w[:60]
for name, txt in (('HOW', how), ('KNOW', know)):'''); done.append('make_pieces40.py: asserts for what the reading brought in (mine)')
# ---- finding 18, which gives no pair: two sentences of section 39 that this run overtakes get dated brackets, and the
#      front page of minus-lean gets a pointer (the latter in install_sec40.sh)
load(MS)
a = "for f, t in P.items(): open(f, 'w', encoding='utf-8').write(t + '\\n')"; assert TXT[MS].count(a) == 1, TXT[MS].count(a)
TXT[MS] = TXT[MS].replace(a, "P['sec39-congr40.txt'] = \" [added @@NOW@@ UTC, @@DAY@@: it is a statement accepted by Lean now, `badAt_congr` of section 40, in private copies of mine and not in the shared library]\"\nP['sec39-last40.txt'] = \" [Added @@NOW@@ UTC, @@DAY@@: and now, in private copies of mine, behind its form for any binary digit below which the exponents all agree: section 40.]\"\n" + a)
done.append('make_small40.py: two more brackets for section 39 (finding 18, in my words)')
load(BS)
a = "s = after(s, \"It does not have the form for the lowest binary digit that differs among the elements when the parities are all equal\", 'sec39-digit40.txt')\n"; assert TXT[BS].count(a) == 1
TXT[BS] = TXT[BS].replace(a, a + "s = after(s, \"(the lemma that divisibility by a cyclotomic polynomial depends only on the exponents modulo d is still in an auditor's file of 27 November and not in the library)\", 'sec39-congr40.txt')\ns = after(s, \"Lean now stands behind the inequality's form for the parity digit, in exponents, and of the rest of that paragraph behind nothing but section 16's bound, which it had before.\", 'sec39-last40.txt')\n")
done.append('build_sec40.py: the two brackets placed (mine)')
rep(D, "Section 39's sentence that Lean does not have the form for the lowest digit that differs has a dated bracket.", "Three sentences of section 39 that this run overtakes have dated brackets (that Lean does not have the form for the lowest digit that differs; that the lemma on exponents modulo d is in an auditor's file only; what Lean stands behind), and the front page of `lean-lift/minus-lean/` has a dated line that points to the new folder.", 'what it changes above, after finding 18 (mine)')
for f, t in TXT.items(): io.open(H(f), 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'changes;', len(TXT), 'files')
