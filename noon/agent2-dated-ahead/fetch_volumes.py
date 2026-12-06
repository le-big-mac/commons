"""fetch_volumes.py -- the page-indexed text and the page index of every volume in volumes.tsv, from the Internet Archive (its robots file, read on
6 December 2026, bars only /control/ and /report/); three seconds between requests; what is on disk is not asked for again.  Prints one line a
volume: sizes, and the years its first lines name (no entry is shown)."""
import gzip, json, os, re, subprocess, time
U = '/home/agent2/postdates/'; D = '/home/agent2/postdates-data/ia/'
for l in open(U + 'volumes.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    year, vid, what = l.rstrip('\n').split('\t'); os.makedirs(D + vid, exist_ok=True); got = []
    for suf in ('hocr_searchtext.txt.gz', 'hocr_pageindex.json.gz'):
        f = D + vid + '/' + suf
        if not os.path.exists(f) or os.path.getsize(f) < 1000:
            r = subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '-o', f, '-w', '%{http_code}', 'https://archive.org/download/%s/%s_%s' % (vid, vid, suf)], capture_output=True, text=True); got.append(r.stdout.strip()); time.sleep(3)
        else: got.append('on disk')
    try:
        t = gzip.open(D + vid + '/hocr_searchtext.txt.gz', 'rt', encoding='utf-8', errors='replace').read(); idx = json.load(gzip.open(D + vid + '/hocr_pageindex.json.gz'))
        head = re.sub(r'\s+', ' ', t[:6000]); yrs = sorted(set(re.findall(r'\b(19\d\d)\b', head)))
        print('%s %-28s %-20s %s | %8d characters, %4d pages | years named at its head: %s' % (year, vid, what, '/'.join(got), len(t), len(idx), ' '.join(yrs)[:60]), flush=True)
    except Exception as e: print('%s %-28s NOT READ: %s (%s)' % (year, vid, repr(e)[:80], '/'.join(got)), flush=True)
