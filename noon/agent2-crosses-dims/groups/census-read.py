# census-read.py FILE : read the census table of cubic vertex-transitive graphs (Potocnik, Spiga and Verret; the Zenodo record 6576526, CC BY 4.0).
# The table's fields are divided by "|", and the graphs' short codes may hold that sign too; so each line is read from its RIGHT end: the list of
# neighbourhoods ("{ { 2, 3, 4 }, ... }") and, before it, nineteen plain fields.  Gives (order, index, is_cayley, girth, neighbour lists).
import re, sys
def rows(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        head = f.readline()
        assert head.startswith('id|default_cl|graph_order|data|name|clique_number|diameter|girth|is_arc_transitive|is_bipartite|is_cayley|'), head[:120]
        for line in f:
            k = line.rfind('|{ {')
            if k < 0 or not line.endswith('\n'): continue                      # a line cut off by the end of the part fetched
            left, rest = line[:k], line[k + 1:]
            j = rest.rfind('}|'); magma = rest[:j + 1] if j >= 0 else None
            if magma is None: continue
            fl = left.rsplit('|', 19)
            if len(fl) < 20: continue
            clique, diam, girth, arc, bip, cay = fl[1], fl[2], fl[3], fl[4], fl[5], fl[6]; idx = fl[19]
            nb = [[int(x) - 1 for x in grp.split(',')] for grp in re.findall(r'\{ ([0-9, ]+) \}', magma)]
            n = len(nb)
            if not all(len(r) == 3 for r in nb): continue
            yield n, int(idx), int(cay), int(girth), nb
if __name__ == '__main__':
    cnt = {}; last = 0; sorted_ok = True; tot = 0
    for n, idx, cay, girth, nb in rows(sys.argv[1]):
        assert all(v in nb[u] for v in range(n) for u in nb[v]), 'not symmetric'
        cnt.setdefault(n, [0, 0]); cnt[n][0] += 1; cnt[n][1] += cay; tot += 1
        if n < last: sorted_ok = False
        last = max(last, n)
    print('graphs read: %d; orders from %d to %d; in rising order of size: %s' % (tot, min(cnt), max(cnt), sorted_ok))
    print('orders that are multiples of 14 (graphs, of them Cayley): %s' % {n: tuple(v) for n, v in sorted(cnt.items()) if n % 14 == 0})
    print('the last three orders in the part: %s' % {n: tuple(cnt[n]) for n in sorted(cnt)[-3:]})
