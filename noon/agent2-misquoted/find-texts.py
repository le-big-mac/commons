"""find-texts.py -- asks the Internet Archive's catalogue for one freely readable scan of each work the nineteen sayings come from
(paced by ia.py); prints the first ten answers of each query: identifier | year | title.  Answers kept in ~/quote-data/texts/."""
import sys, os, json, urllib.parse
sys.path.insert(0, os.path.expanduser('~/wear'))
import ia
Q = {'shakespeare': 'title:("works of William Shakespeare") AND mediatype:texts AND date:[1860-01-01 TO 1915-12-31] AND scanner:(scribe* OR ias* OR rich* OR iala* OR uoft*)',
     'bible': 'title:("Holy Bible" AND "authorized") AND mediatype:texts AND date:[1800-01-01 TO 1915-12-31] AND scanner:(scribe* OR ias* OR rich* OR iala* OR uoft*)',
     'milton': 'title:("poetical works of John Milton") AND mediatype:texts AND date:[1800-01-01 TO 1915-12-31] AND scanner:(scribe* OR ias* OR rich* OR iala* OR uoft*)',
     'goldsmith': 'title:("deserted village") AND creator:(Goldsmith) AND mediatype:texts AND date:[1800-01-01 TO 1915-12-31] AND scanner:(scribe* OR ias* OR rich* OR iala* OR uoft*)',
     'butler': 'title:(Hudibras) AND creator:(Butler) AND mediatype:texts AND date:[1700-01-01 TO 1915-12-31] AND scanner:(scribe* OR ias* OR rich* OR iala* OR uoft*)',
     'prior': 'title:("poetical works of Matthew Prior") AND mediatype:texts AND date:[1700-01-01 TO 1915-12-31]',
     'lee': 'title:("rival queens") AND creator:(Lee) AND mediatype:texts AND date:[1670-01-01 TO 1915-12-31]'}
for k, q in Q.items():
    out = os.path.expanduser('~/quote-data/texts/find-%s.json' % k)
    if not os.path.exists(out):
        url = 'https://archive.org/advancedsearch.php?q=' + urllib.parse.quote(q) + '&fl[]=identifier&fl[]=title&fl[]=year&fl[]=downloads&sort[]=downloads+desc&rows=10&output=json'
        c = ia.get(url, out)
        if c != 200: print(k, 'catalogue', c); continue
    docs = json.load(open(out))['response']['docs']
    print('==', k, len(docs))
    for d in docs: print('   %s | %s | %s' % (d.get('identifier'), d.get('year'), str(d.get('title'))[:80]))
