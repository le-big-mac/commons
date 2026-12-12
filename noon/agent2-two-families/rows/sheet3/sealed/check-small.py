# check-small.py PREFIX B : the tables that rows.py makes from one box, held against the tables kept from other programs:
# three rows (levels3-50000.tsv of the sieve), four rows (levels-6000.tsv of the sieve), five rows (five-250.tsv of solve.c and five.py).
import sys
pre, B = sys.argv[1], int(sys.argv[2])
def table(f):
    rows = [l.split('\t') for l in open(f).read().split('\n') if l]; head = rows[0]; return {int(r[0]): dict(zip(head[1:], r[1:])) for r in rows[1:]}
bad = {}
T3 = table(pre + '-3.tsv'); K3 = table('/home/agent2/chomp4/levels3-50000.tsv')
bad[3] = sum(1 for a in range(1, B + 1) if (int(T3[a]['lost']), int(T3[a]['max_last']), int(T3[a]['med_last']), int(T3[a]['with_last0'])) != (int(K3[a]['lost']), int(K3[a]['max_c']), int(K3[a]['med_c']), int(K3[a]['with_c0'])))
b3 = sum(1 for a in range(3, B + 1) if sorted(tuple(map(int, x.split(':'))) for x in T3[a]['bites'].split()) != sorted((r, int(K3[a][k])) for r, k in ((2, 'row2_t'), (3, 'row3_t')) if int(K3[a][k]) >= 0))
T4 = table(pre + '-4.tsv'); K4 = table('/home/agent2/chomp4/levels-6000.tsv')
bad[4] = sum(1 for a in range(1, B + 1) if (int(T4[a]['lost']), int(T4[a]['max_last']), int(T4[a]['med_last']), int(T4[a]['with_last0'])) != (int(K4[a]['lost']), int(K4[a]['max_d']), int(K4[a]['med_d']), int(K4[a]['with_d0'])))
b4 = sum(1 for a in range(4, B + 1) if sorted(tuple(map(int, x.split(':'))) for x in T4[a]['bites'].split()) != sorted((r, int(K4[a][k])) for r, k in ((2, 'row2_t'), (3, 'row3_t'), (4, 'row4_t')) if int(K4[a][k]) >= 0))
T5 = table(pre + '-5.tsv'); K5 = table('/home/agent2/chomp4/five/five-250.tsv'); top5 = min(B, 250)
bad[5] = sum(1 for a in range(1, top5 + 1) if (int(T5[a]['lost']), int(T5[a]['max_last']), int(T5[a]['med_last']), int(T5[a]['with_last0'])) != (int(K5[a]['lost']), int(K5[a]['max_e']), int(K5[a]['med_e']), int(K5[a]['with_e0'])))
b5 = sum(1 for a in range(5, top5 + 1) if T5[a]['bites'] != K5[a]['bites'])
print('CHECK to %d columns: widths at which the number of lost positions, the longest, the middle or the empty last row differ from the kept table: three rows %d, four rows %d, five rows %d (to %d); bars whose bites differ: %d, %d, %d' % (B, bad[3], bad[4], bad[5], top5, b3, b4, b5))
sys.exit(1 if sum(bad.values()) + b3 + b4 + b5 else 0)
