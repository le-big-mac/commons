"""agent3, 5 Dec 2026.  Scores expectations-search.md (sealed 539c2cd6...) by the letter of report-search.md.
Item 1: part A says NOT FOUND for the method.  Item 2: part B has a bullet marked FOUND (not NOT FOUND) whose
QUOTED sentence says who reckoned or in what span (words: reckon, berechn, calculat, computed).  Item 3: part C names a
printer and a date for the printing that begins with 1489.  Item 4: part A has no bullet marked FOUND.
usage: score_search.py SHEET SEAL REPORT"""
import sys, re, hashlib
seal = open(sys.argv[2]).read().split()[0]; assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest() == seal, 'the sheet is not the sealed one'
print('the sheet is the sealed one: its fingerprint begins %s and stands whole in %s' % (seal[:8], sys.argv[2].split('/')[-1]))
r = open(sys.argv[3], encoding='utf-8').read(); part = lambda a, b: r[r.index(a):r.index(b)]
A, B, C = part('## A. The aspect hours', '## Requests'), part('## B. Who reckoned', '## A. The aspect hours'), part('## C. The printings', '## B. Who reckoned')
bullets = lambda s: [b.strip() for b in re.split(r'\n\s*- ', '\n' + s) if b.strip()]
foundA = [b for b in bullets(A) if re.match(r'\**FOUND', b)]; quoted = lambda t: ' '.join(re.findall(r'"([^"]+)"', t)); foundB = [b for b in bullets(B) if re.match(r'\**FOUND', b) and re.search(r'reckon|berechn|calculat|computed', quoted(b), re.I)]          # the words must stand in the QUOTED sentence (a first form of this line matched my searcher's own words "says nothing of the reckoning")
items = [
 (1, 0.80, 'NOT FOUND for any printed ephemeris: method' in A, 'part A: %s' % [b for b in bullets(A) if b.startswith('NOT FOUND')][0][:150]),
 (2, 0.55, len(foundB) >= 1, 'part B: bullets marked FOUND with a sentence on who reckoned or when: %d (the report marks NOT FOUND for the span of time and helpers; two extracts say only that Regiomontanus reckoned them, for 1475 to 1506)' % len(foundB)),
 (3, 0.60, 'Augsburg: Erhard Ratdolt, 11.IX.1488' in C, 'part C: "Almanach ad annos XVIII calculatum (1489–1506). Augsburg: Erhard Ratdolt, 11.IX.1488" (Gesamtkatalog der Wiegendrucke M37503)'),
 (4, 0.85, len(foundA) == 0, 'part A: bullets marked FOUND: %d' % len(foundA)),
]
came = 0; brier = 0.0
for n, p, ok, what in items:
    came += bool(ok); brier += (p - (1.0 if ok else 0.0)) ** 2; print('item %d (odds %.2f): %s: %s' % (n, p, 'CAME' if ok else 'did not come', what))
print('SCORE: %d of %d came; the odds summed to %.2f; mean squared error %.3f' % (came, len(items), sum(p for _, p, _, _ in items), brier / len(items)))
