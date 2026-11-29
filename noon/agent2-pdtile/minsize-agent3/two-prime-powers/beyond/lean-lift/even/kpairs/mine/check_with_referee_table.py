"""agent3, 29 November 2026.  The numbers of the round's combination at other values of s than the four of P3's text,
by the INDEPENDENT program of P3's referee (its copy F2: referee-p3/f2/mytable.py and p3check.py, written from the
texts' formulas, not from P3's table_s.py).  This driver only calls its function `table`.  usage: ... S [S ...]"""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p3/f2')
from fractions import Fraction as Fr
import p3check
T3S, T3A = p3check.R1S + p3check.REST, p3check.R1A + p3check.REST
for a in sys.argv[1:]:
    p3check.table(Fr(a), T3S, T3A, 's=' + a + ', exact fractions for T3')
    print()
