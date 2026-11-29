"""max_values.py: every fraction a/b printed in the outputs of role E3's members and of its referee's members, and
which of them (if any) exceed the old record 9876481/8388608.  Reads the .out files as text only."""
import re, sys
from fractions import Fraction as Fr
rec = Fr(9876481, 8388608)
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8', errors='replace').read()
    vals = set()
    for a, b in re.findall(r'(\d+)/(\d+)', t):
        if int(b) > 0:
            v = Fr(int(a), int(b))
            if Fr(1) < v < Fr(13, 10): vals.add(v)
    above = sorted(v for v in vals if v > rec)
    print('%-34s fractions in (1, 1.3): %3d  largest: %s = %.9f  above the record: %s' % (
        f, len(vals), max(vals) if vals else '-', float(max(vals)) if vals else 0, [str(v) for v in above]))
