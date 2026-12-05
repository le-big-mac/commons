"""search.py OUTDIR -- ask the two collections for the phrases below and keep every answer as it came (one JSON file for each phrase and page).
(1) The Internet Archive's full-text search of its scanned texts: each line of IA is one asking, every part in quotation marks must stand in
    the text; up to three pages of 100 hits each.
(2) The Library of Congress's newspapers (Chronicling America), 1789 to 1963: each line of LOC is asked as a phrase or as words that must all
    stand on the page; up to three pages of 80.
Polite: one request at a time, a pause between, a plain client name.  It reads nothing and judges nothing: candidates.py does that."""
import json, os, re, subprocess, sys, time, urllib.parse
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
IA = ['"second dog watch" "one bell" "half-past six"', '"last dog watch" "one bell"', '"dog watch" "one bell" "instead of five"', '"dog-watch" "little one bell"', '"one bell" "half-past six" "eight bells" "dog watch"',
      '"five bells" "dog watch" "Nore"', '"five bells" "mutiny at the Nore"', '"five bells" "second dog watch" "mutiny"', '"five bells" "last dog watch" "mutiny"', '"one bell" "dog watch" "mutiny" "signal"', '"dog watches" "Nore" "signal for the mutiny" "bells"']
LOC = [('PHRASE', 'five bells in the dog watch'), ('PHRASE', 'five bells in the second dog watch'), ('PHRASE', 'one bell in the second dog watch'), ('PHRASE', 'bells in the last dog watch'), ('AND', 'nore mutiny "five bells" dog watch'), ('AND', 'dog watch "one bell" "half-past six" "eight bells"')]
def get(url, path, tries=3):
    for t in range(tries):
        if os.path.exists(path): return True
        subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', path + '.part', url]); time.sleep(4)
        try: json.load(open(path + '.part', encoding='utf-8')); os.rename(path + '.part', path); return True
        except Exception: time.sleep(15)
    return False
for n, q in enumerate(IA):
    for page in (1, 2, 3):
        f = os.path.join(OUT, 'ia-%02d-p%d.json' % (n, page)); u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote(q) + '&hits_per_page=100&page=%d' % page
        if not get(u, f): print('IA %d page %d: no answer | %s' % (n, page, q)); break
        h = json.load(open(f, encoding='utf-8')).get('response', {}).get('body', {}).get('hits', {}); got = len(h.get('hits', [])); print('IA %d page %d: %s hits in all, %d on this page | %s' % (n, page, h.get('total'), got, q))
        if got < 100: break
for n, (ops, q) in enumerate(LOC):
    for page in (1, 2, 3):
        f = os.path.join(OUT, 'loc-%02d-p%d.json' % (n, page)); u = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=' + ops + '&qs=' + urllib.parse.quote_plus(q) + '&searchType=advanced&fo=json&c=80&sp=%d&at=pagination,search,results&start_date=1789-01-01&end_date=1963-12-31' % page
        if not get(u, f): print('LOC %d page %d: no answer | %s %s' % (n, page, ops, q)); break
        d = json.load(open(f, encoding='utf-8')); got = len(d.get('results', [])); print('LOC %d page %d: %s pages in all, %d on this page | %s %s' % (n, page, (d.get('pagination') or {}).get('of'), got, ops, q))
        if got < 80: break
