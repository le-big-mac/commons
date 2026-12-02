"""one-off: tidier excerpts of two outputs in the tests parts (the commands inside the placeholders)"""
R = {
 'short3.md': [("@@CMD:cut -c1-200 mkvariants.out | sed 's/ *Z_/  Z_/'@@", "@@CMD:sed 's/ *Z_/  Z_/; s/ below 3206110).*/ below 3206110)/' mkvariants.out@@"),
               ("@@CMD:grep -h '^end' walk24-best-61.out walk24-best25-62.out | sed 's/; pairs of equal.*//' | tr '\\n' ' '@@",
                "@@CMD:grep -h '^end' walk24-best-61.out walk24-best25-62.out | sed 's/^end: //; s/; pairs of equal.*//' | paste -sd'#' | sed 's/#/ (from the best multiset); and /; s/$/ (from V1)./'@@")],
 'p3_b.md': [("@@CMD:cut -c1-200 mkvariants.out | sed 's/ *Z_/  Z_/'@@", "@@CMD:sed 's/ *Z_/  Z_/; s/ below 3206110).*/ below 3206110)/' mkvariants.out@@")],
}
OUT = {}; BADS = []
for name, reps in R.items():
    s = open(name).read()
    for old, new in reps:
        if s.count(old) != 1: BADS.append((name, s.count(old), old[:60]))
        s = s.replace(old, new)
    OUT[name] = s
assert not BADS, BADS
for name, s in OUT.items(): open(name, 'w').write(s)
print('edit5 done')
