"""fetch_scored.py YEAR [YEAR ...] -- the texts of the scored years.  For each year the year's list (lists/list-YEAR.json, fetched if it is not
on the disk) is shuffled with the year as seed and taken from its head; each item's machine-read text (ID_djvu.txt) is fetched (once more if
the Archive answers 500, 502 or 503), and the number of UNITS that packets.py finds in it is counted: NOTHING ELSE of it is looked at.  A
catalog COUNTS with thirty units or more.  The year stops at TEN counted catalogs or at a hundred items tried.  One request in three
seconds.  What happened to each item is appended to text/scored-YEAR.tsv (item, answer, size, units), so a second run goes on where the
first stopped; the last line printed for a year says how many counted."""
import json, os, random, re, subprocess, sys, time
sys.path.insert(0, '/home/agent2/pansy'); import packets as P
D = '/home/agent2/pansy-data/'; WANT, MAXTRY, MIN = 10, 100, 30
def get(url, out=None):
    args = ['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '--max-filesize', '30000000', '-w', '\n%{http_code}'] + (['-o', out] if out else []) + [url]
    r = subprocess.run(args, capture_output=True, text=True, errors='replace'); time.sleep(3); body, _, code = r.stdout.rpartition('\n'); return body, code.strip()
for y in sys.argv[1:]:
    y = int(y); lf = D + 'lists/list-%d.json' % y
    if not os.path.exists(lf):
        body, code = get('https://archive.org/advancedsearch.php?q=collection%3Ausda-nurseryandseedcatalog+AND+year%3A' + str(y) + '&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&rows=5000&page=1&output=json')
        if code != '200': print(y, 'THE LIST DID NOT COME', code, flush=True); continue
        j = json.loads(body)['response']; assert j['numFound'] == len(j['docs']); json.dump(j['docs'], open(lf, 'w', encoding='utf-8'), ensure_ascii=False)
    ids = sorted(d['identifier'] for d in json.load(open(lf, encoding='utf-8'))); random.Random(y).shuffle(ids)
    log = D + 'text/scored-%d.tsv' % y; done = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(log, encoding='utf-8')} if os.path.exists(log) else {}
    counted = sum(1 for v in done.values() if v[1] == '200' and int(v[3]) >= MIN); tried = len(done)
    for i in ids:
        if counted >= WANT or tried >= MAXTRY: break
        if i in done: continue
        f = D + 'text/%s.txt' % i; _, code = get('https://archive.org/download/%s/%s_djvu.txt' % (i, i), f)
        if code in ('500', '502', '503'): _, code = get('https://archive.org/download/%s/%s_djvu.txt' % (i, i), f)
        n = 0
        if code == '200': n = len(P.units(re.sub(r'\s+', ' ', open(f, encoding='utf-8', errors='replace').read())))
        elif os.path.exists(f): os.remove(f)
        open(log, 'a', encoding='utf-8').write('%s\t%s\t%d\t%d\n' % (i, code, os.path.getsize(f) if code == '200' else 0, n)); tried += 1; counted += (code == '200' and n >= MIN)
    print('%d: %d items in the list; tried %d; counted %d' % (y, len(ids), tried, counted), flush=True)
