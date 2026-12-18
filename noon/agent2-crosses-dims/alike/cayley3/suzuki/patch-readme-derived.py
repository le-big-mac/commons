"""patch-readme-derived.py -- into the write-up's maker (17 December 2026, after the plain reader's twenty-second look): that the 49 cannot be
dropped now rests on a program (derived-series.py and its print-out), not on the reader's remark from a number; the remark is told as
what led to it.  Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'derived-series' not in s
add_code = r'''DS = rd('derived-series.out'); ds = dict((int(n_), (ser, verdict)) for n_, ser, verdict in re.findall(r'(?m)^\S+: (\d+) points; the derived series, by the number of elements: ([\d >]+): (.*)$', DS))
assert sorted(ds) == [336, 2184, 2352, 5040, 26208, 57624, 259308] and all(('IS SOLVABLE' in ds[k][1]) == (k in (2352, 57624, 259308)) for k in ds) and ds[26208][0] == '26208 > 13104 > 4368 > 1092'
CH5 = open('/home/agent2/cayley-census/cubic/reader/check-B-fifth-report.md', encoding='utf-8').read(); assert re.search(r'26,?208, 13,?104, 4,?368,? (and )?1,?092', CH5), 'the fifth report does not give that series in these words'
'''
anchor = "f = lambda x: '{:,}'.format(int(x))\ntxt = f\"\"\"# Is 84 a law?"
old = '''Nor can the 49 be dropped: the statement is not true of all solvable groups. The page's plain reader saw it (outside what it was
asked): "The network of 259,308 points must come from a solvable group, because its size leaves room for nothing else. It is a filled
network with a multiple of 49, exactly the case (H) leaves open." 259,308 is 2^2 x 3^3 x 7^4; that a group of so many elements is
solvable follows from what is known of the orders of the groups that are not (taken on trust; I have not worked out the group's series
by a program).
'''
new = '''Nor can the 49 be dropped: the statement is not true of all solvable groups. The page's plain reader saw it first (outside what it
was asked): "The network of 259,308 points must come from a solvable group, because its size leaves room for nothing else. It is a filled
network with a multiple of 49, exactly the case (H) leaves open." At its next look it asked, rightly, that this should stand on a check
of the group and not on a reader's remark. `derived-series.py` works the series of derived subgroups out of a network's own file, by
the definition (the smallest normal subgroup that holds the commutators of a set of generators, found as a division of the points).
By its print-out the groups of three filled networks of the census write-up are solvable, and each has a multiple of 49 points:

| points | the derived series, by the number of elements | |
|---|---|---|
| {f(2352)} | {ds[2352][0]} | solvable |
| {f(57624)} | {ds[57624][0]} | solvable |
| {f(259308)} | {ds[259308][0]} | solvable |
| 336 (a filled graph of PGL(2,7)) | {ds[336][0]} | not solvable: it stalls |
| {f(2184)} (one of PGL(2,13)) | {ds[2184][0]} | not solvable |
| {f(5040)} (the making with reflections) | {ds[5040][0]} | not solvable |
| {f(26208)} | {ds[26208][0]} | not solvable |

The last line is the series that the checker found for that group at its fifth look, by its own programs; the lines for PGL(2,7) and
PGL(2,13) are what those groups must give. So filled Cayley graphs come from solvable groups too, the smallest that I know on 2,352
points (it is in the census), and for solvable groups the statement is sharp: one 7, none; two, some.
'''
old3 = "`lemma-on-filled.py` and its two print-outs;"; new3 = "`lemma-on-filled.py` and its two print-outs; `derived-series.py` and its print-out;"
for o in (anchor, old, old3): assert s.count(o) == 1, o[:60]
t = s.replace(anchor, add_code + anchor).replace(old, new).replace(old3, new3); ast.parse(t)
open(D + 'make-readme-sz8.before-derived.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('the derived series are in the maker')
