"""Plan for twenty-four elements: the pieces T, S, W, N' of the record (twelve pairs on Z_93555) and of the known
records for twenty and twenty-two elements (to hold this program against the numbers of plan22.md: 22880 + 544 + 8832 +
2178 and 87516 + 2048 + 33728 + 8206).  Exact (lib24.py).
usage: pieces24.py"""
import time
import lib24

CASES = [
    ('twenty (section 36)', 2835, [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598]),
    ('twenty-two (section 38)', 93555, [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]),
    ('twenty-four (the brief)', 93555, [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602]),
]
for name, n, P in CASES:
    t0 = time.time()
    res, parts = lib24.pieces(P, n, label=name + ': ')
    if len(parts) == 3 and len(parts[1]) == 1 and len(parts[2]) == 1:
        lib24.large_class(P, n, parts, res['j0'])
    print('   %d s' % (time.time() - t0), flush=True)
