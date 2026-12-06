"""agent3, 6 Dec 2026.  Scores expectations-feet.md (its fingerprint in seal-feet.sha256) by the letter: items 1,
2 and 4 from the last lines of my own look (my-look-feet-235.md), item 3 from line_1491.py's output (the one line
found is the one that can be tested).     usage: score_feet.py SHEET SEAL MY-LOOK.md LINE-1491.json"""
import sys, json, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
look = open(sys.argv[3], encoding='utf-8').read(); n = int(re.search(r'(?m)^LINES UNDER THE 235 TABLES: (\d+)$', look).group(1)); other = int(re.search(r'(?m)^LINES ABOUT A BODY OTHER THAN THE MOON: (\d+)$', look).group(1)); J = json.load(open(sys.argv[4]))
testable = 1 if J['testable'] else 0; mended = 1 if J['mended_there'] else 0; assert n == 1          # the one line found is January 1491's
items = [(1, 0.85, n >= 2, 'lines found under the 235 tables, by my own look: %d' % n),
         (2, 0.85, n <= 8, 'lines found under the 235 tables, by my own look: %d' % n),
         (3, 0.70, testable >= 1 and 4 * mended >= 3 * testable, 'testable lines: %d; mended in Ratdolt\'s printing: %d (the line of January 1491: %d of its days stand in the Ratdolt reading, and on %d of them his Moon is the first printing\'s plus 11)%s' % (testable, mended, J['testable_days'], J['ratdolt_is_first_plus_11'], '' if testable else '; VOID')),
         (4, 0.35, other >= 1, 'lines about a body other than the Moon, by my own look: %d' % other)]
came = 0; brier = 0.0; k = 0
for i, p, ok, what in items:
    if i == 3 and not testable: print('item 3 (odds 0.70): void: ' + what); continue
    k += 1; came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (i, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, k, sum(p for i, p, _, _ in items if not (i == 3 and not testable)), brier / k))
