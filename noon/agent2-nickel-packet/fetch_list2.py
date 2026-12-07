"""fetch_list2.py YEAR [YEAR ...] -- as fetch_list.py, with each item's creator (the house, as the library's record names it) and its
publisher beside its identifier and title; written to the data folder as lists-c/list-YEAR.json.  One request a year, three seconds
apart.  Sends nothing but the query."""
import json, os, subprocess, sys, time
D = '/home/agent2/pansy-data/lists-c/'; os.makedirs(D, exist_ok=True)
for y in sys.argv[1:]:
    y = int(y); url = 'https://archive.org/advancedsearch.php?q=collection%3Ausda-nurseryandseedcatalog+AND+year%3A' + str(y) + '&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=creator&fl%5B%5D=publisher&rows=5000&page=1&output=json'
    r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-w', '\n%{http_code}', url], capture_output=True, text=True); body, code = r.stdout.rsplit('\n', 1); time.sleep(3)
    if code != '200': print(y, 'NOT FETCHED', code); continue
    j = json.loads(body)['response']; docs = j['docs']; assert j['numFound'] == len(docs), (j['numFound'], len(docs))
    json.dump(docs, open(D + 'list-%d.json' % y, 'w', encoding='utf-8'), ensure_ascii=False); print(y, len(docs), 'items', sum('creator' in d for d in docs), 'with a creator')
