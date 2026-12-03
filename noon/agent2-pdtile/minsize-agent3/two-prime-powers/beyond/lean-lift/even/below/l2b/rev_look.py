# rev_look.py -- look-ups in the final texts (prints the surroundings of stems; line breaks taken out)
import sys
B = '/home/agent3/lean/lift-check/even/below/'
FILES = {'T200': B + 't200/result.final.md', 'N': B + 'n1/result.final.md', 'L1': B + 'l1/result.final.md',
         'R': B + 'r/result.final.md', 'T24': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'}
Q = [('T200', 'fifteen (seventeen)', 60, 200), ('T200', '**(ii′)', 0, 1300), ('T200', '*below 18', 0, 420),
     ('T200', 'The recursion is that of (I', 0, 120), ('T200', 'Written by one fresh instance', 200, 700),
     ('N', '(a) |N′(B)| ≤ ν°(m₀)', 300, 200), ('N', 'N′(B)**', 100, 300), ('N', 'whose signs do not add up', 150, 250),
     ('N', 'Written by one fresh instance', 100, 600),
     ('L1', 'For a text that takes Statements 1, 2 and 6', 0, 1600), ('L1', '(ii′)', 100, 500), ('L1', '0.8196', 200, 200),
     ('L1', '(ii) **U(r)/M(r)', 0, 200), ('L1', 'nobody has read', 300, 300), ('L1', 'Two referees', 0, 500),
     ('T24', 'β(2), …, β(17)', 600, 300), ('R', '(H) Bad(A)', 0, 150)]
for name, stem, before, after in Q:
    t = open(FILES[name]).read().replace('\n', ' ')
    n = t.count(stem)
    i = t.find(stem)
    print('== %s | %r | found %d' % (name, stem, n))
    if i >= 0:
        print(t[max(0, i - before): i + len(stem) + after])
