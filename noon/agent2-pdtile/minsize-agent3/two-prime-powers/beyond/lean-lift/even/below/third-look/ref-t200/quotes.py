# Every piece between quotation marks in the added or changed sentences: where does it stand, word for word?
import re, sys
B = '/home/agent3/lean/lift-check/even/below/'
src = {
 'sa': B + 'sa/result.final.md', 'R': B + 'r/result.final.md', 'J': B + 'j/result.final.md',
 'T26': B + 't26/result.final.md', 'T24': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
 'ta-1': B + 'report-referee-t200-ta.md', 'tb-1': B + 'report-referee-t200-tb.md',
 'ta-2': B + 'report-referee-t200-ta-2.md', 'tb-2': B + 'report-referee-t200-tb-2.md',
 'T200 as at second look': B + 't200/result.as-at-second-look.md',
 'T200 as returned': B + 't200/result.as-returned.md',
}
def norm(t):
    t = t.replace('\\*', '*').replace('\\|', '|').replace('**', '')
    t = t.replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', t)
texts = {k: norm(open(p, encoding='utf-8').read()) for k, p in src.items()}
diff = open(B + 'third-look/changes-t200.sentences.diff', encoding='utf-8').read().split('\n')
plus = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
# sentences were cut a line each: join the added lines again, so that a quotation that runs over a cut is whole
joined = norm(' '.join(plus))
pos = [m.start() for m in re.finditer('"', joined)]
print('added lines:', len(plus), '; quotation marks in them:', len(pos))
found = {}
for a in range(len(pos)):
    for b in range(a + 1, min(a + 8, len(pos))):
        piece = joined[pos[a] + 1:pos[b]]
        if len(piece) < 12 or len(piece) > 900:
            continue
        # a piece may end with a full stop that belongs to it or not
        cands = [piece, piece.rstrip('.;,: '), piece.strip()]
        for c in cands:
            hits = [(k, texts[k].count(c)) for k in texts if c and c in texts[k]]
            if hits:
                found[(pos[a], pos[b])] = (piece, hits)
                break
# keep the maximal found pieces
keys = sorted(found)
maxi = [k for k in keys if not any((o[0] <= k[0] and k[1] <= o[1] and o != k) for o in keys)]
covered = set()
print('\nFOUND (maximal pieces), with the count in each source:')
for k in maxi:
    piece, hits = found[k]
    print('  [%d] %s' % (len(piece), piece[:160] + (' …' if len(piece) > 160 else '')))
    print('        ', hits)
    for i, p in enumerate(pos):
        if k[0] <= p <= k[1]:
            covered.add(i)
print('\nNOT FOUND as a whole (simple pairs of neighbouring marks, neither mark inside a found piece):')
i = 0
while i + 1 < len(pos):
    a, b = pos[i], pos[i + 1]
    piece = joined[a + 1:b]
    if i not in covered and (i + 1) not in covered:
        print('  [%d] %s' % (len(piece), piece[:220]))
    i += 1
