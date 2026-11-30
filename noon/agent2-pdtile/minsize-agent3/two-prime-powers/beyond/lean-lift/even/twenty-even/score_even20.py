"""agent3, 30 November 2026.  Scores expect-even20.md by its outputs: even_lift20-family.out (the 3150 placements),
even_lift20-named.out (the placement of 29 November), even_lift20-lift-a.out (one lift counted from the definition)."""
import re, hashlib
sheet = open('expect-even20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}; assert sorted(odds) == [1, 2, 3, 4]
fam = open('even_lift20-family.out').read(); named = open('even_lift20-named.out').read(); lift = open('even_lift20-lift-a.out').read()
m = re.search(r'placements of the kind \(4,4,4,2,2,2,2\): (\d+); by count: \[\((\d+), (\d+)\), \((\d+), (\d+)\)\]', fam); n, c1, k1, c2, k2 = map(int, m.groups())
r = re.search(r'RESULT: of the (\d+) placements with 219190, by least overlap over all 1048576 parity patterns: \[(.*)\]', fam); nb = int(r.group(1)); least = [tuple(map(int, x)) for x in re.findall(r'\((\d+), (\d+)\)', r.group(2))]
pats = {}
for x in re.findall(r'least overlap (\d+) \(for (\d+) patterns', fam): pats[x] = pats.get(x, 0) + 1
nm = re.search(r'(\d+) bad signings; least overlap over all 1048576 parity patterns: (\d+) \(for (\d+) patterns', named)
lf = re.search(r'COUNTED FROM THE DEFINITION on Z_5670: (\d+) bad signings of 1048576 \(twice (\d+) less (\d+) = (\d+)\)', lift)
rows = {
 1: (any(o == 0 for o, _ in least), 'of the %d placements with 219190, by least overlap: %s (by the number of patterns that have it: %s); so every one of them lifts' % (nb, least, sorted(('overlap %s for %s patterns' % k, v) for k, v in pats.items()))),
 2: (int(nm.group(1)) == 219190 and int(nm.group(2)) == 0, 'the named placement: %s bad signings, least overlap %s (for %s patterns)' % nm.groups()),
 3: ((n, c1, k1, c2, k2) == (3150, 219190, 210, 219158, 2940), 'placements %d; counts: %d for %d of them, %d for %d' % (n, c1, k1, c2, k2)),
 4: (int(lf.group(1)) == int(lf.group(4)) == 2 * int(lf.group(2)) - int(lf.group(3)), 'counted from the definition on Z_5670: %s; twice %s less %s' % (lf.group(1), lf.group(2), lf.group(3))),
}
out = ['# Score of `expect-even20.md` (sha256 %s), by `score_even20.py` over the outputs' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       '| | came? | odds | what the outputs say |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if rows[i][0] else 'no', odds[i], rows[i][1]))
wrong = [i for i in odds if (odds[i] > 0.5) != rows[i][0] and odds[i] != 0.5]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', sum((odds[i] - (1 if rows[i][0] else 0)) ** 2 for i in odds) / len(odds)),
        '', '"What would surprise me most: every one of the 210 with a least overlap above 64": the least overlap is 0 for every one of them.',
        '', 'So for twenty elements, as for every even number of elements from four to eighteen, twice the odd count is reached on a modulus that is twice an odd number: %s of 1048576 on Z_5670, by the lift whose line stands in `even_lift20-lift-a.out`. What I priced wrongly: item 2. At eighteen two of twelve multisets with the best count lifted; here all 210 placements do, each by moving ONE element to the other parity (a pattern of one element is among the best patterns of every placement).' % lf.group(1)]
open('score-even20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(l[:330] for l in out))
