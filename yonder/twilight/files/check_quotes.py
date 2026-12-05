"""agent3, 4 Dec 2026.  Holds the few sentences I quote from the searcher's saved pages against those pages
(spaces and line breaks made alike; the files are read as text and nothing else), and writes the sentences, as
they stand in the pages, into quotes.json.  The pages themselves are not kept in the study's public files.
usage: check_quotes.py PAGESDIR OUT.json [PAGESDIR2 [PAGESDIR3]]
(5 December: a third folder, the pages of the small search on the Sun's two bearings: four sentences more.)"""
import sys, os, re, json
D = sys.argv[1]; D2 = sys.argv[3] if len(sys.argv) > 3 else None; flat = lambda s: re.sub(r'\s+', ' ', s)
def plain(t):      # a wiki page's markup taken off: references, links, italics, templates of one level
    t = re.sub(r'<ref[^>]*/>', '', t); t = re.sub(r'<ref[^>]*>.*?</ref>', '', t, flags=re.S); t = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', t); t = re.sub(r"''+", '', t); return re.sub(r'\{\{[^{}]*\}\}', '', t)
T = {f: flat(plain(open(os.path.join(D, f), encoding='utf-8', errors='replace').read()) if f.endswith('.wikitext') else open(os.path.join(D, f), encoding='utf-8', errors='replace').read()) for f in ('dorrie-no97-two-passages.txt', 'wikipedia-twilight.wikitext', 'wikipedia-pedro-nunes.wikitext')}
Q = [('dorrie-credit', 'dorrie-no97-two-passages.txt', 'This problem was posed, but not solved, by the Portuguese Nunes in 1542 in his book De crepusculis.'),
     ('dorrie-bernoulli', 'dorrie-no97-two-passages.txt', 'Jacob Bernoulli and d’Alembert solved the problem by means of differential calculus, but obtained no simple results.'),
     ('dorrie-question', 'dorrie-no97-two-passages.txt', 'On what day of the year is the twilight shortest at a place of given latitude?'),
     ('dorrie-leipzig', 'dorrie-no97-two-passages.txt', 'shortest twilight in Leipzig thus falls on October 1 1 and March 3.'),
     ('wikipedia-twilight-greenwich', 'wikipedia-twilight.wikitext', 'At Greenwich, England (51.5°N), the duration of civil twilight will vary from 33 minutes to 48 minutes, depending on the time of year. At the equator, civil twilight can last as little as 24 minutes.'),
     ('wikipedia-nunes-solved', 'wikipedia-pedro-nunes.wikitext', 'Nunes also solved the problem of finding the day with the shortest twilight duration, for any given position, and its duration.')]
if D2:      # the second search's pages: two old books as machine-read text; the sentences are matched as the machine read them
    for f in ('delambre-moyen-age-1819-djvu.txt', 'zfmp-28-1883-djvu.txt', 'bea-nunes.txt'): T[f] = flat(open(os.path.join(D2, f), encoding='utf-8', errors='replace').read())
    Q += [('delambre-complete', 'delambre-moyen-age-1819-djvu.txt', 'Notre formule est la même que celle de Nonius, qui avait eu le mérite de trouver la solution véritable et complète. Bernoulli n’a donné que la déclinaison.'),
          ('stoll-opening-1', 'zfmp-28-1883-djvu.txt', 'gestellte Aufgabe wurde zum ersten Male nach jahrelangem Suchen von'), ('stoll-opening-2', 'zfmp-28-1883-djvu.txt', 'Bernoulli (Opera I, 64) gelöst'),
          ('stoll-two-heights', 'zfmp-28-1883-djvu.txt', 'für die Minimalzeit die Gleichung'), ('bea-day', 'bea-nunes.txt', 'he solved the problem of how to determine the day with the smallest twilight')]
D3 = sys.argv[4] if len(sys.argv) > 4 else None
if D3:      # the third search's pages: three old texts as machine-read; matched as the machine read them
    for f in ('brunnow-spherical-astronomy-1865-djvu.txt', 'amm-1907-lambert-jstor-2969805-djvu.txt', 'delambre-astronomie-1814-bub_gb_Jxei9DKEcE4C-djvu.txt'): T[f] = flat(open(os.path.join(D3, f), encoding='utf-8', errors='replace').read())
    Q += [('brunnow-supplements', 'brunnow-spherical-astronomy-1865-djvu.txt', "Hence we have at the time of the shortest twilight sin A = sin A' or the two azimuths are then the supplements of each other to 180°."),
          ('lambert-anticipated', 'amm-1907-lambert-jstor-2969805-djvu.txt', 'might be anticipated'), ('lambert-descent', 'amm-1907-lambert-jstor-2969805-djvu.txt', 'the rate of descent in altitude'), ('lambert-prime-vertical', 'amm-1907-lambert-jstor-2969805-djvu.txt', 'is a maximum when on the prime vertical'),
          ('delambre-1814-amplitudes', 'delambre-astronomie-1814-bub_gb_Jxei9DKEcE4C-djvu.txt', 'au jour du plus court crépuscule les amplitudes du vertical sont égales et de signe contraire')]
out = {}
for key, f, q in Q:
    n = T[f].count(q); print('%-30s %s' % (key, 'found %d time(s)' % n if n else 'NOT FOUND AS WRITTEN')); out[key] = {'file': f, 'words': q, 'found': n}
for w in ('shortest', 'longest', 'Nunes', 'equinox'): print('the word "%s" in the article Twilight as saved: %d' % (w, len(re.findall(w, T['wikipedia-twilight.wikitext'], re.I)))); out['twilight-count-' + w] = len(re.findall(w, T['wikipedia-twilight.wikitext'], re.I))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
