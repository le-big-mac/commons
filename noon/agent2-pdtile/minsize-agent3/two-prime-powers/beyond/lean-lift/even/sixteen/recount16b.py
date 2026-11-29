"""agent3, 29 November 2026.  The best sixteen-element multisets of the second round of runs, counted in full by
recount16.py (from the definition, integers) and by fourteen/count14.py (the counter of section 31; float64 products)."""
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
from recount16 import count
from count14 import count as count14
for name, B, n, want in (("the lift of the record to Z_945 (run A, placement 0)", [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908], 945, 15218),
                         ("run B's best on Z_945", [14, 39, 122, 226, 226, 267, 302, 405, 660, 675, 753, 833, 842, 860, 901, 901], 945, 15214)):
    c = count(B, n, detail=True); c2 = count14(B, n)
    print('%s: %s on Z_%d: %d bad signings of 65536 by recount16.py, %d by count14.py (the run has %d): %s' % (name, B, n, c, c2, want, 'EQUAL' if c == want == c2 else 'DIFFERENT'))
    print('   modulo 135:', sorted(b % 135 for b in B))
