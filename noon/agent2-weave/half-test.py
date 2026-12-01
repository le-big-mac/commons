"""Lifting alone, from one thread: on how many patterns does it give a wrong verdict from at least one starting thread?
For every pattern of 2 by 2, 3 by 3 and 4 by 4.  Two forms of the method:
  plain:  lift from one thread; "hangs together" if every thread comes up.
  with the note's first step: a pattern with a row or a column all of one colour is called apart before any lifting.
A wrong verdict can only be "hangs together" of a pattern that falls apart.  Also: the patterns that fall apart although no
row and no column is all of one colour (the difference between this count and the OEIS's A283624)."""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import closure, hangs
for n in (2, 3, 4):
    full = (1 << n) - 1
    total = apart = plain_wrong = step_wrong = no_solid_apart = no_solid = 0
    worst = 0
    for rows in itertools.product(range(1 << n), repeat=n):
        total += 1
        solid = any(r in (0, full) for r in rows) or any(all((r >> c) & 1 for r in rows) or not any((r >> c) & 1 for r in rows) for c in range(n))
        no_solid += (not solid)
        if hangs(rows, n, n): continue
        apart += 1
        k = 0
        for t in range(2 * n):
            lw, lf = closure(rows, n, n, (1 << t) if t < n else 0, (1 << (t - n)) if t >= n else 0, True)
            if lw == full and lf == full: k += 1
        plain_wrong += (k > 0); worst = max(worst, k)
        if not solid:
            no_solid_apart += 1
            step_wrong += (k > 0)
    print('%d by %d: %d patterns, %d fall apart; lifting alone is wrong from some thread on %d of them (from at most %d of the %d threads);'
          % (n, n, total, apart, plain_wrong, worst, 2 * n))
    print('        with no row or column of one colour: %d patterns, of which %d fall apart; on %d of those the lifting is wrong from some thread'
          % (no_solid, no_solid_apart, step_wrong))
