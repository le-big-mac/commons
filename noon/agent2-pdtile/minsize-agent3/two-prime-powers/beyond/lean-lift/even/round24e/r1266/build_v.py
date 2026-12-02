"""R1266: variants of the row's best multiset known (twelve pairs on Z_8505) with a second level of 5, of 7, and with 11.
Writes files of named multisets of pairs for t_s.py (mode file).  The residues modulo 8505 = 3^5*5*7 are kept; a variant
gives second digits modulo 25 (t: x = (x mod 5) + 5 t modulo 25), modulo 49 (likewise), or residues modulo 11."""
import itertools
BEST = [489, 2919, 4866, 8025, 6075, 8262, 5833, 6823, 7543, 4673, 7778, 8048]      # X (six pairs), Y, Z
def crt2(x, m, r, q):
    return (x + m * (((r - x) * pow(m, -1, q)) % q)) % (m * q)
def with25(P, t):      # modulus 8505 -> 42525
    return [crt2(x, 8505 // 5, (x % 5) + 5 * tt, 25) for x, tt in zip(P, t)]
def with49(P, t, m=8505):      # modulus m -> 7 m
    return [crt2(x, m // 7, (x % 7) + 7 * tt, 49) for x, tt in zip(P, t)]
def with11(P, r, m):
    return [crt2(x, m, rr, 11) for x, rr in zip(P, r)]
out25 = []
# the class of twelve at 5 is Y u Z (positions 6..11); one full group (4,2,2,2,2) at 25, the pairs of X with t = 0
for name, t in (("second level of 5: Y u Z (4,2,2,2,2) at 25, the class of four in Y", [0] * 6 + [0, 0, 1, 2, 3, 4]),
                ("second level of 5: Y u Z (4,2,2,2,2) at 25, the class of four one pair of Y and one of Z", [0] * 6 + [0, 1, 2, 0, 3, 4]),
                ("second level of 5: Y u Z (4,2,2,2,2) at 25, and the two fours of X at 5 parted at 25", [0, 1, 0, 0, 1, 0] + [0, 1, 2, 0, 3, 4]),
                ("second level of 5: Y u Z (4,4,2,2) at 25 (not full)", [0] * 6 + [0, 0, 1, 1, 2, 3]),
                ("second level of 5: Y u Z whole, X's fours parted at 25", [0, 1, 0, 0, 1, 0] + [0] * 6)):
    out25.append((name, with25(BEST, t)))
open('named42525.txt', 'w').write("# variants on Z_42525 = 3^5*25*7\n" + "".join("%s | %s\n" % (nm, ", ".join(map(str, P))) for nm, P in out25))
out49 = []
for name, t in (("second level of 7: all second digits 0 (the multiset itself on Z_59535)", [0] * 12),
                ("second level of 7: second digits 0..6 in turn", [i % 7 for i in range(12)]),
                ("second level of 7: the classes of four at 7 parted", [0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 0, 1])):
    out49.append((name, with49(BEST, t)))
open('named59535.txt', 'w').write("# variants on Z_59535 = 3^5*5*49\n" + "".join("%s | %s\n" % (nm, ", ".join(map(str, P))) for nm, P in out49))
# 25 and 11: (4, 2^10) at 11: two pairs in one class modulo 11, the others apart
base = with25(BEST, [0] * 6 + [0, 1, 2, 0, 3, 4])
out11 = []
for name, r in (("second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = two pairs of X in one class modulo 5", [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
                ("second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = a pair of Y and a pair of Z", [1, 2, 3, 4, 5, 6, 0, 7, 8, 0, 9, 10]),
                ("second level of 5 as above, and (4,2^10) at 11: the class of four at 11 = a pair of X and a pair of Y", [0, 2, 3, 4, 5, 6, 0, 7, 8, 1, 9, 10])):
    out11.append((name, with11(base, r, 42525)))
open('named467775.txt', 'w').write("# variants on Z_467775 = 3^5*25*7*11\n" + "".join("%s | %s\n" % (nm, ", ".join(map(str, P))) for nm, P in out11))
for f in ('named42525.txt', 'named59535.txt', 'named467775.txt'): print(open(f).read())
