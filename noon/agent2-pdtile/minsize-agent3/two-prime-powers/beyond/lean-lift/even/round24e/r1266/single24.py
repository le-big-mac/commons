"""R1266: the row's best structure with SINGLE elements: exact counts over all 2^24 signings (full24.analyse of the
first plan: exactn.Signings.bad_at for every divisor; exact; not mine).  usage: single24.py NAME
The multiset is the best one known (twelve pairs on Z_8505, lifted to Z_42525 = 3^5*25*7 with second digits of 5), with
the two elements of some pairs given DIFFERENT second digits modulo 25 or different residues modulo 7."""
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round24/plan')
import full24
BEST = [489, 2919, 4866, 8025, 6075, 8262, 5833, 6823, 7543, 4673, 7778, 8048]      # X (six pairs), Y, Z
def crt2(x, m, r, q): return (x + m * (((r - x) * pow(m, -1, q)) % q)) % (m * q)
def build(t25, r7=None):
    """t25: for each of the twelve pairs the two second digits modulo 25 of its two elements; r7: optional pairs of residues modulo 7"""
    out = []
    for i, x in enumerate(BEST):
        for w in (0, 1):
            y = crt2(x, 8505 // 5, (x % 5) + 5 * t25[i][w], 25)          # modulo 42525
            if r7 is not None and r7[i] is not None: y = crt2(y % (42525 // 7), 42525 // 7, r7[i][w], 7)
            out.append(y)
    return out
P = lambda a, b: (a, b)
VAR = {
 'pairs25': ([P(0, 0)] * 6 + [P(0, 0), P(1, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], None),
 'single25a': ([P(0, 0)] * 6 + [P(0, 1), P(1, 2), P(2, 3), P(3, 4), P(4, 0), P(0, 0)], None),
 'single25b': ([P(0, 0)] * 6 + [P(0, 1), P(0, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], None),
 'single25c': ([P(0, 1), P(0, 0), P(0, 0), P(0, 0), P(0, 0), P(0, 0)] + [P(0, 0), P(1, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], None),
 # residues modulo 7 of the pairs: X 6,0,1,3,6,2; Y 2,5,4; Z 4,1,5.  single7a: one element of the pair with 0 and one of the pair with 3 exchanged
 'single7a': ([P(0, 0)] * 6 + [P(0, 0), P(1, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], [None, P(0, 3), None, P(3, 0), None, None, None, None, None, None, None, None]),
 # single7b: one element of a pair of Y (2) and one of a pair of Z (1) exchanged
 'single7b': ([P(0, 0)] * 6 + [P(0, 0), P(1, 1), P(2, 2), P(0, 0), P(3, 3), P(4, 4)], [None] * 6 + [P(2, 1), None, None, None, P(1, 2), None]),
}
name = sys.argv[1]
B = build(*VAR[name])
res = full24.analyse(42525, B, label=name + ': ')
print("%s: outside F_0: %d; E %d, S' %d, III outside F_0 and N' %d, N' %d" % (name, res['total'] - res['F0'], res['T'], res['Sp'], res['W'], res['Np']))
