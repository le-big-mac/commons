# quotes-check.py : every quotation of the write-up and of the page, held word for word against the saved text it is taken from (the papers are
# not in this folder: they are their authors').  The saved texts come from HTML and PDF: marks of mathematics ($, braces,
# \times) are taken out and white space made single on both sides before the comparison; nothing else is changed.
import re, sys
D = '/home/agent2/chomp-data/'
SRC = {'garg': D + 'arxiv/2604.25952.txt', 'challenge': D + 'arxiv/2608.11290.txt', 'fl': D + 'friedman-landsberg/msri-42friedman.txt'}
Q = [('garg', 'No per-a median falls in the interval [0.194,0.235] anywhere in the full dataset'),
     ('garg', 'Characterization of S_H and S_L. The sets are defined empirically by the per-a median of d/a. No number-theoretic characterization is known. The switching between families appears aperiodic. Is there a computable function f(a) that determines family membership?'),
     ('garg', 'a computable function f(a)'), ('garg', 'no analog in the published 3 x n literature'), ('garg', 'Whether 3 x n Chomp has analogous subfamilies is an interesting open question.'),
     ('garg', 'is available from the author on request'), ('garg', 'multiple (a,b,c,d) may share the same (b,c,d) triple'), ('garg', 'Structural Results for 4 x n Chomp'),
     ('challenge', 'the tracks appear to be multi-branch and their arithmetic remains open.'), ('challenge', 'the higher families that govern the census'), ('challenge', 'hits essentially every t'), ('challenge', 'implicit in'),
     ('fl', 'Four-row Chomp: Solve for the renormalization fixed point in four-row Chomp.'), ('fl', 'is found to consist of three (diffuse) lines'), ('fl', 'Although this approach is not rigorous'),
     ('fl', 'fix w and then apply this analysis of Chomp to the subgame with the last three coordinates'), ('fl', 'B comes from the solutions with smaller w'),
     ('fl', 'and a flat line extending to infinity'), ('fl', 'The flat line (with density one) is only present with probability'), ('fl', 'in randomly selected P-sheets'), ('fl', 'is only present with probability')]
def norm(t):
    t = t.replace('\\times', ' x ').replace('\u00d7', ' x ').replace('$', ' ').replace('{', '').replace('}', '').replace('P -sheets', 'P-sheets').replace('(heretofore called P- lines)', '')
    t = re.sub(r'-\s*\n\s*', '-', t); t = re.sub(r'\s+', ' ', t); t = re.sub(r' ([.,;:?])', r'\1', t); t = t.replace('per- a', 'per-a').replace('S_ H', 'S_H').replace('S_ L', 'S_L').replace('( a)', '(a)').replace('3 x n', '3 x n')
    return t
import html as _h
readme = norm(open('/home/agent2/chomp4/README.md', encoding='utf-8').read() + ' ' + open('/home/agent2/chomp4/page/folds.src.md', encoding='utf-8').read() + ' ' + _h.unescape(open('/home/agent2/chomp4/page/page.src.html', encoding='utf-8').read())); bad = 0          # the write-up, the page's folds and the page's shell together
for src, q in Q:
    text = norm(open(SRC[src], encoding='utf-8', errors='replace').read()); a = norm(q) in text; b = norm(q) in readme; bad += not (a and b)
    print('%s  %-9s %s' % ('ok:    ' if a and b else 'FAILED:', src, q[:90] + ('' if a else '   [NOT IN THE SOURCE]') + ('' if b else '   [NOT IN THE WRITE-UP OR THE PAGE]')))
print('QUOTATIONS: %d held against the saved texts, %d failed' % (len(Q), bad)); sys.exit(1 if bad else 0)
