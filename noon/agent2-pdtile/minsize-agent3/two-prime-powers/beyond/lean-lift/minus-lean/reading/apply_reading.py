"""Section 39, after its reader's report: every replacement of the report, required and offered, word for word
(findings-reader.json, by parse_findings39.py), and three things of my own that the report asks for without a
replacement or that it showed me.  Files are written only at the end.  Run once.  usage: apply_reading.py"""
import io, json, os
J = json.load(open('findings-reader.json')); TXT = {}; done = []
PATH = {'README.md': os.path.expanduser('~/lean/minus-post/README.md')}
def load(f):
    if f not in TXT: TXT[f] = io.open(PATH.get(f, f), encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
for i, p in enumerate(J):
    assert len(p['where']) == 1 and p['where'][0][1] == 1, (i, p['where'])
    new = p['new']
    if p['where'][0][0].endswith('.py'): new = new.replace('"', '\\"') if '"' in new and '\\"' not in new else new
    rep(p['where'][0][0], p['old'].replace('"', '\\"') if p['where'][0][0].endswith('.py') and p['old'] not in io.open(PATH.get(p['where'][0][0], p['where'][0][0]), encoding='utf-8').read() else p['old'], new, 'pair %d (finding %s, %s)' % (i, p['finding'], p['kind']))
# mine: the reader's note on the dated line of the page of statements
rep('build_sec39.py', "is accepted by Lean in private copies of mine (section 39);", "is accepted by Lean in private copies of mine and is not in the shared library (section 39);", 'the dated line of the page of statements (the reader\'s note without a replacement), mine')
# mine: the outputs of my two tests are made again and kept (the reader's finding 14 says that they were not among the records)
rep('make_pieces39.py', "and the outputs of my two tests are not among the records.", "and the outputs of my two tests were not among the records when the reader looked; I have run both again since, with the same result, and the outputs are there now (`test_minus.out`, `test_minus_whole.out`).", 'finding 14, one clause brought up to date, mine')
# the two new numbers of finding 8 are asserted against the audit
rep('make_pieces39.py', "assert 'On the wrong side of even odds: 0 of 5' in S", "assert 'On the wrong side of even odds: 0 of 5' in S\nassert 'in 45,320 families' in A and 'T2 > T4 in 3,492 families (2,926 of them among 3,000 families' in A\nfor f, w in (('test_minus.out', 'cases 20000; violations 0'), ('test_minus_whole.out', 'cases 4000; violations 0')): assert w in open(P + f).read(), f", 'asserts for the numbers that the reading brought in, mine')
for f, t in TXT.items(): io.open(PATH.get(f, f), 'w', encoding='utf-8').write(t)
print('\n'.join(done)); print(len(done), 'replacements in', len(TXT), 'files')
