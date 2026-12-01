"""The example in R. E. Griswold's note "When a Fabric Hangs Together (Or Doesn't)" (2004), and the note's lifting method tried from
EVERY thread of it.

The pattern is the note's own, read from the picture on its first page: the page drawn at 400 dots to the inch and the middle of each
of the 64 cells looked at (read-figure.py; the referee of this study read the same cells with a program of its own, from both copies
of the figure).  It has what the note's text says of it: six and two black cells by turns in its rows and in its columns, and lifting
column 1 takes rows 6 and 8 first, and in the end columns 1, 3, 5, 7 and rows 2, 4, 6, 8.

The method as the note tells it: first, "if there is a solid-colored row or column, it represents a thread that is not interlaced at
all and obviously the fabric doesn't hang together"; then "Start by putting the first column (warp thread) on the two lists. (Any
other thread could be used to start.)" ... "If all warp and weft threads have been lifted, the fabric hangs together. If not, the
lifted threads come off the rest and the fabric does not hang together."

(My first form of this program rebuilt a pattern from the note's counts alone, because I had read the note as text and its picture
was not in the text; the referee pointed out that the picture can be read from the PDF.  That form and its output are kept as
griswold-example.before-referee.py.txt and griswold-example.before-referee.out.)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import closure, hangs
m = n = 8
NOTE = ['#####.#.', '#.....#.', '#.#####.', '#.#.....', '#.#.####', '..#.#...', '###.#.##', '....#.#.']
M = [[1 if NOTE[r][c] == '#' else 0 for c in range(n)] for r in range(m)]
rows = [sum(M[r][c] << c for c in range(n)) for r in range(m)]
print('the pattern (# = warp over):')
for r in range(m): print('   ' + ''.join('#' if M[r][c] else '.' for c in range(n)) + '   %d black' % sum(M[r]))
print('   black in each column: ' + ' '.join(str(sum(M[r][c] for r in range(m))) for c in range(n)))
print('hangs together (lift AND press from one thread): %s' % hangs(rows, m, n))
print('a row or a column all of one colour (the note\'s first step): %s' % (any(sum(M[r]) in (0, n) for r in range(m)) or any(sum(M[r][c] for r in range(m)) in (0, m) for c in range(n))))
def name(lw, lf): return ' '.join(['c%d' % (c + 1) for c in range(n) if lw >> c & 1] + ['r%d' % (r + 1) for r in range(m) if lf >> r & 1])
wrong = 0
print('the note\'s method, started from each thread in turn:')
for kind, k in [('c', c) for c in range(n)] + [('r', r) for r in range(m)]:
    lw, lf = closure(rows, m, n, (1 << k) if kind == 'c' else 0, (1 << k) if kind == 'r' else 0, True)
    all_lifted = lw == (1 << n) - 1 and lf == (1 << m) - 1
    wrong += all_lifted
    print('   start %s%d: lifted %-48s -> the note\'s verdict: %s' % (kind, k + 1, name(lw, lf) if not all_lifted else 'every thread', 'HANGS TOGETHER (wrong)' if all_lifted else 'does not hang together (right)'))
print('%d of %d starting threads give the wrong verdict' % (wrong, m + n))
