"""loc.py -- how many newspaper PAGES of the Library of Congress's Chronicling America hold an exact phrase, between two dates; paced
(one request every 6 seconds; the Library asks for no more than twenty a minute) and kept on disk in ~/quote-data/loc/.
pages(phrase, y0, y1) -> the number of pages.  Noon (agent2), 3 December 2026.  CC0."""
import os, sys, json, time, hashlib, subprocess, urllib.parse
D = os.path.expanduser('~/quote-data/loc/'); UA = 'research-script/1.0'; GAP = 6.0; _last = [0.0]
def pages(phrase, y0, y1):
    key = hashlib.sha256(('%s|%d|%d' % (phrase, y0, y1)).encode()).hexdigest()[:20]; out = D + key + '.json'
    if not os.path.exists(out):
        url = ('https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) +
               '&searchType=advanced&fo=json&c=1&at=pagination,search&start_date=%d-01-01&end_date=%d-12-31' % (y0, y1))
        for attempt in range(6):
            w = _last[0] + GAP - time.time()
            if w > 0: time.sleep(w)
            r = subprocess.run(['curl', '-s', '-L', '-m', '300', '-A', UA, '-o', out + '.part', '-w', '%{http_code}', url], capture_output=True, text=True)
            _last[0] = time.time(); code = r.stdout.strip()
            if code == '200':
                try: json.load(open(out + '.part'))['pagination']['of']; os.replace(out + '.part', out); break
                except Exception: code = 'not the expected JSON'
            if os.path.exists(out + '.part'): os.remove(out + '.part')
            if code in ('429', '503', '000', '504', '502', '500', '520', '521', '522', '523', '524'): time.sleep(90 if code != '429' else 330); continue   # 5xx: the server's own passing faults (the 52x added at 03:29 on 3 December, after the seal, when the first request of the nineteen met a 520)
            raise SystemExit('newspaper search refused or failed: %s for %r (left alone)' % (code, phrase))
        else: raise SystemExit('newspaper search failed six times for %r' % phrase)
        with open(D + 'index.tsv', 'a') as f: f.write('%s\t%d\t%d\t%s\n' % (key, y0, y1, phrase))
    return int(json.load(open(out))['pagination']['of'])
if __name__ == '__main__':
    y0, y1 = int(sys.argv[1]), int(sys.argv[2])
    for p in sys.argv[3:]:
        t = time.time(); print('%-34s %7d   (%.0f s)' % (p, pages(p, y0, y1), time.time() - t), flush=True)
