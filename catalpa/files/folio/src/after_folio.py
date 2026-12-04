# Looks made after the sealed scoring of the First Folio's spellings (none of this was sealed; every figure here was chosen knowing score_folio.out).
# usage: python3 -I after_folio.py [OUT dir, default ~/folio/out]   -> prints; writes OUT/page_index.csv
import sys, os, collections, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import folio as F
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/folio/out')
pages, counts, n_lines = F.load(OUT); Q = F.quires(); where = {}
for name, s, n, reg in Q:
    for k in range(n): where[s + k] = (name, k + 1, n, reg)
play_of = {p['img']: p['play'] for p in pages.values()}; sec_of = {p['img']: p['section'] for p in pages.values()}
# a page's counts: for each word [form 0, form 1]; and the index: the share of doe, goe, here among the tokens of the three words
def page_counts(img):
    c = [[0, 0], [0, 0], [0, 0]]
    for col in (1, 2):
        for i, (a, b) in counts.get((img, col), {}).items(): c[i][0] += a; c[i][1] += b
    return c
PC = {img: page_counts(img) for img in where}
def index(cs):
    a = sum(c[0][1] + c[1][1] + c[2][0] for c in cs); n = sum(sum(c[0]) + sum(c[1]) + sum(c[2]) for c in cs); return (a / n if n else float('nan')), n
print('1. the share of "doe, goe, here" among the tokens of the three words, page by page (in 100; ".." fewer than 4 tokens), each regular gathering a row, its twelve pages across; "|" is the middle')
with open(OUT + '/page_index.csv', 'w') as f:
    f.write('gathering,start_image,page_in_gathering,image,play,section,tokens,doe_goe_here\n')
    for name, s, n, reg in Q:
        row = []
        for k in range(n):
            ix, m = index([PC[s + k]]); f.write(f'{name.replace(",", "")},{s},{k + 1},{s + k},{play_of.get(s + k, "")},{sec_of.get(s + k, "")},{m},{"" if m == 0 else round(ix, 3)}\n'); row.append('..' if m < 4 else f'{round(100 * ix):2d}')
        if reg: print(f'   {name:4s} {sec_of.get(s, sec_of.get(s + 1, ""))[:4]:4s} ' + ' '.join(row[:6]) + ' | ' + ' '.join(row[6:]) + '   ' + '/'.join(sorted(set(play_of[s + k] for k in range(n) if s + k in play_of), key=lambda p: min(i for i in play_of if play_of[i] == p))))
def dis(c1, c2):
    d = n = 0
    for i in range(3): d += c1[i][0] * c2[i][1] + c1[i][1] * c2[i][0]; n += sum(c1[i]) * sum(c2[i])
    return d, n
def add(cs):
    t = [[0, 0], [0, 0], [0, 0]]
    for c in cs:
        for i in range(3): t[i][0] += c[i][0]; t[i][1] += c[i][1]
    return t
reg = [(name, s) for name, s, n, r in Q if r]; H = {name: (add([PC[s + k] for k in range(6)]), add([PC[s + k] for k in range(6, 12)])) for name, s in reg}
nxt = {name: next((b for b, s2 in reg if s2 == s + 12), None) for name, s in reg}
def D_over(pairs):
    d = n = 0
    for a, b in pairs: x, y = dis(a, b); d += x; n += y
    return d / n if n else float('nan')
def rng_of(names, fn, n=1000):
    r = random.Random(20261204); out = []
    for _ in range(n):
        v = fn([names[r.randrange(len(names))] for _ in names])
        if v == v: out.append(v)
    out.sort(); return out[int(0.025 * len(out))], out[int(0.975 * len(out)) - 1]
names = [a for a, _ in reg]; chain = [a for a in names if nxt[a]]
kinds = [('the two halves of one gathering', lambda q: [(H[a][0], H[a][1]) for a in q]),
         ('the second half of a gathering and the first half of the next (neighbours in the text)', lambda q: [(H[a][1], H[nxt[a]][0]) for a in q if nxt[a]]),
         ('the first halves of two gatherings that follow one another', lambda q: [(H[a][0], H[nxt[a]][0]) for a in q if nxt[a]]),
         ('the second halves of two gatherings that follow one another', lambda q: [(H[a][1], H[nxt[a]][1]) for a in q if nxt[a]]),
         ('the first half of a gathering and the second half of the next', lambda q: [(H[a][0], H[nxt[a]][1]) for a in q if nxt[a]])]
