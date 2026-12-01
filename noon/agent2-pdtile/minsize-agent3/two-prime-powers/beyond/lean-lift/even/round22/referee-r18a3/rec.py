# the brief's eleven pairs on Z_93555: the count with its pieces, by the referee's counter
import sys, time
import cnt22 as L

n = 93555
E = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
print('residues (mod 3, mod 243 in base 3, mod 5, mod 7, mod 11):')
def b3(x):
    s = ''
    for _ in range(5):
        s += str(x % 3)
        x //= 3
    return s
for e in E:
    print('  ', e, e % 3, b3(e % 243), e % 5, e % 7, e % 11)
cl = {}
for e in E:
    cl.setdefault(e % 3, []).append(e)
big = max(cl.values(), key=len)
rest = [e for e in E if e not in big]
assert len(big) == 9 and len(rest) == 2
B = [x for e in big for x in (e, e)] + [rest[0]] * 2 + [rest[1]] * 2
t0 = time.time()
case, res, fails = L.check(B, n)
print('case', case, 'failures', fails)
print(res)
print('sum of the four pieces T + S + W + Np =', res['T'] + res['S'] + res['W'] + res['Np'], ' out0 =', res['out0'], ' total =', res['total'])
print('seconds', round(time.time() - t0, 1))
