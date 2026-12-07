"""fetch_list.py YEAR [YEAR ...] -- the identifiers and titles of the items of one year in the Internet Archive's collection of the National
Agricultural Library's nursery and seed trade catalogs (usda-nurseryandseedcatalog), by the Archive's search of its records
(advancedsearch.php, not disallowed by its robots file, read on 6 December 2026: only /control/ and /report/ are).  One request a year,
three seconds apart; written to the data folder as lists/list-YEAR.json.  Sends nothing but the query."""
import json, subprocess, sys, time
D = '/home/agent2/pansy-data/lists/'
for y in sys.argv[1:]:
    y = int(y); url = 'https://archive.org/advancedsearch.php?q=collection%3Ausda-nurseryandseedcatalog+AND+year%3A' + str(y) + '&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&rows=5000&page=1&output=json'
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-w', '\n%{http_code}', url], capture_output=True, text=True); body, code = r.stdout.rsplit('\n', 1); time.sleep(3)
    if code != '200': print(y, 'NOT FETCHED', code); continue
    j = json.loads(body)['response']; docs = j['docs']; assert j['numFound'] == len(docs), (j['numFound'], len(docs))
    json.dump(docs, open(D + 'list-%d.json' % y, 'w', encoding='utf-8'), ensure_ascii=False); print(y, len(docs), 'items')
