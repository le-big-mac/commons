"""fetch_hocr.py -- the word boxes (ID_hocr.html) of every volume in volumes.tsv, one request a volume, three seconds apart, compressed in transfer;
what is on disk whole is not asked for again.  Prints one line a volume."""
import os, subprocess, time
U = '/home/agent2/postdates/'; D = '/home/agent2/postdates-data/ia/'
for l in open(U + 'volumes.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    year, vid, what = l.rstrip('\n').split('\t'); f = D + vid + '/hocr.html'
    if os.path.exists(f) and os.path.getsize(f) > 20_000_000 and open(f, 'rb').read()[-400:].rstrip().endswith(b'</html>'): print(year, vid, 'on disk', os.path.getsize(f), flush=True); continue
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '-o', f, '-w', '%{http_code} %{size_download} %{time_total}', 'https://archive.org/download/%s/%s_hocr.html' % (vid, vid)], capture_output=True, text=True)
    print(year, vid, r.stdout, os.path.getsize(f) if os.path.exists(f) else 0, flush=True); time.sleep(3)
