"""fetch-books.py SET OUT.json [CORPUS] -- the yearly series (1800 to 2019) of every fragment of a set, from Google Books; one phrase a
request, five seconds apart, answers kept on disk.  SET: fowler (the nineteen), pilot (the five pilot pairs), or a CSV of a wider
list with columns right_frags and wrong_frags (fragments separated by |).  It prints nothing about the counts."""
import sys, os, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ngram, fowler19
which, out = sys.argv[1], sys.argv[2]; corpus = sys.argv[3] if len(sys.argv) > 3 else 'en-2019'
if which == 'fowler': frags = [f for p in fowler19.PAIRS for f in p[4] + p[5]]
elif which == 'pilot': frags = [f for p in fowler19.PILOT for f in p[1] + p[2]]
else: frags = [f for r in csv.DictReader(open(which, encoding='utf-8')) for f in (r['right_frags'] + '|' + r['wrong_frags']).split('|') if f]
S = ngram.series(frags, corpus=corpus)
json.dump(S, open(out, 'w'))
print('%d fragments fetched from %s and written to %s (no count printed)' % (len(S), corpus, out))
