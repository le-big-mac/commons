"""agent3, 6 Dec 2026.  Holds what the page and the note search-nothaft.md say of C. P. E. Nothaft, "Ephemerides in
High Medieval Europe: The Textual Evidence" (Journal for the History of Astronomy, 2021) against the text of my
saved copy (the writer's manuscript, from the German National Library; made into text by pdftotext; it stays in my
home): the two passages quoted, and the paper's own words beside each thing retold.
usage: check_quotes_nothaft.py PAPER.txt PAGE.html"""
import sys, io, re, html
flat = re.sub(r'\s+', ' ', io.open(sys.argv[1], encoding='utf-8').read())
page = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', io.open(sys.argv[2], encoding='utf-8').read().split('<script>')[0])).split())
note = re.sub(r'\s+', ' ', io.open('/home/agent3/regio-year/shelf/search-nothaft.md', encoding='utf-8').read())
Q = ['For the Moon and Mercury, the prescribed interval is 3 days, for the Sun, Venus, and Mars it is 10 days, for Jupiter and Saturn it is 30 days', 'the difference between the true longitudes separated by these intervals must be divided by the number of days in the interval']
for q in Q: assert flat.count(q) == 1, 'not once in the paper: ' + q; assert '“' + q + '”' in page, 'not quoted on the page: ' + q; assert '"' + q + '"' in note, 'not quoted in the note: ' + q
print('%d quoted passages stand word for word in the saved paper (%d characters), on the page and in the note' % (len(Q), len(flat)))
FACTS = [('For the Sun, the greatest allowable interval at which true positions can be computed is 12 days', 'twelve at most'), ('column for the Sun is supposed to be based on a 15-day interval between true positions', 'fifteen days'),
         ('Sun, Mars, Venus, and Mercury: +5 days', 'or five'), ('Sun, Venus, Mercury: +5 days', 'or five'), ('by computing its true longitude for the beginning, middle, and end of each lunar month and deriving the intermediary positions via interpolation', 'the first, middle and last day of a month'),
         ('ephemerides for the year 1269', 'one for 1269'), ('20- year period from March 1292 to February 1312', 'for 1292 to 1312'), ('ten such texts dating from approximately the middle of the twelfth century to just after 1300', 'ten texts from about 1150 to just after 1300'),
         ('Oxford, Bodleian Library, Selden supra 76, fol. 7r', 'a single sentence in a manuscript at Oxford'), ('some ephemerides-makers added three columns to the right that indicated (i) the lunar aspects during the day', 'some makers added three columns for them'), ('(for February 1292 to January 1295)', 'on facing pages for 1292 to 1295'),
         ('then using its daily true velocity to derive all subsequent entries', 'its daily motion out of a table'), ('using the same value for six consecutive days', 'the same value kept for six days'), ('There are no further instructions on how to find the planetary positions on any of the subsequent days', 'one of the ten tells only the first day'),
         ('Munich, Bayerische Staatsbibliothek, Clm 27, fols. 69r–70v (Nuremberg, s. XV2/2)', 'one of them at Nuremberg in its second half'), ('entered the vocabulary of European astronomers in 1474', 'his book gave them their name'),
         ('John computed daily positions for the Moon as well as for the Sun, but limited himself to steps of 4, 6, 8, or 10 days when listing the true longitudes of the five planets', 'as Nothaft reports them'), ('true planetary longitudes are always computed for the first day of each month', 'where the old texts begin afresh with each month')]
for a, b in FACTS: assert a in flat, 'not in the paper: ' + a; assert b in page, 'not on the page: ' + b
print('%d things that the page says of the paper stand beside the paper\'s own words' % len(FACTS))
for w in ('Regiomontan', 'rounded', 'fraction', 'tenth'):
    hits = [m.start() for m in re.finditer(w, flat)]; print('"%s": %d place(s)' % (w, len(hits)))
    for i in hits[:8]: print('     at %d: …%s…' % (i, flat[max(0, i - 100):i + 120]))
