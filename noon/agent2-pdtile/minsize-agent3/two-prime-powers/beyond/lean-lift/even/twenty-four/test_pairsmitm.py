"""agent3, 1 December 2026.  pairsmitm.py against counts that are known exactly."""
import time
from pairsmitm import Setup
CASES = [(2835, [7, 697, 1060, 1504, 1540, 1878, 1954, 2101, 2228, 2371], 219190, "twenty: section 36's box"),
         (93555, [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047], 836930, "twenty-two: the record"),
         (8505, [x % 8505 for x in [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]], 836928, "twenty-two: the record modulo 8505"),
         (2835, [479, 617, 625, 625, 881, 1232, 1395, 1395, 1826, 2063, 2243, 2804], 3204966, "twenty-four: the old record"),
         (8505, [195, 234, 660, 2163, 2745, 3057, 3301, 4527, 6294, 6311, 7338, 7377], 3205812, "twenty-four: the second wave's best"),
         (93555, [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602], 3205822, "twenty-four: with the prime 11")]
for N, B, want, name in CASES:
    t0 = time.time(); S = Setup(N, len(B)); t1 = time.time(); c, first = S.count(B, by_divisor=True); t2 = time.time()
    for _ in range(20): S.count(B)
    t3 = time.time()
    print('%-40s Z_%d: %d  (known %d: %s)  setup %.1f s, one count %.4f s; first passing at: %s' % (name, N, c, want, 'EQUAL' if c == want else 'DIFFERENT', t1 - t0, (t3 - t2) / 20, ', '.join('%d: %d' % kv for kv in sorted(first.items()))))
