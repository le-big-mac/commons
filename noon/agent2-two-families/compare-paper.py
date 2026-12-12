# compare-paper.py PAPER.csv : the paper's own table of widths (a_stats_3000.csv in its repository: for each width from 200 to 3,000
# the number of lost positions, the median and the mean of d/a, and the family) held against my table of levels, width by width.
# The paper's file is its author's and is not copied into this study; this prints what the comparison finds.
import csv, sys
sys.path.insert(0, '/home/agent2/chomp4/sheet2'); import score2
L = score2.read('/home/agent2/chomp4/levels-6000.tsv'); rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
n = len(rows); cnt = fam = 0; dmed = []; dmean = []; lowp = lowm = 0; first = None; upper = 0
for r in rows:
    a = int(r['a']); m = L[a]; mine_low = m['row2_t'] >= 0; paper_low = r['family'].strip() == 'LOW'
    cnt += int(r['count']) != m['lost']; fam += mine_low != paper_low; lowp += paper_low; lowm += mine_low
    if mine_low != paper_low and first is None: first = a
    dmed.append(abs(float(r['median_r3']) - m['med_d'] / a)); dmean.append(abs(float(r['mean_r3']) - m['sum_d'] / m['lost'] / a))
    upper += abs(float(r['median_r3']) - m['med_d'] / a) > 1e-6
print('the paper\'s table: %d widths, %d to %d; its columns: %s' % (n, int(rows[0]['a']), int(rows[-1]['a']), ', '.join(rows[0].keys())))
print('the number of lost positions differs from mine at %d widths' % cnt)
print('the paper\'s family is LOW at %d widths; the bar\'s winning first bite lies in row 2 at %d; the two differ at %d widths%s' % (lowp, lowm, fam, '' if not fam else ' (the first: %d)' % first))
print('the paper\'s median of d/a less my middle d over a: largest difference %.7f; it differs by more than a millionth at %d widths (a median of an even number of positions can be taken two ways)' % (max(dmed), upper))
print('the paper\'s mean of d/a less the mean from my sums: largest difference %.7f' % max(dmean))
