# misc_l1.py : small numbers quoted in the text: the factor (1/2)/c_r at 201 and 10001; 1.253314^2 against pi/2;
# where R3 has the stem "⌈r/2⌉"; the number of stems of grep_l1.py; the stamps of my first and last outputs.
import re, os, time
from fractions import Fraction as Fr
from math import comb
for r in (201, 10001):
    c = Fr(comb(r, r // 2), 2 ** r)
    print("(1/2)/c_r at r = %d: %.4f ; sqrt(pi r/8) = %.4f" % (r, float(Fr(1, 2) / c), (3.141592653589793 * r / 8) ** 0.5))
print("1.253314^2 = %s ; pi/2 = 1.5707963267..." % (Fr(1253314, 10 ** 6) ** 2).limit_denominator(10 ** 15).__float__())
print("1.253314^2 exactly = %s" % str(1253314 ** 2))
flat = re.sub(r"\s+", " ", open("/home/agent3/lean/lift-check/even/root/three/result.md").read())
for m in re.finditer("⌈r/2⌉", flat):
    print("R3 has ⌈r/2⌉ at: ...%s..." % flat[max(0, m.start() - 80):m.start() + 40])
src = open("grep_l1.py").read()
stems = re.search(r"stems = \[(.*?)\]\nfor", src, re.S).group(1)
print("number of stems in grep_l1.py:", len(re.findall(r'"[^"]+"', stems)))
names = [f for f in os.listdir(".") if f.endswith(".out") or f.endswith(".tsv")]
st = sorted((os.path.getmtime(f), f) for f in names)
print("first output:", time.strftime("%H:%M", time.gmtime(st[0][0])), st[0][1], "; last:", time.strftime("%H:%M", time.gmtime(st[-1][0])), st[-1][1])
print("2^(-32) = %.5e ; 2^(-2/3) = %.5f ; sqrt(201 pi) = %.4f ; 1 - 0.805629 = %.6f" % (2 ** -32, 2 ** (-2 / 3), (201 * 3.141592653589793) ** 0.5, 1 - 0.805629))
print("lambda(1/2) = 2(sqrt2 - 1) = %.6f ; sqrt(3 pi) = %.4f ; 2^(-1/3) = %.4f ; sqrt(0.5783) = %.4f" % (2 * (2 ** 0.5 - 1), (3 * 3.141592653589793) ** 0.5, 2 ** (-1 / 3), 0.5783 ** 0.5))
print("0.190110 - W = %.4e ; 201 times it = %.6f ; 10001 times it = %.6f" % (0.190110 - 0.190109115996666, 201 * (0.190110 - 0.190109115996666), 10001 * (0.190110 - 0.190109115996666)))
print("0.819633 + that = %.5f ; 0.785076 + that = %.5f" % (0.819633 + 201 * (0.190110 - 0.190109115996666), 0.785076 + 10001 * (0.190110 - 0.190109115996666)))
print("7.7 * 2^(-400/3) = %.3e ; 7.7*2^(-24) = %.4e" % (7.7 * 2 ** (-400 / 3), 7.7 * 2 ** -24))
