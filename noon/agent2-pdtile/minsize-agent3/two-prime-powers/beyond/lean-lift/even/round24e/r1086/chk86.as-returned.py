# The arithmetic of the text of the role R1086; and the sums of Theorem R1086 (ii) against the output of sprime86.py.
import re
from math import comb
from lib86 import NB24
E = 2 * (210 * 56 * 15 + 120 * 28 * 6 + 45 * 8 * 1)
assert E == 393840 == sum(comb(10, (10 + s) // 2) * comb(8, (8 + s) // 2) * comb(6, (6 + s) // 2) for s in (-6, -4, -2, 2, 4, 6))
assert 2 * 196920 == 393840
assert 30 * 70 * 20 + 8 * 80 * 20 + 8 * 24 * 20 + 2 * 32 * 24 == 60176 == 42000 + 12800 + 3840 + 1536
assert 8 * 80 * 20 == 12800 and 2 * 32 * 24 == 1536 and 42000 + 3840 == 45840 and 12800 + 1536 + 45840 == 60176
assert 8 * 254 * 20 == 40640 and 2 * 254 * 24 == 12192 and 38 * 24 * 8 == 7296 and 2 * 8 * 24 == 384 and 2 * 20 * 24 == 960
assert 40640 + 12192 + 7296 + 384 + 960 == 61472 == 60176 + 1296
assert 70 * 136 + 252 * 34 + 136 * 17 == 20400 == 9520 + 8568 + 2312
assert 120 * 56 + 8 * 70 == 7280 and 34 * 252 == 8568 and 128 * 17 == 2176 and 7280 + 8568 + 2176 == 18024
assert 22 * 252 == 5544 and 128 * 11 == 1408 and 7280 + 5544 + 1408 == 14232 and 96 * 70 == 6720 and 136 * 70 == 9520
assert 393840 + 61472 + 18024 + 27616 == 500952 and 501954 - 500952 == 1002 and 2704156 + 500952 == 3205108 and 2704156 + 501954 == 3206110
assert 393840 + 61472 + 20400 + 17440 == 493152
assert 393840 + 60176 + 18024 + 27616 == 499656 and 61472 - 60176 == 1296
S = {(6,6,4,4,4): 14232, (8,4,4,4,4): 14232, (14,4,2,2,2): 18024, (16,2,2,2,2): 18086}
row = {(6,6,4,4,4): 500472, (8,4,4,4,4): 500328, (10,4,4,4,2): 499758, (6,6,6,4,2): 499014, (8,6,4,4,2): 498894, (12,4,4,2,2): 498510,
       (10,6,4,2,2): 498174, (14,4,2,2,2): 500952, (16,2,2,2,2): 500382, (8,6,6,2,2): 497214, (8,8,4,2,2): 497102, (12,6,2,2,2): 497054, (10,8,2,2,2): 496654}
for s in NB24:
    assert 393840 + 61472 + S.get(s, 14646) + NB24[s] == row[s], s
# the same numbers in the output of sprime86.py
out = open('sprime86-61472.out').read()
seen = 0
for line in out.splitlines():
    m = re.match(r"\(([0-9, ]+)\)\s+placements\s+(\d+)\s+largest SX\+SY\+SZ\s+(\d+).*row at most (\d+), (\d+) below 501954", line)
    if m:
        s = tuple(int(x) for x in m.group(1).split(',')); seen += 1
        assert int(m.group(3)) == S.get(s, 14646) and int(m.group(4)) == row[s] and int(m.group(5)) == 501954 - row[s], line
assert seen == 13
assert '182141' in out
# the planner's numbers quoted in the text
assert 501954 - 393840 - 30928 == 77186 and 77186 - 60176 == 17010 and 9520 + 8568 + 2312 == 20400
# Remark B
assert 3190964 - 2704156 == 486808 == 393840 + 6720 + 60176 + 26072
# the counts that the head, part 0 and Remark B name, against the outputs
def has(f, s): assert s in open(f).read(), (f, s)
has('pieces86-base.out', 'bad 3190964, F0 2704156, Np 26072, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 486808')
has('pieces86-base.out', '9: 42000, 15: 6720, 27: 12800, 81: 3840, 243: 1536')
has('pieces86-best25.out', 'bad 3192500, F0 2704156, Np 27608')
has('pieces86-best25.out', '25: 1536')
has('pieces86-best11.out', 'bad 3192508, F0 2704156, Np 27616, E 393840, Sp 6720 (SX 6720, SY 0, SZ 0, D 0), III 60176, IIIo 60176, union 488352')
has('lift86-pairs25.out', 'numbers of pairs in the five subclasses (2, 2, 1, 1, 1): 105 ways, their totals: [3192500]')
has('lift86-pairs25.out', 'numbers of pairs in the five subclasses (3, 1, 1, 1, 1): 35 ways, their totals: [3192404]')
has('lift86-eleven.out', 'eleven: the largest 3192508 on Z_467775')
assert 3192508 - 2704156 == 488352 == 393840 + 6720 + 60176 + 27616 and 3192508 - 3190964 == 1544 and 3206110 - 3192508 == 13602 and 3192500 - 3190964 == 1536
assert 393840 + 61472 + 20400 + 30928 == 506640 and 393840 + 60176 + 20400 + 30928 == 505344
has('over86-family.out', '|T| = 60416 for j_X = 2, v_6 = ')
has('pieces86-over.out', 'IIIo 60416')
assert 8 * 254 * 20 + 2 * 32 * 24 + 30 * 24 * 20 + 8 * 24 * 20 == 60416 == 60176 + 240 and 61472 - 60416 == 1056
has('sprime86-61472.out', 'the row: at most 500952 outside sum 0 (3205108 in all), 1002 below 501954')
has('sprime86-60176.out', 'the row: at most 499656 outside sum 0')
has('iiibound86-0.out', "ASSERTED: with n' = 0 the largest value is 60176"); has('iiibound86-2.out', "ASSERTED: with n' = 2 the largest value is 61472")
has('iiibound86-0-full.out', "ASSERTED: with n' = 0 the largest value is 60176"); has('iiibound86-2-full.out', "ASSERTED: with n' = 2 the largest value is 61472")
# Remark V
has('sprime86-v1.out', 'the row: at most 501906 outside sum 0 (3206062 in all), 48 below 501954'); has('sprime86-v1.out', 'lists above 501954: none')
has('sprime86-v2.out', 'the row: at most 503000 outside sum 0'); has('sprime86-v2.out', 'lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)]')
has('sprime86-v2.out', '(X u Z full, Y u Z small; 7280 + 7560 + 1920)  with N24\'s 30928: row at most 503000')
has('sprime86-v3.out', 'the row: at most 503830 outside sum 0'); has('sprime86-v3.out', 'lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4), (10, 4, 4, 4, 2), (6, 6, 6, 4, 2)]')
has('sprime86-v2b.out', 'the row: at most 501704 outside sum 0 (3205860 in all), 250 below 501954'); has('sprime86-v2b.out', 'lists above 501954: none')
has('sprime86-v3b.out', 'the row: at most 502534 outside sum 0'); has('sprime86-v3b.out', 'lists above 501954: [(6, 6, 4, 4, 4), (8, 4, 4, 4, 4)]')
assert 30 * 252 == 7560 and 128 * 15 == 1920 and 7280 + 7560 + 1920 == 16760 and 393840 + 61472 + 16760 + 30928 == 503000 and 503000 - 501954 == 1046
# the multiset with III deg above the tree's number
has('pieces86-over.out', 'bad 3184988, F0 2704156, Np 22880, E 393840, Sp 6496 (SX 6496, SY 0, SZ 0, D 0), III 61376, IIIo 60416, union 480832')
assert 40320 + 320 + 14400 + 3840 + 1536 == 60416 and 8 * 252 * 20 == 40320 and 8 * 2 * 20 == 320
has('lift86-pairs49.out', 'the largest 3190964 (0 above)')
has('lift86-walk25-best.out', 'start 3192500, largest 3192500 (0 above the start)')
has('t_s86-385-52-n14.out', "'max nYZ small': 22"); has('t_s86-35-51-seven.out', "'max nXZ small': 8, 'max nYZ small': 2")
has('over86-random-92.out', "60000 triples with N'(X) not empty; the largest |T| = 60176; triples above 60176: 0")
has('over86-family.out', 'orders with |T| > 60176: 10; every |T| is at most 61472 (asserted)')
has('over86-family-values.out', '|T| = 60416 for the orders (j_X, v_6, a_Y, v_Z) = [(2, 3, 1, 4), (2, 3, 1, 5), (2, 4, 1, 3), (2, 4, 1, 5), (2, 5, 1, 3), (2, 5, 1, 4), (3, 4, 1, 5), (3, 4, 2, 5), (3, 5, 1, 4), (3, 5, 2, 4)]')
assert len(open('over86-family-values.out').read().strip().splitlines()) == 1
print('every line of arithmetic holds; the thirteen sums of Theorem R1086 (ii) are those of sprime86-61472.out; the counts named in the head, in part 0, in Lemma III1086, in the Remarks V and B and in part 6 stand in the outputs')
