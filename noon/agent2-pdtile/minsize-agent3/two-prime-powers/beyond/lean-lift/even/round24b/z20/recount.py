"""Z20 (after the referees' reports): recounts, with my counter (zcnt, through zparts), of the multisets that the two
reports name, and of two of my own.  Each line: the multiset, what the report (or I) expected, and what is found; asserted."""
import zcnt, zparts
def cl(C, q): return sorted([sum(1 for x in C if x % q == r) for r in range(q)], reverse=True)
def show(name, C, n, expect):
    p = zparts.parts(C, n)
    line = '%s: %s on Z_%d; classes modulo 3: %s; modulo 5: %s; |Z(C)| = %d, |E| = %s, |Y| = %s (Y_5: %s, Y_E: %s), |Z_III| = %d, |N\'(C)| = %d; by the least witness divisor: %s' % (
        name, sorted(C), n, cl(C, 3), cl(C, 5) if n % 5 == 0 else '-', p['Z'], p.get('E'), p.get('Y'), p.get('Y5'), p.get('YE'), p['ZIII'], p['Np'], p['firstwit'])
    for key, val in expect.items(): assert p[key] == val, (name, key, p[key], val)
    print(line + '; ASSERTED: ' + ', '.join('%s = %s' % kv for kv in expect.items()), flush=True)
    return p
# 1. referee z20a's offer (a): (8,8,4) under (H) with 31216
show('z20a (8,8,4)', [10693, 5023, 7858, 1621, 13456, 7786, 9253, 5851, 12617, 12617, 11942, 5516, 9563, 2192, 3890, 3890, 4050, 11988, 2916, 4050], 14175, dict(Z=31216, Y5=48, YE=0, ZIII=4512))
# 2. referee z20b's by-product: (14,4,2) with |Z_III| = 6960 and |Z| = 30984
show('z20b (14,4,2)', [0, 0, 1, 1, 1, 1, 2, 2, 18, 18, 27, 249, 489, 492, 540, 540, 732, 981, 981, 999], 1215, dict(Z=30984, ZIII=6960))
# 3. referee z20a's change 6: (12,6,2) with |Y_E| = 30
show('z20a (12,6,2)', [7, 15, 15, 27, 28, 30, 33, 33, 35, 48, 51, 56, 66, 66, 70, 70, 91, 91, 102, 102], 105, dict(Z=23790, YE=30))
# 4. mine: (10,6,4) with |Y_E| = 8 (built: modulo 7 the class of ten is five pairs, the class of six is (4,2) on the two
#    other classes, the class of four is (2,2) on the same two; modulo 5: (6,6,4,4,0))
X = [(0, c5, c7) for c5, c7 in zip([0, 0, 0, 0, 0, 0, 1, 1, 1, 1], [2, 2, 3, 3, 4, 4, 5, 5, 6, 6])]
Y = [(1, c5, c7) for c5, c7 in zip([1, 1, 2, 2, 2, 2], [0, 0, 0, 0, 1, 1])]
Zc = [(2, c5, c7) for c5, c7 in zip([3, 3, 3, 3], [0, 0, 1, 1])]
show('mine (10,6,4)', [zcnt.crt(list(r), [3, 5, 7]) for r in X + Y + Zc], 105, dict(YE=8, Y5=0))
# 5. referee z20a's change 3: Fact 8 (d) without two of its elements 101 (eighteen elements, (6,4,4,4,0) modulo 5)
d8 = [10, 25, 27, 27, 27, 27, 55, 101, 101, 101, 101, 101, 101, 145, 153, 153, 153, 153, 175, 190]
d18 = list(d8); d18.remove(101); d18.remove(101)
p = show('Fact 8 (d) without two elements 101', d18, 225, dict(Z=7488)); assert p['firstwit'].get(225) == 432
# 6. referee z20b's by-products: sixteen elements (6,6,4) with |Z| = 2218; (16,2,2) with |Z_III| = 8872
show('z20b sixteen (6,6,4)', [0, 0, 2, 3, 83, 87, 91, 164, 246, 249, 262, 325, 325, 326, 334, 343], 405, dict(Z=2218))
show('z20b (16,2,2)', [0, 0, 1, 1, 2, 2, 6, 9, 249, 261, 273, 492, 738, 747, 786, 975, 975, 978, 1002, 1029], 1215, dict(ZIII=8872, Z=31752))
# 7. referee z20b's change 9: (10,6,4) with 31836 (by its report R1064's first referee's multiset)
show('z20b (10,6,4), R1064\'s first referee\'s', [0, 0, 245, 245, 245, 245, 297, 297, 325, 325, 504, 504, 730, 730, 738, 738, 756, 756, 1135, 1135], 1215, dict(Z=31836, ZIII=4944))
# 8. the record's class of twenty (the brief's multiset of twenty-four on Z_467775): which classes it meets
B = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
big = max(range(3), key=lambda r: sum(1 for x in B if x % 3 == r)); C = [x for x in B if x % 3 == big]
print('the record of twenty-four (the brief): classes modulo 3: %s; its class of %d elements meets %d of 5 classes modulo 5 (sizes %s), %d of 7 modulo 7 (sizes %s), %d of 11 modulo 11 (sizes %s); the modulus 467775 = 3^5 * 5^2 * 7 * 11: %s'
      % (cl(B, 3), len(C), len(set(x % 5 for x in C)), cl(C, 5), len(set(x % 7 for x in C)), cl(C, 7), len(set(x % 11 for x in C)), cl(C, 11), 3 ** 5 * 25 * 7 * 11 == 467775))
assert len(C) == 20 and len(set(x % 7 for x in C)) == 6 and len(set(x % 11 for x in C)) == 10 and len(set(x % 5 for x in C)) == 4
