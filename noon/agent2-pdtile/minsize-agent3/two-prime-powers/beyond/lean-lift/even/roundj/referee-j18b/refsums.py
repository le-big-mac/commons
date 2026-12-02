# Referee: the sums of the referee's report, each asserted; and the box's multiset reduced modulo 35 (the row (18)).
import json, importlib.util
from math import comb, gcd
import refcount
spec = importlib.util.spec_from_file_location("author_count18", "/home/agent3/lean/lift-check/even/roundj/j18/count18.py")
auth = importlib.util.module_from_spec(spec); spec.loader.exec_module(auth)
F0 = comb(18, 9); assert F0 == 48620 and 2 ** 18 == 262144
E = 2 * (15 ** 3 + 6 ** 3 + 1); assert E == 7184 == sum(comb(6, (6 + s) // 2) ** 3 for s in (-6, -4, -2, 2, 4, 6))
assert 7184 + 1248 + 552 == 8984 and F0 + 8984 == 57604 and gcd(57604, 262144) == 4 and 57604 // 4 == 14401 and 262144 // 4 == 65536
print("C(18,9) = 48620; |E| = 2·(15^3 + 6^3 + 1) = 7184; 7184 + 1248 + 552 = 8984; 48620 + 8984 = 57604; 57604/262144 = 14401/65536: asserted")
# the six cases of Lemma E666 (7), as T18's part 6 has them
heavy = [8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484]
assert heavy == [552, 544, 548, 546, 550] and 96 + 288 == 384 and 168 + 254 + 26 + 8 == 456 and 168 + 254 + 26 + 8 + 96 == 552
print("Lemma E666 (7): the five heavy sums", heavy, "; the middle case 96 + 288 = 384; the last case 168 + 254 + 26 + 8 + 96 = 552: asserted; cases with no room against 552:", sum(1 for x in heavy + [384, 552] if x == 552), "of 7 sums (six cases)")
assert 168 + 252 + 26 + 8 + 96 == 550 and 80 + 456 == 536 and 96 + 450 == 546 and (64 + 48 + 48) // 2 == 80
print("the last case with Remark C18′ (252): 550; with Remark E666′: 80 + 456 = 536 (the second referee's road), 96 + 450 = 546 (the first's): asserted")
for name, v in (("254", 256), ("26", 28), ("8", 10), ("96", 98)):
    pass
assert 168 + 256 + 26 + 8 + 96 == 554 > 552
print("an error of 2 in the 254 (or in the 26, the 8 or the 96) makes the last case 554 > 552: 7184 + 1248 + 554 = %d > 8984" % (7184 + 1248 + 554))
assert 7184 + 96 + 1248 + 544 == 9072
print("X1: 7184 + 96 + 1248 + 544 = 9072 (T18's final text has this number twice)")
rows = {"(14,2,2)": 57594, "(10,4,4)": 57582, "(8,6,4)": 57586, "the 33 rows": 57576}
assert max(rows.values()) == 57594 and 57604 - 57594 == 10
assert max(v for k, v in rows.items() if k != "(14,2,2)") == 57586
print("X6: the largest of 57594, 57582, 57586, 57576 is 57594, 10 below 57604; without (14,2,2) the largest is 57586: more than 57586 needs (6,6,6) or (14,2,2)")
assert 7184 + 1200 + 552 == 8936 and 8936 + F0 == 57556 and 8966 + F0 == 57586 and 8846 + F0 == 57466 and 8942 + F0 == 57562
assert max(57556, max(57586, 57466), 57582, 57586, 57576) == 57586
print("X7: on a modulus that 81 does not divide: max(57556, max(57586, 57466), 57582, 57586, 57576) = 57586; from below 57562 on Z_945 (945 = 27·35, 81 does not divide it:", 945 % 81 != 0, ")")
assert 57586 - 57562 == 24
# the row (18): the box's multiset reduced modulo 35
box = json.load(open("refcount-box.json"))["B"]
B35 = sorted(b % 35 for b in box)
r = refcount.count(B35, 35); fs = refcount.first_split(B35, 35)
a = auth.count(B35, 35); afs = auth.first_split(B35, 35)
print("the box's multiset reduced modulo 35:", B35)
print("   referee's counter: first split", fs, "bad", r["bad"], "of sum 0", r["sum0"], "outside", r["outside"], "per divisor", r["per"])
print("   author's counter : first split", afs, "bad", a[0], "of sum 0", a[1], "outside", a[2], "per divisor", a[3])
assert fs == ((18,), None) == afs and r["bad"] == a[0] == F0 + 544 == 49164 and r["outside"] == a[2] == 544
assert 49164 * 65536 == 12291 * 262144
print("the row (18): 48620 + 544 = 49164 = 12291/65536 of 262144, attained on Z_35 by the box's multiset reduced modulo 35: asserted")
print("RESULT refsums: every sum above asserted")
