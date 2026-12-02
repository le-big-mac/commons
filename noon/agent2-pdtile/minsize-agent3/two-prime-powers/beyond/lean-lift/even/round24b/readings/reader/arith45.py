# reader's recomputation of the arithmetic of section 45 (no file of the author's is run)
from math import comb
from collections import Counter
T = 2*comb(20, 11); F0 = comb(24, 12)
print('T', T, 'F0', F0)
rec = T + 7714 + 4*31848 + 30928
print('record pieces', rec, rec + F0)
assert T == 335920 and F0 == 2704156 and rec == 501954 and rec + F0 == 3206110
print('with 31850:', T + 7714 + 4*31850 + 30928, (T + 7714 + 4*31850 + 30928) - rec, '38642-8 =', 7714 + 30928 - 8)
nh = T + 4*32872 + 8206 + 17440
print('not heavy plain sum', nh, 'below record by', rec - nh)
need8206 = rec - T - 4*32872 - 8206
need7714 = rec - T - 4*32872 - 7714
print('heavy: need N\' <=', need8206, 'with 8206;', need7714, 'with 7714')
print('plan: with 32256 and 8206 need N\' <=', rec - T - 4*32256 - 8206)
heavy = {(6,6,4,4,4): 30928, (8,4,4,4,4): 30784, (10,4,4,4,2): 29800, (6,6,6,4,2): 29056, (8,6,4,4,2): 28936, (12,4,4,2,2): 28552,
         (10,6,4,2,2): 28216, (14,4,2,2,2): 27616, (8,6,6,2,2): 27256, (8,8,4,2,2): 27144, (12,6,2,2,2): 27096, (16,2,2,2,2): 26984, (10,8,2,2,2): 26696}
assert len(heavy) == 13 and all(sum(k) == 24 for k in heavy) and min(heavy.values()) == 26696
# U22's Statement 4: |N'(A)| + |Exc(A)| by the list of A (twenty-two elements)
u22 = {(6,4,4,4,4): 8206, (6,6,4,4,2): 7714, (8,4,4,4,2): 7682, (6,6,6,2,2): 7264, (8,6,4,2,2): 7234, (8,8,2,2,2): 6786,
       (10,4,4,2,2): 7522, (10,6,2,2,2): 7134, (12,4,2,2,2): 7242, (14,2,2,2,2): 7128}
assert len(u22) == 10 and all(sum(k) == 22 for k in u22)
NOTHEAVY_A = 5174
print()
print('heavy list of B | N\'(B) | lists that A = B minus two elements of one class can have, with U22 numbers | worst S | sum | against 501954')
closes = []
for L, n in sorted(heavy.items(), key=lambda kv: -kv[1]):
    As = {}
    for j in range(5):
        if L[j] >= 4:
            A = tuple(sorted(L[:j] + (L[j]-2,) + L[j+1:], reverse=True)); As[A] = u22[A]
    worst = max(list(As.values()) + [NOTHEAVY_A])
    s = T + 4*32872 + worst + n
    s8206 = T + 4*32872 + 8206 + n
    s7714 = T + 4*32872 + (8206 if (6,4,4,4,4) in As else 7714) + n
    print(L, n, As, worst, s, s - rec, '| with 8206:', s8206 - rec, '| with 7714 unless A can be (6,4,4,4,4):', s7714 - rec)
    if s <= rec: closes.append(L)
print('closing with U22 by list of A:', closes)
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
assert len(B) == 24
for m in (3, 9, 27, 5, 25, 7, 11):
    print('mod', m, sorted(Counter(b % m for b in B).values(), reverse=True), dict(Counter(b % m for b in B)))
c3 = Counter(b % 3 for b in B); big = max(c3, key=c3.get); C = [b for b in B if b % 3 == big]; print('class of twenty modulo 3:', len(C))
for m in (9, 5, 25, 7, 11):
    print('  C mod', m, sorted(Counter(b % m for b in C).values(), reverse=True))
rest = [b for b in B if b % 3 != big]; print('rest', rest, [b % 3 for b in rest], [b % 5 for b in rest], [b % 7 for b in rest])
print('42525 =', 243*25*7, '467775 =', 243*25*7*11, '14175 =', 81*25*7, '99225 =', 81*25*49)
print('walk counts', 111139 + 110173 + 8359 + 10208)
print('mins', (22*60+5) - (21*60+1), (22*60+13) - (21*60+1), (22*60+20) - (21*60+1))
print('3206100-3205724', 3206100-3205724, '3206100-3205596', 3206100-3205596, '3206110-3205734', 3206110-3205734, '3206100-3205812', 3206100 - 3205812, '3205822-10', 3205822-10)
print('46 =', 7+9+7+9+5+9, '44 =', 4+9+7+9+6+9)
