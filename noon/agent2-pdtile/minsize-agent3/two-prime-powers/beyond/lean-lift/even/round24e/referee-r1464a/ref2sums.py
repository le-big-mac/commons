# Referee's recomputation, second look: the numbers of Remark S+ (i), (ii), the three new rows of the table of
# Statement 6, the added clause of Statement 1, and the numbers of Lemma P+.
# The weights of the five lists are formed here from the definition (no number of the text or of the other
# referee is taken): for a list (s_1..s_5) of A (eighteen elements, one full group at 5) and a placement of the
# four elements of Z in the five classes, over the signings with five equal class sums 2u, u = +-1:
# the count, the sum of w + 1 and the sum of w, w = C(6, (6 + tau)/2), tau = -(sum of the signs on Z).
from math import comb
from itertools import product

W = {0: 20, 2: 15, -2: 15, 4: 6, -4: 6}


def lists_weights(sizes):
    best1 = best0 = -1
    cnt = None
    places = 0
    for z in product(range(5), repeat=5):
        if sum(z) != 4 or any(z[k] > sizes[k] for k in range(5)):
            continue
        places += 1
        # distribution of m = number of signs -u on Z
        dist = {0: 1}
        for k in range(5):
            s = sizes[k]
            neg = (s - 2) // 2
            new = {}
            for m, ways in dist.items():
                for t in range(0, z[k] + 1):
                    w = comb(z[k], t) * comb(s - z[k], neg - t) if 0 <= neg - t <= s - z[k] else 0
                    if w:
                        new[m + t] = new.get(m + t, 0) + ways * w
            dist = new
        n = 2 * sum(dist.values())
        s1 = 2 * sum(ways * (W[4 - 2 * m] + 1) for m, ways in dist.items())
        s0 = 2 * sum(ways * W[4 - 2 * m] for m, ways in dist.items())
        assert s1 - s0 == n
        if cnt is None:
            cnt = n
        assert cnt == n
        best1 = max(best1, s1)
        best0 = max(best0, s0)
    return cnt, places, best1, best0


LISTS = [(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2), (10, 2, 2, 2, 2)]
text1 = {LISTS[0]: 8864, LISTS[1]: 9024, LISTS[2]: 8502, LISTS[3]: 8512, LISTS[4]: 8676}
text0 = {LISTS[0]: 8320, LISTS[1]: 8512, LISTS[2]: 8020, LISTS[3]: 8032, LISTS[4]: 8192}
top1 = top0 = 0
for L in LISTS:
    cnt, places, b1, b0 = lists_weights(L)
    others = 64 if L == (10, 2, 2, 2, 2) else 32
    v1 = b1 + 21 * others
    v0 = b0 + 20 * others
    top1 = max(top1, v1)
    top0 = max(top0, v0)
    print('list %s: %d signings with five equal sums; %d places of Z; largest sum of w + 1: %d, of w: %d; with the %d others: %d (the text: %d), %d (the text: %d)%s'
          % (L, cnt, places, b1, b0, others, v1, text1[L], v0, text0[L], '' if (v1 == text1[L] and v0 == text0[L]) else '  DIFFERS'))
E = 384384
goal = 501954
print('Lemma S (2): W+(A) <= max(21 * 456, 21 * 288, %d) = %d; |S\'| <= %d' % (top1, max(21 * 456, 21 * 288, top1), max(21 * 456, 21 * 288, top1) + 2178))
w_i = max(21 * 428, 21 * 288, top1)
s_i = w_i + 2178
row_i = E + 71376 + s_i + 30928
print('Remark S+ (i): 21 * 428 = %d, 21 * 288 = %d; W+(A) <= %d; |S\'| <= %d; the row <= %d, %d below %d   (the text: 9024, 11202, 497890, 4064)' % (21 * 428, 21 * 288, w_i, s_i, row_i, goal - row_i, goal))
s_ii = max(20 * 456, 20 * 288, top0)
row_ii = E + 71376 + s_ii + 30928
print('Remark S+ (ii): 20 * 456 = %d, 20 * 288 = %d, the lists at most %d; |S\'| <= %d; the row <= %d, %d below   (the text: 9120, 495808, 6146)' % (20 * 456, 20 * 288, top0, s_ii, row_ii, goal - row_ii))
s_both = max(20 * 428, 20 * 288, top0)
print('   (not in the text: (i) and (ii) together: max(20 * 428, 20 * 288, %d) = %d; the row <= %d, %d below)' % (top0, s_both, E + 71376 + s_both + 30928, goal - (E + 71376 + s_both + 30928)))
row_o5 = E + 6 * 11856 + 11754 + 30928
print('Statement 6, the row of (O5): 6 * 11856 = %d; the row <= %d, %d below   (the text: 71136, 498202, 3752)' % (6 * 11856, row_o5, goal - row_o5))
print('   (not in the text: the condition of (O5) with Remark S+ (i): %d; with (ii): %d)' % (E + 71136 + s_i + 30928, E + 71136 + s_ii + 30928))
print('the theorem and its other rows: %d %d %d %d' % (E + 71376 + 13602 + 30928, E + 71376 + 11754 + 30928, E + 85296 + 13602 + 17440, E + 71376 + 11754 + 17440))
# Statement 1, the clause added
import refpairs as R
N = {2: 2, 3: 0, 4: 6, 5: 2, 6: 20, 7: 8, 8: 70, 9: 26}
rows = sorted(((N[14 - s[0]] * comb(s[0], s[0] // 2) + R.T14[s][0], s) for s in R.T14 if len(s) == 3), reverse=True)
print('Fact II14 row by row, the three largest: %s   (the text: 2178 for (12,1,1), 1948 for (10,2,2), 1894 for (6,4,4))' % rows[:3])
# Lemma P+
print('Lemma P+: 20 * 428 + 4 * 824 = %d; 2 * (252 + 2) + 8 * 38 + 2 * 2 = %d; 20 * 450 + 2 * 1248 = %d; 20 * 460 + 12 * 208 = %d; 8 * 8 + 2 * 70 = %d; 8 * 10 + 2 * 40 = %d; 20 * 494 + 36 * 56 = %d; 20 * 492 + 36 * 56 = %d; 2 * (15 * 4 * 4 + 6) = %d'
      % (20 * 428 + 4 * 824, 2 * 254 + 8 * 38 + 4, 20 * 450 + 2496, 20 * 460 + 12 * 208, 204, 160, 20 * 494 + 2016, 20 * 492 + 2016, 2 * (15 * 16 + 6)))
