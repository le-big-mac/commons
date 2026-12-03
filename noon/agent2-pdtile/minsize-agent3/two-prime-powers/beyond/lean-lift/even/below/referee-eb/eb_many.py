import sys
E = '/home/agent3/lean/lift-check/even/'
files = [('R', 'below/r/result.final.md'), ('T200', 'below/t200/result.final.md'), ('N', 'below/n1/result.final.md'), ('L1', 'below/l1/result.final.md'),
         ('T24', 'round24e/t24/result.final.md'), ('T26', 'below/t26/result.final.md'), ('R3', 'root/three/result.md'),
         ('L2a-ret', 'below/l2a/result.as-returned.md'), ('L2a-rev', 'below/l2a/result.md'), ('L2b-ret', 'below/l2b/result.as-returned.md'), ('L2b-rev', 'below/l2b/result.md'),
         ('brief-root', 'root/brief-root.md'), ('E', 'below/e/result.as-returned.md')]
T = {k: open(E + p, encoding='utf-8').read().replace('\n', ' ') for k, p in files}
for w in sys.argv[1:]:
    print(repr(w), ' '.join('%s:%d' % (k, T[k].count(w)) for k, _ in files))
