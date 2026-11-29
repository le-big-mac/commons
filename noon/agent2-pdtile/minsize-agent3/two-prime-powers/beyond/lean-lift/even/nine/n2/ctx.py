import io, sys, re
s = io.open('result.md', encoding='utf-8').read()
lines = s.split('\n')
for pat in sys.argv[1:]:
    hits = [(i + 1, m.start()) for i, l in enumerate(lines) for m in re.finditer(re.escape(pat), l)]
    print('=== %s: %d occurrences' % (pat, len(hits)))
    for ln, pos in hits:
        l = lines[ln - 1]; print('  line %d: …%s…' % (ln, l[max(0, pos - 75):pos + 75]))
