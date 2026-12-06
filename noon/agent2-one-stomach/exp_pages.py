"""exp_pages.py -- for every experiment of the Edinburgh edition (1838): the printed page on which its heading stands, from the page heads in the
machine-read text (djvu.txt of the Internet Archive's item experimentsobser00beau), and the number n of that page's picture there (n = page + 23:
the table's page 292 is picture n315).  Writes experiment-pages.tsv.  Where the machine lost a heading, the experiment has no line."""
import re
L = open('/home/agent2/beaumont-data/ia/experimentsobser00beau/djvu.txt', encoding='utf-8', errors='replace').read().split('\n')
SER = [(1, 5374, 5620), (2, 5620, 7214), (3, 7214, 10162), (4, 10162, 11806)]
heads = []
for i, l in enumerate(L):
    m = re.match(r'^\s*(\d{3})\s+EXPERIMENTS', l, re.I) or re.match(r'^\s*(?:EXPERIMENTS|experiments)[^0-9]{0,40}?(\d{3})\s*$', l)
    if m and 120 <= int(m.group(1)) <= 300: heads.append((i, int(m.group(1))))
# keep the heads that rise in order
ok = []
for i, p in heads:
    if not ok or p > ok[-1][1]: ok.append((i, p))
print(len(heads), 'page heads read;', len(ok), 'kept in rising order; from page', ok[0][1], 'to', ok[-1][1])
def page_of(i):
    prev = [h for h in ok if h[0] <= i]; nxt = [h for h in ok if h[0] > i]
    return prev[-1][1] if prev else (nxt[0][1] - 1 if nxt else None)
out = []
for s, a, b in SER:
    for i in range(a - 1, b - 1):
        m = re.match(r'(?i)^\s*\S{0,2}xperi[a-z^]*\s+([0-9IlSQ]{1,3})\s*[.,]?', L[i])
        if m and re.search(r'\d', m.group(1).replace('IS', '18')): out.append((s, m.group(1).replace('IS', '18'), page_of(i), i + 1))
with open('/home/agent2/beaumont/experiment-pages.tsv', 'w', encoding='utf-8') as f:
    f.write('# series\texperiment (as the machine read its number)\tprinted page of the heading (1838)\tpicture n at the Internet Archive\tline of djvu.txt\n')
    for s, n, p, i in out: f.write('%d\t%s\t%s\t%s\t%d\n' % (s, n, p, p + 23 if p else '', i))
print(len(out), 'headings with a page')
want = ['4-2', '4-4', '4-20', '4-24', '4-18', '4-5', '3-21', '3-108', '2-43', '2-28', '2-40', '2-29', '4-34', '4-1', '4-17', '3-114', '4-27', '4-21', '4-35', '4-23', '2-45', '2-44', '3-3', '4-39']
d = {('%d-%s' % (s, n)): p for s, n, p, i in out}
print(' '.join('%s:p%s' % (w, d.get(w)) for w in want)); print(sorted(set(d[w] for w in want if d.get(w))))
