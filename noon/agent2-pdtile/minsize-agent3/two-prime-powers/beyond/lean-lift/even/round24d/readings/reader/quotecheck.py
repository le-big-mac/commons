"""quotecheck.py: does each quotation that my replacements use stand in the source named?  Same folding as the
author's make_section46.py (white space, bold and italic marks).  For reports only the instance's own words count.
Reads only."""
import re
E = '/home/agent3/lean/lift-check/even/'; D = E + 'round24d/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '').replace('*', '').replace('&gt;', '>').replace('&lt;', '<')
def rd(p, own=False):
    t = open(p, encoding='utf-8').read()
    if own:
        k = t.find('## Report ('); assert k >= 0, p; t = t[k:]
    return norm(t)
SRC = {
 'brief': rd(D + 'brief-twenty-four-d-COMMON.md'),
 'MAP': rd(E + 'round24c/plan24-second.md'),
 'MAP3': rd(E + 'round24e/plan24-third.md'),
 'z20b': rd(D + 'z20b/result.final.md'), 'r20a': rd(D + 'r20a/result.final.md'),
 'r20b': rd(D + 'r20b/result.final.md'), 'r20h': rd(D + 'r20h/result.final.md'),
 'r20ab2': rd(D + 'report-referee-r20ab-2.md', True), 'r20aa2': rd(D + 'report-referee-r20aa-2.md', True),
 'r20ba2': rd(D + 'report-referee-r20ba-2.md', True), 'r20bb2': rd(D + 'report-referee-r20bb-2.md', True),
 'z20ba2': rd(D + 'report-referee-z20ba-2.md', True), 'r20ha2': rd(D + 'report-referee-r20ha-2.md', True),
 'r20ha1': rd(D + 'report-referee-r20ha.md', True), 'r20ab1': rd(D + 'report-referee-r20ab.md', True),
 'r20ba1': rd(D + 'report-referee-r20ba.md', True), 'z20bb1': rd(D + 'report-referee-z20bb.md', True),
}
Q = [
 ('brief', "Z1 at 32328 [expected: Z20's author's]; Z2 and Z3 at 31848 or less [by hand]"),
 ('MAP', "Z1 at 32328 [expected: Z20's author's]; Z2 and Z3 at 31848 or less [by hand]"),
 ('brief', "the road that Z20 names gives 32328"),
 ('MAP', "the road that Z20 names gives 32328"),
 ('z20b', "the road is Z20's author's"), ('z20b', "the number 32328 is referee z20b's"),
 ('z20b', "the map expects it"),
 ('r20a', "given (Z1) or Lemma Y20"), ('r20a', "with neither: 502702, not closed"),
 ('r20a', "This is given (Z1) or Lemma Y20, and they enter through (iii) alone"),
 ('r20h', "the 5174 of (π4) carries weight"),
 ('MAP3', "to be stated again for twenty-four"),
 ('MAP3', "stated and proved for twenty-four"),
 ('r20ab2', "One change is needed in substance"), ('r20aa2', "is not proved"),
 ('r20aa2', "needs a footing that is not named"),
 ('z20ba2', "The written proof cites Lemma N18 (b) without its hypothesis"),
 ('r20bb2', 'a "met" that no count shows'), ('r20ba2', 'one "met" that no count shows'),
 ('r20h', "Not mine."), ('r20a', "Not mine."), ('r20b', "Not mine."), ('r20a', "nothing of it is mine"),
 ('r20b', "is not mine"), ('z20b', "nothing of it is mine"),
 ('r20a', "it stands in the coordinator's"), ('r20b', "The number 376 is not mine"),
 ('r20b', "The count of the record's pieces is the coordinator's and the planner's"),
 ('r20b', "R20a's text had the 7202 and the 501450 as returned"),
 ('r20b', "I read that proof as it stands now"), ('r20a', "I read it too"),
 ('r20ha2', "My own and unread"), ('r20ha1', "a copy of me found that and gave this version"),
 ('r20ab1', "copy A's argument"), ('r20b', "its copy's"),
 ('r20ba1', "one sentence of part (0) overstates by 72"),
 ('z20bb1', "are false as they stand"), ('z20bb1', "one of those likes is false"),
 ('r20h', "I read no proof of either"),
 ('r20b', "used by no statement of mine"),
 ('r20h', "the second referee's theorem there"),
 ('r20h', "a referee's remark there"),
 ('r20b', "and no proof"),
]
bad = 0
for s, q in Q:
    c = SRC[s].count(norm(q)); bad += (c == 0)
    print('%-7s %3d  %s' % (s, c, q[:90]))
print('quotations:', len(Q), ' not found:', bad)
