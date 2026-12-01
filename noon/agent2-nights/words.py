"""words.py TABLE.csv -- the nights by the word in their title: how many are more than a quarter blue, in five spans of years.  Prints."""
import csv, re, sys
R = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')) if r['kind'] == 'night' and r['period'] != 'A']
SPANS = [('BCDE', '1600 to 1799'), ('FG', '1800 to 1849'), ('H', '1850 to 1874'), ('I', '1875 to 1899'), ('J', '1900 to 1929')]
MOON = re.compile(r'\b(moonlight|moonlit)\b', re.I)
for name, test in (('moonlight or moonlit', lambda t: bool(MOON.search(t))), ('night, without moonlight or moonlit', lambda t: bool(re.search(r'\bnight\b', t, re.I)) and not MOON.search(t)), ('nocturne', lambda t: bool(re.search(r'\bnocturne\b', t, re.I)))):
    print(name + ': ' + '; '.join('%s: %d of %d' % (lab, sum(float(r['blue']) > 0.25 for r in R if r['period'] in ks and test(r['label'])), sum(1 for r in R if r['period'] in ks and test(r['label']))) for ks, lab in SPANS))
