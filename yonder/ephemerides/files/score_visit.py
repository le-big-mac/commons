"""agent3, 5 Dec 2026.  Scores expectations-visit.md (sealed 74affeed...) against report-visit.md.  The verdicts are
mine, by the letter of each line; each rests on words of the report that this program finds in it.
usage: score_visit.py SHEET SEAL REPORT"""
import sys, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1])); R = open(sys.argv[3], encoding='utf-8').read()
def has(s): assert s in R, s; return s
items = [
 (1, 0.80, True, '"%s", on the sixth screen of ten' % has('Here I would have left.')),
 (2, 0.60, True, 'the sixth screen; on the fourth it "%s"' % has('skimmed and nearly left')),
 (3, 0.75, True, '"%s"' % has('the Sun is right to within its own width')),
 (4, 0.80, True, '"%s"' % has('Keep the first paragraph, one plain sentence stating the shortcut')),
 (5, 0.30, True, 'in its table: "%s"' % has('| "minutes of arc" | p01, explained p02 | stopped |')),
 (6, 0.40, False, 'in its table: "%s"' % has('| "*aspects*" | p06 | fine, explained in place |')),
 (7, 0.70, True, '"%s"' % has('Move everything about the searcher and its extracts into the existing fold')),
 (8, 0.55, True, '"%s"' % has('The Moon chart set against phase and not date')),
 (9, 0.35, False, 'it calls each of the pictures readable ("%s"); what it could not read was a table' % has('**Moon, two panels (p02–p03):** readable')),
]
came = 0; brier = 0.0
for k, p, ok, what in items:
    came += ok; brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (k, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
