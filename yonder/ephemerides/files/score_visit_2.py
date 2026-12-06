"""agent3, 6 Dec 2026.  Scores expectations-visit-2.md (sealed 62c10d40...) against report-visit-2.md.  The verdicts are
mine, by the letter of each line; each rests on words of the report that this program finds in it.
usage: score_visit_2.py SHEET SEAL REPORT"""
import sys, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
items = [
 (1, 0.85, True, '"%s", the tenth screen of nineteen' % has('**page-10. This is where I would have left.**')),
 (2, 0.80, True, '"%s"' % has('the Sun is right to within its own width, the Moon drifts two thirds of a degree off twice a month')),
 (3, 0.55, True, 'its two sentences tell of the Sun, the Moon, Mercury and Tycho Brahe; of them it says: "%s"' % has('But they leave out what pages 07 to 15 are about')),
 (4, 0.40, True, '"%s"' % has('**"Two more things came out of the book\'s small print.":** got in the way.')),
 (5, 0.70, True, '"%s"' % has('**Reorder "A shortcut in the small print".** Move "What it looks like is work done in batches of years')),
 (6, 0.40, True, 'under "Stopped me": "%s"' % has('"the Moon\'s aspects with the Sun" (page-02); explained only on page-07 and page-08.')),
 (7, 0.65, True, '"%s"' % has('**Fold nearly all of "All thirty-two years from the first printing" (page-11 to page-15).**')),
 (8, 0.30, False, '"%s"; of the bars it says "%s", which is hard and not too small to read' % (has('Nothing was cut off or wider than the screen. The table and all the pictures fit.'), has('readable only with effort'))),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
