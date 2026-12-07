"""check-quotes.py [README.md] -- the write-up's and the page's quotations held against the saved texts they come from, by program: each must stand
in its source and in the write-up or the page's sources.  Texts are compared with white space made one blank, typographic quotation marks and
apostrophes made plain, and capitals ignored.  Farmer Seed's sentences were read by me on the pictures of the two pages; here they are also
held against the machine's text of the two catalogs where the machine read them rightly, and the places where it did not are named (the
catalogs' texts are the Internet Archive's and are not published with the study)."""
import os, re, sys
U = '/home/agent2/pansy/'; X = '/home/agent2/pansy-data/text/'
def norm(s): return re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('¼', '1/4')).lower()
R = norm(open(sys.argv[1] if len(sys.argv) > 1 else U + 'README.md', encoding='utf-8').read())
PG = norm(''.join(open(U + 'page/' + f, encoding='utf-8').read() for f in ('core.js', 'page.src.html', 'folds.src.md')))
WK = U + 'who-knows/who-knows-report.md'; W25 = U + 'who-knows/why-1925-report.md'; L24 = X + 'livingstonsseeda1924livi.txt'; L25 = X + 'livingstonsseeda1925livi.txt'; F19 = X + 'CAT31300772.txt'; F20 = X + 'CAT31303759.txt'
Q = [('All the leading seedsmen have been increasing their charges for seed packets, and this year some of them have gone still higher. They have practically no 5 cent packets', WK, 'readme'),
     ('have practically no 5 cent packets', WK, 'page'),
     ('The Real Thing: Nominal Price Rigidity of the Nickel Coke, 1886-1959', WK, 'readme'),
     ('We are withdrawing all previous discounts on packets and ounces, and hereafter will list all our seeds at the following net prices', F19, 'both'),
     ('This, however, does not mean that we are not giving as much seed for the money as we did last season.', F20, 'both'),
     ('gone back to 5c packets', F20, 'both'),
     ('A mammoth green sort of the best quality', F19, 'readme'), ('A mammoth green sort of the best quality', F20, 'readme'),
     ('Packet 10c, oz. 15c, 1/4 lb. 25c, lb. 60c, prepaid.', None, 'both'), ('Pkt. 5c, oz. 10c, 1/4 lb. 20c, lb. 50c, prepaid.', None, 'both'),          # read on the pages' pictures; the machine has "'4 lb." and the like for the quarter
     ('Three 10c packets, your choice, for 25c, postpaid.', None, 'readme'),          # read on the page's picture; the machine has "lor 25c"
     ('Your attention is called to the fact that we have gone back to 5c packets.', None, 'both'),          # read on the page's picture; the machine has "Is called"
     ('Altho labor and other items are much higher, we are able to give better values than we have for years previous.', None, 'readme'),          # the machine has "Items"
     # the searcher's report on 1925 and on 1918 to 1920 (its readings)
     ('We have discontinued the 5c packet on vegetable and flower seeds — owing to the increased cost of everything that goes to make up a packet of seeds. Our 10c packets contain twice as much seed and some of them three or four times as much as many 5c packets.', W25, 'readme'),
     ('Most of my packet seeds are now 5 cents instead of 10 cents', W25, 'readme'), ('I have not raised the price of packet seeds for the reason that we put them up by machines now', W25, 'readme'), ('we are coming back to the 5c packet', W25, 'readme'),
     ('are said to be offering mostly retail seed packets on a basis of 10 cents each and over', W25, 'readme'), ('At least four leading western packet commission houses', W25, 'readme'), ('retailing vegetable packets at five cents each', W25, 'readme'),
     ('give a liberal size packet for the in- creased price, say 10 cents, and omit all five-cent packets', W25, None), ('led in a discussion of the', W25, 'readme'),
     ('two packets for 15 cents', W25, 'readme'), ('tentatively accepted', W25, 'readme'),
     ('The growing season of 1918 has been very unfavorable for the production of seeds, hence there is a general shortage on nearly all varieties of vegetable seeds.', X + 'CAT31302537.txt', 'both'), ('at this date, December 1, 1918, we have only received part of our seeds', None, 'readme'),          # the machine has "December( 1, 1918"
     ('Both varieties: Pkt., 2 for 15c; oz., 15c; 2 oz., 25c;', X + 'CAT31302537.txt', 'readme'), ('2 for 15c', X + 'CAT31302537.txt', 'both'),
     # Schwill's page, found by the searcher (whose report quotes parts of it from the machine's text) and read by me on the page's picture
     ('THE DIME PACKET and Why the Price Advanced', W25, 'both'), ('Owing to regrettable conditions, we have been compelled to discontinue this five-cent packet altogether and have established the dime size instead.', W25, None),
     ('Due to crop failures and similar troubles the 1925 prices of all seeds are higher than ever before in history. And, if we continued to price our packets at five cents we couldn\'t give you enough seed to fill up a lonesome corner.', W25, 'readme'),
     ('We\'re not alone in this move. Practically every large concern in the country is doing likewise.', W25, 'readme'),
     ('It died a natural death and has been buried beside the nickel movie, the nickel carfare, the nickel ice cream soda and the five-cent Clear Havana.', None, 'readme'), ('died a natural death and has been buried beside the nickel movie, the nickel carfare, the nickel ice cream soda and the five-cent Clear Havana', None, 'both'),          # read on the page's picture only: the searcher's report does not quote this sentence
     ('By experimenting we found that we could give you the same amount of seed in one packet, for a dime, that you might get in three others for fifteen cents.', None, 'readme'),          # the report quotes its second half
     ('we could give you the same amount of seed in one packet, for a dime, that you might get in three others for fifteen cents', W25, 'readme'),
     # Livingston's cucumber, read on the two pages' pictures, and in the machine's text of both catalogs
     ('makes a good pickle, used extensively for growing under glass', L24, 'readme'), ('makes a good pickle, used extensively for growing under glass', L25, None),
     ('Pkt. 10 cts., oz. 15 cts.', L25, 'both'), ('Pkt. 5 cts., oz. 15 cts.', None, 'both'),          # the machine reads the catalog of 1924 as "Pkt. 5cts.,oz. 15cts."
     ('five cents the commonest in more than half of the catalogs in every year from 1900 to 1914', None, 'readme'),
     ('5¢ pkt., 30¢ oz.', U + 'check/class-check-report.md', 'both'), ('Pkt. 5c; Jumbo pkt. 10c', WK, 'readme'), ('3 pkts. for 25 cts.', WK, 'readme')]
