# null.py STATIONS.tsv : a null case for the two lines that set a group's median beside the inland low stations' (line 4,
# the islands; line 6, the summits): groups of the same sizes as the islands and summits that qualify, drawn at random
# from the inland low stations themselves, 5,000
# times (seed 1).  It prints how far the median of such a group lies from the inland low median: what chance alone gives.
# Written before the seal; run after the score, as context for those two lines, not as a line of its own.
import os, random, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score
rows = score.read(sys.argv[1]); S = lambda r: score.num(r, 'TMK_1991_summer_lag')
allr = [r for r in rows if S(r) is not None]
low = [S(r) for r in allr if r['id'] not in score.ISLANDS and float(r['height_m']) < 300 and float(r['lat']) < 53.0]
mL = statistics.median(low); rng = random.Random(1)
print('inland low stations: %d; their median summer lag %.2f days; their own spread: from %.2f to %.2f, middle half %.2f to %.2f' % (len(low), mL, min(low), max(low), sorted(low)[len(low) // 4], sorted(low)[3 * len(low) // 4]))
nI = sum(1 for r in allr if r['id'] in score.ISLANDS); nS = sum(1 for r in allr if r['id'] in score.SUMMITS)
for size, what in ((nI, 'the islands that qualify, line 4'), (nS, 'the summits that qualify, line 6')):
    if size < 3: print('fewer than three of %s' % what); continue
    d = sorted(statistics.median(rng.sample(low, size)) - mL for _ in range(5000))
    print('groups of %d drawn from them (for %s): the median lies %.2f to %.2f days from the inland low median in 95 of 100 draws; the largest of 5,000 draws %.2f' % (size, what, d[125], d[4874], d[-1]))
