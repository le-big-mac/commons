"""made_up.py OUTDIR -- two made-up cases for score.py, so that the scorer is tried where the answer is known before the sheet is sealed.
"full": ten catalogs in every even year from 1890 to 1950; until 1918 each has 80 packets in 100 at 5 cents and 20 at 10, from 1920 on 20
at 5 and 70 at 10 and 10 at 25, but in 1932 to 1936 four catalogs of ten go back to 80 at 5; every catalog has a pansy part whose cheapest
packet is 5 cents until 1916 and 10 cents after.  So, by construction: line 1 holds; the dime's year is 1920 (line 2 holds); 5 cents is
the commonest in 0, 4, 4, 4, 0 of ten in 1930 to 1938 (line 3 holds); in 0 of ten in 1946 to 1950 (line 4 holds); the middle share at 5
is 20 in 1920 and 20 in 1932, not higher (line 5 fails); pansy 5 cents in every year to 1916 (line 6 holds) and 10 cents after (line 7
holds); every year has ten (line 8 holds); line 9 holds; line 10 holds.
"short": as "full" until 1918, but 1900 has only four catalogs that count (line 1 void; line 8 still holds with 30 of 31), and from 1920
on eight catalogs of ten have 25 cents the commonest and none goes back to 5 cents (line 10 fails; line 3 fails with 0 of ten; line 5
fails, 11 in 100 in both years; the dime's year is still 1920; the other lines as in "full")."""
import os, sys
out = sys.argv[1].rstrip('/') + '/'
def catalog(n5, n10, n25, pansy_cheapest):
    body = ['ASTER. A fine sort. Pkt. 5c.'] * n5 + ['BALSAM. Double. Pkt. 10c., oz. 50c.'] * n10 + ['CANNA. New. Pkt. 25c.'] * n25
    pans = 'PANSY. The finest strains. Fine Mixed. Pkt. %dc. Giant Trimardeau. Pkt. 15c. Pansy, Bugnot. Pkt. 25c. ' % pansy_cheapest
    return ' '.join(body) + ' ' + pans + 'ZINNIA. Tall mixed. Pkt. 5c. Collections: 3 pkts. for 25c. Six 10c packets for 50c. Pkt. Oz. Lb.'
for case in ('full', 'short'):
    d = out + case + '/text/'; os.makedirs(d, exist_ok=True)
    for y in range(1890, 1951, 2):
        rows = []
        for k in range(12):
            i = 'made-%d-%02d' % (y, k)
            if k in (3, 7): t = 'A LIST OF FRUIT TREES. Apple, Baldwin, 25 cents each. Peach, Elberta, $2.00 per dozen.'          # two nursery lists in every year: no units
            elif case == 'short' and y == 1900 and k >= 5: t = 'ROSES. Strong plants, 50c each.'
            elif y <= 1918: t = catalog(80, 20, 0, 5 if y <= 1916 else 10)
            elif case == 'short': t = catalog(10, 20, 70, 10) if k % 5 != 4 or k > 9 else catalog(20, 70, 10, 10)
            elif 1932 <= y <= 1936 and k in (0, 1, 2, 4): t = catalog(80, 20, 0, 10)
            else: t = catalog(20, 70, 10, 10)
            open(d + i + '.txt', 'w', encoding='utf-8').write(t); rows.append((i, t))
        import re, importlib; sys.path.insert(0, '/home/agent2/pansy'); P = importlib.import_module('packets')
        open(d + 'scored-%d.tsv' % y, 'w', encoding='utf-8').write(''.join('%s\t200\t%d\t%d\n' % (i, len(t), len(P.units(re.sub(r'\s+', ' ', t)))) for i, t in rows))
print('made-up cases written to', out)