bad = 0
for q, f, where in Q:
    if f and norm(q) not in norm(open(f, encoding='utf-8', errors='replace').read()): bad += 1; print('NOT IN ITS SOURCE: %s  (%s)' % (q[:70], f.split('/')[-1]))
    if where in ('readme', 'both') and norm(q) not in R: bad += 1; print('NOT IN THE WRITE-UP: %s' % q[:70])
    if where in ('page', 'both') and len(sys.argv) == 1 and norm(q) not in PG: bad += 1; print('NOT ON THE PAGE: %s' % q[:70])
# the machine's own readings of the passages read on the pictures: they must be there in the machine's form, so that the reader of this file can see how far the two agree
M = [(L24, r'Pkt\. ?5 ?cts\., ?oz\. ?15 ?cts\.'), (F19, r'Three 10c packets, your choice, .or 25c, postpaid'), (F20, r'Your attention .s called to the fact that we have gone back to 5c packets'), (F19, r'CONOVER.S COLOSSAL— A mammoth green sort of the best quality\. Packet 10c, oz\. 15c, .{1,3} lb\. 25c, lb\. 60c, prepaid'), (F20, r'CONOVER.S COLOSS ?AL— A mammoth green sort of the best quality\. Pkt\. 5c, oz\. \*? ?10c, .{1,3} lb\. 20c, lb\. 50c, prepaid'), (F20, r'Altho labor and other .tems are much higher, we are able to give better values than we have for years previous')]
for f, rx in M:
    if os.path.exists(f) and not re.search(rx, re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read())): bad += 1; print('NOT IN THE MACHINE\'S TEXT EVEN LOOSELY: ' + rx)
print('CHECK OF THE QUOTATIONS: %d quotations, %d of the machine\'s readings, %d faults' % (len(Q), len(M), bad)); sys.exit(1 if bad else 0)
