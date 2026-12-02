"""N24: built multisets of twenty-four elements with their exact counts (cnt24.analyse); every expectation is ASSERTED."""
import random
import cnt24
from build24 import from_sizes, two_level, build, show
rng = random.Random(2411)
L5 = (6, 6, 4, 4, 4); L7 = (4, 4, 4, 4, 4, 2, 2); L11 = (4,) + (2,) * 10
def ck(r, **want):
    for k, v in want.items(): assert r.get(k, 0) == v, (k, r.get(k, 0), v)
# 1. the record's structures on Z_385, single elements (not pairs)
for k in range(3):
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [5, 7, 11])
    ck(show('E385-%d' % k, B, n), Nprime=30928, pure5=28872, a=2056, pure7=2048, a11=8)
# 2. the brief's two multisets
REC1 = [17205, 17205, 31809, 31809, 36183, 36183, 41358, 41358, 42759, 42759, 45270, 45270, 45826, 45826, 55557, 55557, 60195, 60195, 65846, 65846, 66912, 66912, 79602, 79602]
REC2 = [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]
ck(show('brief-93555', REC1, 93555), Nprime=30928, pure5=28872, a=2056); ck(show('brief-467775', REC2, 467775), Nprime=30928, a=2056)
# 3. Z_35: no 11
for k in range(2):
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L7, 7, rng)], [5, 7]); ck(show('E35-%d' % k, B, n), Nprime=30920, pure5=28872, a=2048)
# 4. 30926 and 30924: other forms at 11 and 13
for k in range(2):      # two full groups (3,1^10), (1^11) at the second level of 11
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L7, 7, rng), two_level((13, 11), {0: (3,) + (1,) * 10, 1: (1,) * 11}, 11, rng)], [5, 7, 121])
    ck(show('E4235-two-groups-%d' % k, B, n), Nprime=30926, a=2054, a11=6)
for k in range(2):      # one full group (2^11) at the second level of 11 and a class of two
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L7, 7, rng), two_level((22, 2), {0: (2,) * 11}, 11, rng)], [5, 7, 121])
    ck(show('E4235-2^11-and-two-%d' % k, B, n), Nprime=30924, a=2052, a11=4)
for k in range(2):      # two full groups (1^11), (1^11) and a class of two
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L7, 7, rng), two_level((11, 11, 2), {0: (1,) * 11, 1: (1,) * 11}, 11, rng)], [5, 7, 121])
    ck(show('E4235-two-1^11-and-two-%d' % k, B, n), Nprime=30924, a=2052, a11=4)
for form in ('(12,3,1^9)', '(14,1^10)'):   # 13: ((12,1^12); 0), the twelve single elements of 13 in one class modulo 11
    l5 = from_sizes(L5, 5, rng); l7 = from_sizes(L7, 7, rng)
    c13 = rng.sample(range(13), 13); l13 = [c13[0]] * 12 + c13[1:]            # elements 0..11: the class T of twelve; 12..23: the single elements
    c11 = rng.sample(range(11), 11)
    l11 = ([c11[1]] * 3 + c11[2:] if form == '(12,3,1^9)' else [c11[0]] * 2 + c11[1:]) + [c11[0]] * 12
    B, n = build([l5, l7, l11, l13], [5, 7, 11, 13])
    ck(show('E5005-13-with-11-' + form, B, n), Nprime=30926, a=2054, a13=6, a11=0)
# 5. (8,4,4,4,4) at 5
B, n = build([from_sizes((8, 4, 4, 4, 4), 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [5, 7, 11]); ck(show('E385-(8,4,4,4,4)', B, n), Nprime=30784, pure5=28728, a=2056)
# 6. moduli prime to 7, prime to 5
for k in range(2):
    B, n = build([from_sizes(L5, 5, rng), from_sizes(L11, 11, rng)], [5, 11]); ck(show('E55-%d' % k, B, n), Nprime=28880, pure5=28872, a=8)
for k in range(2):
    B, n = build([from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [7, 11]); ck(show('E77-%d' % k, B, n), Nprime=2056, a=2056)
# 7. not heavy: ((4^5); 4) at the second level of 5
for k in range(2):
    B, n = build([two_level((20, 4), {0: (4, 4, 4, 4, 4)}, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [25, 7, 11])
    ck(show('NH1925-(4^5);4-%d' % k, B, n), Nprime=14356, pure5=12300, a=2056)
    B, n = build([two_level((22, 2), {0: (6, 4, 4, 4, 4)}, 5, rng), from_sizes(L7, 7, rng), from_sizes(L11, 11, rng)], [25, 7, 11])
    ck(show('NH1925-(6,4,4,4,4);2-%d' % k, B, n), Nprime=17440, pure5=15384, a=2056)
# 8. Lemma F24 at divisors prime to 15: (7,7,2^5) at 7 with both classes of seven (1^7) modulo 49 and the pairs congruent modulo 49
B, n = build([two_level((7, 7, 2, 2, 2, 2, 2), {0: (1,) * 7, 1: (1,) * 7}, 7, rng)], [49]); ck(show('F49', B, n), Nprime=64, a=64, pure7=64)
# 9. the lists at 7 next to the top, with (4,2^10) at 11
for l7, want in (((6, 4, 4, 4, 2, 2, 2), 1928), ((6, 6, 4, 2, 2, 2, 2), 1808), ((8, 4, 4, 2, 2, 2, 2), 1800), ((10, 4, 2, 2, 2, 2, 2), 1688), ((8, 6, 2, 2, 2, 2, 2), 1688), ((12, 2, 2, 2, 2, 2, 2), 1592)):
    B, n = build([from_sizes(l7, 7, rng), from_sizes(L11, 11, rng)], [7, 11]); ck(show('E77-%s' % (l7,), B, n), Nprime=want, a=want)
print('all asserted')
