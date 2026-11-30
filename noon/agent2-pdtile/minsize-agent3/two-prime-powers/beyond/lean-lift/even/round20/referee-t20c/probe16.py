# Referee's probe for the row (16,2,2): nine times T16's best sixteen (so that III has its largest value 9392) with two
# doubled elements a, a, b, b placed so that the level of 5 is one full group (4,4,4,4,4); every pair of residues modulo 7.
import cnt20c as C
C16 = [183, 183, 184, 184, 237, 237, 332, 332, 406, 406, 620, 620, 700, 700, 908, 908]
n = 8505
base = [9 * c % n for c in C16]
cnt5 = [sum(1 for b in base if b % 5 == r) for r in range(5)]
two = [r for r in range(5) if cnt5[r] == 2]
print('classes of nine times the sixteen modulo 5:', cnt5, 'modulo 7:', [sum(1 for b in base if b % 7 == r) for r in range(7)])
def crt(r3, r5, r7):
    for x in range(105):
        if x % 3 == r3 and x % 5 == r5 and x % 7 == r7: return x
best = (0, None); res = {}
for (ra, rb) in ((two[0], two[1]), (two[1], two[0])):
    for sa in range(7):
        for sb in range(7):
            a, b = crt(1, ra, sa), crt(2, rb, sb)
            B = base + [a, a, b, b]
            c = C.count_bad(B, n); res[(ra, rb, sa, sb)] = c
            if c > best[0]: best = (c, B)
vals = sorted(set(res.values()), reverse=True)
print('multisets:', len(res), '; the counts met, largest first:', vals[:8], '; how many have the largest:', sum(1 for v in res.values() if v == vals[0]))
P = C.pieces(best[1], n)
print('the best:', best[0], best[1]); print({k: v for k, v in P.items() if k != 'classes'})
print('ABOVE 219190' if best[0] > 219190 else 'nothing above 219190')
