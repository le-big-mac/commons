"""patch-rings-10.py [write] : after patch-rings-9.py the figures' program stopped, as it should: three of its checks still asked the paper
for "after a referee's fifteen reports".  They now ask for sixteen; and the paper's new words on 55 vertices are held against the print-outs
(the bound in the referee's sentence, the numbers of graphs, of matrices B_0 and of those that the trace identity excludes, the clause on
the two programs).  (Its own name was put into publish-crosses.py's list by hand in the command that ran it.)  (Two of its strings were changed afterwards with the paper's two phrases, here and in make-numbers.py alike.)  All patterns are asserted first; the file is written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; p = D + 'make-numbers.py'; s = open(p, encoding='utf-8').read()
old = "(tenth version, after a referee's fifteen reports)"; assert s.count(old) == 3, s.count(old)
s = s.replace(old, "(tenth version, after a referee's sixteen reports)")
a = "r16_ = open(D + 'paper/reader/paper-referee-sixteenth-report.md', encoding='utf-8').read()"; assert s.count(a) == 1
b = ("tx_ = lambda x_: '$' + '{:,}'.format(int(x_)).replace(',', '{,}') + '$'\n"
     "for s_ in ('\\\\emph{for no vertex-transitive graph $X$ of degree at least $4$ on fewer than $98$ vertices does $X\\\\cp P_h$ have a perfect code, for any $h\\\\ge3$.} The smallest sizes not decided are $98$ (degree $9$, three layers) and $102$ (degree $5$, three layers).',\n"
     "           'would have to go through %s graphs of five cycles of length $11$' % tx_(m55_.group(1)), 'this fails for $%s$ of the $%s$ matrices $B_0$ that can occur' % (m55_.group(4), m55_.group(2)), 'they account for %s of the graphs' % tx_(m55_.group(3)),\n"
     "           'The %s graphs that are left (with the value of' % tx_(m55_.group(8)), 'were put through the sieve (\\\\file{alike/rings2.py}), and none passes.', 'was run by two programs written independently from one description', 'on fewer than $98$ vertices (Remark~\\\\ref{R14}(i): without a census below $55$, with computations from $55$ on)',\n"
     "           'At a sixteenth look the referee was given four claims'): assert s_ in tex_, s_          # the paper's words on 55 vertices and the print-outs\n"
     "assert 'except possibly' not in tex_\n")
s = s.replace(a, b + a)
assert s.index("m55_ = re.fullmatch") < s.index("tx_ = lambda x_:"), 'the check stands before the figures it uses'
compile(s, 'make-numbers.py', 'exec'); print('make-numbers.py: patterns found; %d characters' % len(s))
if len(sys.argv) > 1 and sys.argv[1] == 'write': open(p, 'w', encoding='utf-8').write(s); print('written')
