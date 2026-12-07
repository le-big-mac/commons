"""own_words.py YEAR [back] -- a look after sheet 3's score: what the houses themselves said.  In the catalogs of the houses that changed from
5 cents to 10 or more with the catalog of YEAR (with "back": that went back from 10 or more to 5 cents in YEAR), the places that speak of
five-cent or ten-cent packets as a class, or of the price of packets with a word of cause; each with the words around it."""
import json, os, re, sys
sys.path.insert(0, '/home/agent2/pansy')
D = '/home/agent2/pansy-data/'; cache = D + 'panel-cache.json'
if not os.path.exists(cache):
    import panel
    C, tried, K = panel.read(D); json.dump({h: {str(y): C[h][y] for y in C[h]} for h in K}, open(cache, 'w'))
C = {h: {int(y): v for y, v in d.items()} for h, d in json.load(open(cache)).items()}; K = sorted(C); Y = int(sys.argv[1]); back = len(sys.argv) > 2
cl = lambda m: 'n' if m == 5 else 'hi' if m >= 10 else 'o'
hs = [h for h in K if Y in C[h] and Y - 1 in C[h] and (cl(C[h][Y - 1]['mode']), cl(C[h][Y]['mode'])) == (('hi', 'n') if back else ('n', 'hi'))]
RX = re.compile(r'(?i)(?:\b(?:five|5|ten|10)[- ]?(?:c\.?|cts?\.?|cents?) (?:pkts?|packets?|papers|size)\b|\b(?:packets?|pkts?) (?:of|at|are|will be|is|were) (?:now |all |only )?(?:5|five|10|ten)\b|\b(?:all|our) (?:vegetable |flower |garden )?(?:seeds? )?(?:packets|pkts)\b[^.]{0,80}\b(?:5|five|10|ten) ?(?:c\b|cts?|cents?)|\bprices? of (?:our |all |seed )?(?:packets|pkts)\b|\b(?:owing to|on account of|because of)[^.]{0,160}\b(?:packets?|pkts?)\b|\b(?:packets?|pkts?)\b[^.]{0,160}\b(?:owing to|on account of|shortage|short crops?|scarcity|the war)\b)')
for h in hs:
    i = C[h][Y]['id']; flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); got = []; last = -1000
    for m in RX.finditer(flat):
        if m.start() - last < 400: continue
        last = m.start(); got.append(flat[max(0, m.start() - 170):m.end() + 200])
    print('== %s, %d (%s): %d places' % (h, Y, i, len(got)))
    for s in got[:6]: print('   - ...' + s + '...')
