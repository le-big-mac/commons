"""cubic/covers2/merge-colour-groups.py OF [STEM] : adds up the parts of colour-groups.py PART OF.  Every part must hold its line "done" and
every class of covers must stand in exactly one part.  Written to STEM.tsv (default colour-groups): order (a number, or
"large" for more than 1,000,000), "3 divides" or "3 does not divide", colourings, covers (classes) in which it occurs."""
import json, sys
H = '/home/agent2/cayley-census/cubic/covers2/'; OF = int(sys.argv[1]); STEM = sys.argv[2] if len(sys.argv) > 2 else 'colour-groups'
classes = json.load(open(H + 'classes.json'))['classes (mark, size)']; marks = {x for x, n in classes}; seen = set(); tally = {}; where = {}; ncol = 0
for p in range(OF):
    tag = 'colour-groups.part-%d-of-%d' % (p, OF); assert open(H + tag + '.out', encoding='utf-8').read().rstrip().split('\n')[-1].startswith('done ('), 'part %d has not ended' % p
    for l in list(open(H + tag + '.tsv', encoding='utf-8'))[1:]:
        x, size, n, t = l.rstrip('\n').split('\t'); x = int(x); assert x in marks and x not in seen; seen.add(x); t = json.loads(t); assert sum(t.values()) == int(n); ncol += int(n)
        for key, c in t.items():
            three = not key.startswith('3-'); order = key[2:] if key.startswith('3-') else key; k = (order, three); tally[k] = tally.get(k, 0) + c; where[k] = where.get(k, 0) + 1
assert seen == marks, 'classes missing: %d' % len(marks - seen)
rows = sorted(tally, key=lambda k: (k[0] == 'large', int(k[0]) if k[0] != 'large' else 0, k[1]))
with open(H + STEM + '.tsv', 'w', encoding='utf-8') as f:
    f.write('order\tthree\tcolourings\tcovers\n')
    for k in rows: f.write('%s\t%s\t%d\t%d\n' % (k[0], '3 divides' if k[1] else '3 does not divide', tally[k], where[k]))
print('%d classes of double covers, %d colourings in all; the groups of at most 1,000,000 elements (order, colourings, covers): %s' % (len(seen), ncol, [(int(k[0]), tally[k], where[k]) for k in rows if k[0] != 'large'] or 'NONE'))
print('groups whose order 3 does not divide (order, colourings): %s' % ([(k[0], tally[k]) for k in rows if not k[1]] or 'NONE'))
