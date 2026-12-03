# fin_look.py -- three look-ups for the last replacements
import re
B = '/home/agent3/lean/lift-check/even/below/'
t = open(B + 't200/result.final.md').read().replace('\n', ' ')
for stem in ('inputs200.out', 'inputs200.py', '`*.out`'):
    print(stem, t.count(stem))
i = t.find('inputs200.py'); print(t[i - 60: i + 160])
s = open('revise_l2b.py').read()
print('calls of q( in revise_l2b.py:', len(re.findall(r"(?<![A-Za-z_])q\('", s)), '; def:', s.count('def q('))
n = open(B + 'n1/result.final.md').read().replace('\n', ' ')
print('N transfer phrase:', n.count('the transfer of Lemma J (ii) and Lemma J′ of `kpairs/p2`'))
l1 = open(B + 'l1/result.final.md').read().replace('\n', ' ')
print('L1 classical:', l1.count('one classical fact that is taken and not proved: a power series may be differentiated term by term inside its interval of convergence'))
for name in ('ba', 'bb', 'bc'):
    r = open(B + 'report-referee-l2%s-2.md' % name).read().replace('\n', ' ')
    print(name, [r.count(x) for x in ('as if it were the author\'s', 'holds line by line', '280 border rows a size', '0.212804', '8991')])
