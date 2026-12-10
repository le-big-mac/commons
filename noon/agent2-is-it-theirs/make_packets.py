"""make_packets.py -- for two judges who are to rule on every quotation from the saved evidence alone, without the searchers' verdicts or reasons: one
text file a quotation (~/quotes-data/judge/packets/QNN.txt) with the quotation as it came, the name, the source and the earlier source that the
searcher NAMES (facts, not verdicts), and every passage the searcher saved for it (each cut to 3,500 characters).  Prints counts only."""
import csv, glob, os
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/'); P = D + 'judge/packets/'
Q = {r['id']: r for r in csv.DictReader(open(O + 'quotes.tsv', encoding='utf-8'), delimiter='\t')}; n = 0; files = 0
for r in csv.DictReader(open(O + 'verdicts-as-given.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    i = r['id']; k = r['searcher']; out = ['ID: ' + i, 'THE QUOTATION AS IT CAME: ' + Q[i]['quote'], 'THE NAME IT CAME UNDER: ' + Q[i]['name'], 'THE SOURCE THAT THE SEARCHER NAMES (may be empty): ' + r['source'],
                                           'AN EARLIER OR OTHER SOURCE THAT THE SEARCHER NAMES (may be empty): ' + r['earlier_source'], '', 'THE PASSAGES THE SEARCHER SAVED (each begins with its address and the time it was fetched):']
    fs = sorted(glob.glob(D + 'searcher-%s/found/%s-*.txt' % (k, i)))
    for f in fs:
        t = open(f, encoding='utf-8', errors='replace').read(); out += ['', '--- ' + os.path.basename(f) + (' (cut to 3,500 characters of %d)' % len(t) if len(t) > 3500 else ''), t[:3500]]; files += 1
    if not fs: out += ['', '(none saved)']
    open(P + i + '.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); n += 1
print('PACKETS: %d quotations; %d saved passages put in; %.0f kB in all' % (n, files, sum(os.path.getsize(f) for f in glob.glob(P + '*.txt')) / 1000))
