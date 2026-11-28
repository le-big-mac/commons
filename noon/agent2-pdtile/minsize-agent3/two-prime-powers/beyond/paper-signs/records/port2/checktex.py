# Reads the numbers printed in sec-odd.tex and compares them with values computed from the definitions.
import re, sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
tex = open(sys.argv[1]).read()
def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i in range(n+1) if s[i]]
P = [p for p in primes_upto(500) if p != 2]
def a(u):
    r = 1
    for p in P:
        if p > 2*u+1: break
        r *= 1 + (2*u)//(p-1)
    return r
def W(U): return sum(Fr(a(u)-a(u-1), 4**u) for u in range(1, U+1))
def V(U): return sum((a(u)-a(u-1))*Fr(2*u+5, 2*4**u) for u in range(1, U+1))
def trunc(fr, digits):
    d = Decimal(fr.numerator)/Decimal(fr.denominator)
    s = format(d, 'f'); i = s.index('.')
    return s[:i+1+digits]
ok = True
def want(cond, what):
    global ok
    print(("ok   " if cond else "FAIL ") + what)
    ok = ok and cond
# the table
block = tex[tex.index(r"\begin{array}"):tex.index(r"\end{array}")]
rows = [r for r in block.split("\n") if re.match(r"^\d+ &", r)]
seen = {}
for r in rows:
    cells = [c.strip() for c in r.rstrip("\\ ").split("&")]
    for i in range(0, len(cells), 2):
        if cells[i]: seen[int(cells[i])] = int(cells[i+1])
want(sorted(seen) == list(range(41)), "table has u = 0..40 (%d entries)" % len(seen))
want(all(seen[u] == a(u) for u in seen), "every table entry equals the product formula")
want(all(seen[u] <= 2**((3*u)//2) for u in range(20)) and [u for u in range(20) if seen[u] == 2**((3*u)//2)] == [0, 1, 3],
     "a(u) <= 2^floor(3u/2) for u <= 19, equality exactly at 0, 1, 3")
# fractions in the text
def has(s): return s in tex
w19, w40, v19, v40 = W(19), W(40), V(19), V(40)
want(has(r"\frac{%d}{%d}=%s\ldots" % (w19.numerator, w19.denominator, trunc(w19, 7))), "W_19 fraction and decimal")
want(w40.denominator == 2**67 and has(r"\frac{%d}{2^{67}}=%s\ldots" % (w40.numerator, trunc(w40, 10))), "W_40 fraction and decimal")
want(has(r"\frac{%d}{%d}=%s\ldots" % (v19.numerator, v19.denominator, trunc(v19, 7))), "V_19 fraction and decimal")
want(v40.denominator == 2**68 and has(r"\frac{%d}{2^{68}}=%s\ldots" % (v40.numerator, trunc(v40, 10))), "V_40 fraction and decimal")
small = [W(U) for U in range(7)]
want(small == [0, Fr(1,4), Fr(1,2), Fr(21,32), Fr(91,128), Fr(385,512), Fr(209,256)], "W_0..W_6")
t19 = Fr(5, 2)*Fr(5, 7)**19
want(t19 == Fr(5**20, 2*7**19) and has(r"\frac{%d}{%d}" % (5**20, 2*7**19)) and trunc(t19, 7) == "0.0041831", "tail for W at 19")
want(w19 + t19 < Fr(84865, 100000) < Fr(1747, 2048) and trunc(Fr(1747, 2048), 5) == "0.85302", "W_19 + tail < 0.84865 < 1747/2048 = 0.85302...")
t40 = Fr(5, 2)*Fr(5, 7)**40
want(w40 > Fr(844473, 10**6) and t40 < Fr(36, 10**7) and w40 + t40 < Fr(844478, 10**6), "W_40 > 0.844473, tail < 3.6e-6, W < 0.844478")
want(Fr(84447, 10**5) < w40 and w40 + t40 < Fr(84448, 10**5), "0.84447 < W < 0.84448")
F = lambda u: (Fr(5*u, 2)+15)*Fr(5, 7)**u
want(F(19) == Fr(5**22, 2*7**19) and has(r"\frac{%d}{%d}" % (5**22, 2*7**19)) and trunc(F(19), 7) == "0.1045796", "F(19)")
want(v19 + F(19) < Fr(44941, 10**4) < 5, "V_19 + F(19) < 4.4941 < 5")
want(v40 > Fr(4389677, 10**6) and F(40) == 115*Fr(5, 7)**40 and F(40) < Fr(165, 10**6) and v40 + F(40) < Fr(4389843, 10**6), "V_40 > 4.389677, F(40) < 0.000165, V < 4.389843")
want(Fr(438967, 10**5) < v40 and v40 + F(40) < Fr(438985, 10**5), "4.38967 < V < 4.38985")
from math import comb
c = lambda m: Fr(comb(m, m//2), 2**m)
want([c(m) for m in (2,4,6,8,10,12)] == [Fr(1,2), Fr(3,8), Fr(5,16), Fr(35,128), Fr(63,256), Fr(231,1024)], "c_2..c_12")
want([c(m)+W((m-2)//2) for m in (2,4,6,8,10,12)] == [Fr(1,2), Fr(5,8), Fr(13,16), Fr(119,128), Fr(245,256), Fr(1001,1024)], "the six sums")
want([1-c(m)-W((m-2)//2) for m in (2,4,6,8,10,12)] == [Fr(1,2), Fr(3,8), Fr(3,16), Fr(9,128), Fr(11,256), Fr(23,1024)], "the six shares")
want(c(14) == Fr(429, 2048) == Fr(3432, 16384) and c(14)+W(6) == Fr(2101, 2048), "c_14 and c_14 + W_6")
want(Fr(429, 2048) - Fr(1, 16) == Fr(301, 2048) and 1 + Fr(1,16) - Fr(429, 2048) == Fr(1747, 2048), "301/2048, 1747/2048")
want(Fr(1747, 2048) - (w40+t40) > Fr(85, 10**4) and 1-(w40+t40) > Fr(155, 1000), "0.0085 and 0.155")
want(Fr(85302, 10**5) - Fr(84448, 10**5) > Fr(85, 10**4), "0.85302 - 0.84448 > 0.0085")
print("ALL OK" if ok else "SOMETHING FAILED")
