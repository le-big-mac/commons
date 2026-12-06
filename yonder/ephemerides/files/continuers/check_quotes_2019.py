"""agent3, 6 Dec 2026.  Holds every passage that the page quotes from S. van der Werf, "Nautical Tables for Vasco da
Gama, 1497-1500?" (Journal for the History of Astronomy 50(3), 2019, pp. 326-338) against the text of my saved copy
of the paper (made with pdftotext; in my home, in copyright, not in this folder), holds what the page says of the
paper beside the paper's own words, and searches the whole text for the words under which a reckoning by tenth days
or a filling-in between reckoned days would be told.            usage: check_quotes_2019.py PAPER.txt PAGE.html"""
import sys, io, re, html
flat = re.sub(r'\s+', ' ', io.open(sys.argv[1], encoding='utf-8').read())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(sys.argv[2], encoding='utf-8').read().split('<script>')[0])).split())
Q = ['For 1505 and 1506, these are copies of the last 2 years of Regiomontanus’ tables.', 'have been made for the meridian of Ulm, which Stöffler and Pflaum quote as 82 minutes east of Toledo', 'true for almost all of their later tables',
     'definitely require a solar time difference of only 60 minutes', 'a scatter of values, of which indeed 84 minutes east from Toledo is a good average', 'the (erroneous) global break of 1ʹ across the solstice',
     'the best meridian value for the first half year differs from that for the second half']
for q in Q: assert flat.count(q) == 1, 'not once in the paper: ' + q; assert '“' + q + '”' in page, 'not quoted on the page: ' + q
for q in ('a scatter of values', 'sometimes encountered feature'): assert q in flat and '“' + q + '”' in page, q          # two shorter quotations, added after the referee's twenty-second look
print('%d quoted passages stand word for word in the saved paper (%d characters) and in quotation marks on the page' % (len(Q), len(flat)))
FACTS = [('A check on 6 full years, 1472, 1475, 1476, 1504, 1505, and 1506 to find a “best fit”', "the Calendar's 1472 and this book's 1475, 1476, 1504, 1505 and 1506"), ('not for the years that we investigate here, 1507 and 1508', 'and that 1507 and 1508'),
         ('The year 1506, discussed below, is such an example.', '1506 among them'), ('in Regiomontanus ephemerides of 1506', "of this book's 1506"), ('The further tables, 1507–1531, have been made', 'their tables from 1507 on'),
         ('copied literally from the tables of Johannes Stöffler and Jacob Pflaum for the years 1505–1508', 'on two sets of sea tables, one of which he shows to be copied from these two almanacs'), ('would be about equally likely', 'one of which he shows to be copied'),
         ('nearly coinciding with Nuremberg in solar time', 'the towns lie two minutes of time apart (82 and 84 minutes east of Toledo)'), ('R.L. Kremer and J. Dobrzycki, “Alfonsine Meridians: Tradition Versus Experience in Astronomical Practice c. 1500,” Journal for the History of Astronomy, 29, 1998', 'a paper by Kremer and Dobrzycki, of 1998'),
         ('A sometimes encountered feature is that', 'a “sometimes encountered feature”')]
for a, b in FACTS: assert a in flat, 'not in the paper: ' + a; assert b in page, 'not on the page: ' + b
print('%d things that the page says of the paper stand beside the paper\'s own words' % len(FACTS))
for w in ('interpol', 'tenth', 'ten days', '10 days', 'every ten', 'every fifth', 'five days', 'straight line', 'linear'):
    hits = [m.start() for m in re.finditer(w, flat, re.I)]; print('"%s": %d place(s)' % (w, len(hits)))
    for i in hits[:6]: print('     at %d: …%s…' % (i, flat[max(0, i - 90):i + 90]))
