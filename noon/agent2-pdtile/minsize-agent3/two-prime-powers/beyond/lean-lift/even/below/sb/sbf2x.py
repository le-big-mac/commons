# Lemma 4 (c) in exact integers: F2(m) for every even m from 10 to MAXM, and that it is c_(m-9)/128.
# usage: sbf2x.py MAXM
import sys
from fractions import Fraction
from math import comb
from sblib import c
from sbfive import fill_two, F2TAB

MAXM = int(sys.argv[1])
fill_two(MAXM)
ok = 0
for m in range(10, MAXM + 1, 2):
    f2, arg = F2TAB[m]
    num = f2 * 2 ** m
    assert num.denominator == 1
    same = (f2 == c(m - 9) / 128)
    assert f2 * 2 ** m == 4 * comb(m - 9, (m - 10) // 2) or not same
    ok += same
    if m <= 14 or m % 10 == 0 or not same:
        print("m = %3d: 2^m F2(m) = %d at %s; equal to 2^m c_(m-9)/128: %s" % (m, num, arg, same))
print("even m from 10 to %d: %d sizes, F2(m) = c_(m-9)/128 at %d of them" % (MAXM, len(range(10, MAXM + 1, 2)), ok))
