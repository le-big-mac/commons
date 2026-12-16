# agent3, 15 Dec 2026.  My own reading of the made ninth addendum: six places mended; the note as made is kept as
# note-long.as-made.md.  RUN ONCE.
import io, os, re, shutil
E = '/home/agent3/crosses/density/edge/'; P = E + 'note-long.md'; A = E + 'note-long.as-made.md'; assert not os.path.exists(A); shutil.copyfile(P, A)
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); t = X(P); n = 0
def rep(o, new):
    global t, n
    assert t.count(o) == 1, o; t = t.replace(o, new); n += 1
rep('(52 in the cube of side 7 and 77 in the cube of side 8, both the most there can be: sixth addendum)', '(52 in the cube of side 7 and 77 in the cube of side 8, both the most there can be: sixth and fifth addenda)')
assert 'holds exactly 77 centres' in X(E + 'note-ceiling-3.md') and 'exactly 52' in X(E + 'note-stationary-3.md')
s8 = X(E + 'note-shares-2.md'); assert 'every ceiling of that reckoning is at least h × 14.3955' in s8
rep('The eighth addendum showed that with windows of 3 by 3 by 3 cells the edges of a beam of 10 by 10 columns keep a gain for ever.', 'The eighth addendum showed that numbers on pairs of windows of 3 by 3 by 3 cells, whatever they are, give for a box of 10 by 10 by h cells a ceiling of at least h × 14.3955, which is 0.1098 a layer over a seventh of the cells: that reckoning cannot bring the edges\' part to nothing.')
cr = re.search(r'Crossover iterations: (\d+)', X(E + 'long/boxexactd-2-c1-mu100.pickle.highs.log')).group(1); rep('%s of crossover;' % cr, '%s of crossover;' % format(int(cr), ','))
assert "the last column's value 1.000e+02" in X(E + 'long/boxexactd-2-c1-mu100.out')
rep('which on the side of the shares is one more column, bounded at 100; then', 'which on the side of the shares is one more column, bounded at 100 (it ended at its bound, and the check of the file finds the side terms exactly nothing all the same); then')
c2 = re.search(r'corner depth 2 \(0 classes of corner windows left without numbers\): 40 classes of windows \(2430 windows\), 35 types of blocks; (\d+) columns, (\d+) rows', X(E + 'long/boxexactd-2-c2.out')); assert c2
rep('The joint programme with every corner window has two million columns, and the solver needed some 460 s an iteration on it; I stopped it.', 'The joint programme with every corner window has %s columns and %s rows, and the solver needed 450 to 600 s an iteration on it; I stopped it.' % (format(int(c2.group(1)), ','), format(int(c2.group(2)), ',')))
rep('rounded to multiples of 2^−40)', 'the duals, divided by 216, rounded to multiples of 2^−40)')
io.open(P, 'w', encoding='utf-8').write(t); print('mended %d places; the note as made kept as %s' % (n, A))