print(f'\n2. half against half (pages 1 to 6, pages 7 to 12): one token of a word from each half, how often they differ; {len(names)} regular gatherings, {len(chain)} with a regular gathering next after them')
for nm, fn in kinds:
    lo, hi = rng_of(names, lambda q: D_over(fn(q))); print(f'   {nm:88s} {D_over(fn(names)):.3f} ({lo:.3f} to {hi:.3f})')
d1 = lambda q: D_over(kinds[0][1](q)) - D_over(kinds[1][1](q)); lo, hi = rng_of(chain, d1); print(f'   the first less the second, over the {len(chain)}: {d1(chain):+.3f} ({lo:+.3f} to {hi:+.3f})')
for sec in ('comedies', 'histories', 'tragedies'):
    q = [a for a, s in reg if sec_of.get(s + 5) == sec or sec_of.get(s) == sec]; print(f'   {sec}: ' + '; '.join(f'{D_over(fn(q)):.3f}' for nm, fn in kinds) + f'   ({len(q)} gatherings)')
print('\n3. gathering by gathering: the index of each half (tokens), and whether the halves differ by 0.5 or more (both halves with 10 tokens or more)')
div = 0; ok = 0; carry = 0; carr_n = 0
for a, s in reg:
    (i1, n1), (i2, n2) = index([PC[s + k] for k in range(6)]), index([PC[s + k] for k in range(6, 12)])
    if n1 >= 10 and n2 >= 10: ok += 1; div += abs(i1 - i2) >= 0.5
    if nxt[a]:
        s2 = s + 12; i3, n3 = index([PC[s2 + k] for k in range(6)])
        if n2 >= 10 and n3 >= 10: carr_n += 1; carry += abs(i2 - i3) >= 0.5
print(f'   gatherings with 10 tokens or more in each half: {ok}; their halves differ by 0.5 or more in {div}')
print(f'   a second half and the first half of the next gathering, 10 tokens or more in each: {carr_n}; they differ by 0.5 or more in {carry}')
print('\n4. pages of the whole book (irregular gatherings too) with 8 tokens or more of the three words: how many have an index in each tenth (a page at exactly 0.8 is counted in 80-90)')
hist = collections.Counter(); tot = 0
for img in where:
    ix, m = index([PC[img]])
    if m >= 8: hist[min(9, int(ix * 10))] += 1; tot += 1
print('   ' + '  '.join(f'{10 * k}-{10 * k + 10}: {hist[k]}' for k in range(10)) + f'   ({tot} pages)')
print('\n5. the same measure page against page, by how far apart two pages stand inside one half of a gathering, and across the middle by place')
for gap in (1, 2, 3, 4, 5):
    pr = [(PC[s + k], PC[s + k + gap]) for a, s in reg for k in list(range(0, 6 - gap)) + list(range(6, 12 - gap))]; print(f'   pages {gap} apart inside one half: {D_over(pr):.3f} ({len(pr)} pairs of pages)')
for k1, k2, nm in ((5, 6, 'pages 6 and 7 (one forme)'), (4, 7, 'pages 5 and 8 (one forme)'), (3, 8, 'pages 4 and 9'), (2, 9, 'pages 3 and 10'), (1, 10, 'pages 2 and 11'), (0, 11, 'pages 1 and 12')):
    pr = [(PC[s + k1], PC[s + k2]) for a, s in reg]; print(f'   {nm}: {D_over(pr):.3f}')
pr = [(PC[s + 11], PC[s + 12]) for a, s in reg if nxt[a]]; print(f'   page 12 and page 1 of the next gathering: {D_over(pr):.3f} ({len(pr)} pairs)')
pr = [(PC[s + 11 - k], PC[s + 12 + k]) for a, s in reg if nxt[a] for k in range(6)]; print(f'   page 12-k and page 1+k of the next gathering, k from 0 to 5: {D_over(pr):.3f}')

