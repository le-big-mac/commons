"""Second look: multisets of twenty-two elements counted from the definition with rf.py (all 4194304 signings, every divisor).
The record first (a check of the counter), then the best multisets of the second referee's three families (Remark 15)."""
import sys, time
import numpy as np
import rf
def count(B, n):
    tot = None; f0 = 0
    for d in rf.divisors(n):
        b = rf.bad_at(B, d)
        if d == 1:
            f0 = int(b.sum())
        tot = b if tot is None else (tot | b)
    return int(tot.sum()), f0
rec = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
cases = [
 ('the record, eleven pairs', [x for x in rec for _ in (0, 1)], 93555),
 ('Remark 15, the class with 8468 tripled, best of 25', [5, 5, 10, 10, 48, 258, 279, 291, 339, 420, 420, 423, 480, 480, 501, 522, 582, 666, 669, 912, 945, 945], 1215),
 ('Remark 15, the class with 8458 tripled, best of 49', [1, 1, 71, 71, 198, 198, 1329, 1329, 2784, 2784, 3510, 3510, 3816, 3816, 4680, 4680, 5214, 5214, 6552, 6552, 7404, 7404], 8505),
 ('Remark 15, the class with 8464 tripled, best of 81', [38, 38, 73, 73, 2466, 2466, 4065, 4065, 4389, 4389, 4557, 4557, 4713, 6012, 6012, 7041, 7041, 7143, 7506, 7506, 8067, 8067], 8505),
]
if __name__ == "__main__":
  for i in (sys.argv[1:] and [int(a) for a in sys.argv[1:]] or range(len(cases))):
      name, B, n = cases[i]
      t = time.time()
      j1, classes = rf.split3(B, n)
      c, f0 = count(B, n)
      print(name, '| Z_%d' % n, '| first split', tuple(len(k) for k in classes), '| bad signings', c, '; with sum 0', f0, '; outside', c - f0, '; seconds %.0f' % (time.time() - t), flush=True)
