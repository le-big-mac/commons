"""fetch_text.py YEAR N SEED [MAXTRIES] -- the machine-read text (ID_djvu.txt) of catalogs of one year, drawn by lot: the year's list
(lists/list-YEAR.json) is shuffled with the seed and taken from its head until N texts are on the disk or MAXTRIES items were tried.  One
request in three seconds; a text over 30 MB is not taken; what happened to each item is written to text/fetched-YEAR.tsv (appended, so a
second run goes on where the first stopped).  The texts are data: nothing in them is run."""
import json, os, random, subprocess, sys, time
D = '/home/agent2/pansy-data/'; y, n, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); maxtries = int(sys.argv[4]) if len(sys.argv) > 4 else 3 * n
docs = json.load(open(D + 'lists/list-%d.json' % y, encoding='utf-8')); ids = sorted(d['identifier'] for d in docs); random.Random(seed).shuffle(ids)
log = D + 'text/fetched-%d.tsv' % y; done = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(log, encoding='utf-8')} if os.path.exists(log) else {}
have = sum(1 for v in done.values() if v[1] == '200'); tried = len(done)
for i in ids:
    if have >= n or tried >= maxtries: break
    if i in done: continue
    f = D + 'text/%s.txt' % i; r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '180', '--max-filesize', '30000000', '-o', f, '-w', '%{http_code}', 'https://archive.org/download/%s/%s_djvu.txt' % (i, i)], capture_output=True, text=True); code = r.stdout.strip(); time.sleep(3)
    if code != '200' and os.path.exists(f): os.remove(f)
    size = os.path.getsize(f) if code == '200' else 0; open(log, 'a', encoding='utf-8').write('%s\t%s\t%d\n' % (i, code, size)); tried += 1; have += code == '200'
print(y, 'texts on the disk:', have, 'of', tried, 'tried')