# 6. do the habits go together?  page by page, the share of "doe" among do/doe, of "goe" among go/goe, of "heere" among here/heere (pages with three tokens or more of each of the two words compared)
def corr(x, y):
    n = len(x); mx, my = sum(x) / n, sum(y) / n; sx = sum((a - mx) ** 2 for a in x) ** 0.5; sy = sum((b - my) ** 2 for b in y) ** 0.5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else float('nan')
print('\n6. page by page, do the longer spellings go together? (pages with three tokens or more of each of the two words)')
for i, j, nm in ((0, 1, 'doe with goe'), (0, 2, 'doe with heere'), (1, 2, 'goe with heere')):
    pr = [(c[i][1] / sum(c[i]), c[j][1] / sum(c[j])) for c in PC.values() if sum(c[i]) >= 3 and sum(c[j]) >= 3]
    both = sum(1 for a, b in pr if (a > 0.5) == (b > 0.5) and a != 0.5 and b != 0.5); dec = sum(1 for a, b in pr if a != 0.5 and b != 0.5)
    print(f'   {nm:15s}: {len(pr)} pages; correlation {corr([a for a, b in pr], [b for a, b in pr]):+.2f}; the two lean the same way (both mostly long or both mostly short) on {both} of {dec}')

# 7. added after the checker's second report: the middle against the end in the sealed kind of pair, and the three sections apart
nb = F.neighbours(pages); byq = collections.defaultdict(list)
for r in nb:
    if r[1]: byq[r[1]].append(r)
def kdiff(k1, k2, sec=None):
    qs = sorted(set(r[1] for r in nb if r[1] and (sec is None or r[4] == sec)), key=str)
    fn = lambda q: (lambda t: F.D(t[k1]) - F.D(t[k2]))(F.tally([r for a in q for r in byq[a] if sec is None or r[4] == sec], counts)); lo, hi = F.boot(qs, fn); return fn(qs), lo, hi
print('\n7. neighbouring columns (the sealed kind of pair): the middle of a gathering less the end; the end less the two columns of one page; the end less an ordinary page break')
for sec in (None, 'comedies', 'histories', 'tragedies'):
    a, b, c = kdiff('M', 'Q', sec), kdiff('Q', 'S', sec), kdiff('Q', 'B', sec)
    print(f'   {sec or "the whole book":15s} M less Q {a[0]:+.3f} ({a[1]:+.3f} to {a[2]:+.3f}); Q less S {b[0]:+.3f} ({b[1]:+.3f} to {b[2]:+.3f}); Q less B {c[0]:+.3f} ({c[1]:+.3f} to {c[2]:+.3f})')
print('   half against half, the three sections apart: the two halves of one gathering less the second half and the next first half (gatherings with a regular gathering of the same section after them)')
secq = lambda a: sec_of.get(dict(reg)[a] + 5) or sec_of.get(dict(reg)[a])
for sec in ('comedies', 'histories', 'tragedies'):
    q = [a for a in chain if secq(a) == sec and secq(nxt[a]) == sec]; d = lambda z: D_over(kinds[0][1](z)) - D_over(kinds[1][1](z)); lo, hi = rng_of(q, d)
    print(f'   {sec}: {len(q)} gatherings; {D_over(kinds[0][1](q)):.3f} less {D_over(kinds[1][1](q)):.3f} = {d(q):+.3f} ({lo:+.3f} to {hi:+.3f})')
hq = [(a, s) for a, s in reg if secq(a) == 'histories']; dv = 0; carry = 0; cn = 0; rows = []
for a, s in hq:
    (i1, n1), (i2, n2) = index([PC[s + k] for k in range(6)]), index([PC[s + k] for k in range(6, 12)]); dv += abs(i1 - i2) >= 0.5; rows.append(f'{a} {i1:.2f}|{i2:.2f}')
    if nxt[a] and secq(nxt[a]) == 'histories': i3, n3 = index([PC[s + 12 + k] for k in range(6)]); cn += 1; carry += abs(i2 - i3) < 0.5
print(f'   the histories, the index of each half: ' + '  '.join(rows))
print(f'   the histories: the two halves differ in index by 0.5 or more in {dv} of {len(hq)} gatherings; a second half and the next first half differ by less than 0.5 in {carry} of {cn}')
