"""Referee: my two lifted multisets (Z_42525, Z_467775) counted by the AUTHOR's second counter (a copy of recount22.count
with lib20.py, in authcopy/): another arithmetic than cnt.py."""
import sys
sys.path.insert(0, 'authcopy')
import author_recount22 as ar
cases = [(42525, [2826, 2826, 3129, 3129, 13055, 13055, 19254, 19254, 22878, 22878, 28850, 28850, 35127, 35127, 39276, 39276, 40135, 40135, 40540, 40540, 40945, 40945], 834300),
         (467775, [61779, 61779, 156425, 156425, 173229, 173229, 211045, 211045, 235503, 235503, 310730, 310730, 338215, 338215, 417852, 417852, 428076, 428076, 464526, 464526, 465385, 465385], 834302)]
for n, B, want in cases:
    c, byd = ar.count(B, n)
    print('Z_%d: the author\'s counter has %d bad signings (mine %d: %s); by the least divisor %s' % (n, c, want, 'EQUAL' if c == want else 'DIFFERENT', byd), flush=True)
