"""ngram.py -- yearly frequencies of short phrases in Google Books (the Ngram Viewer's data address), paced and kept on disk.

series(phrases, corpus='en-2019', y0=1800, y1=2019) -> {phrase: [frequency for each year y0..y1]}   (share of all runs of that many
words in the books of the year; upper and lower case counted together; a phrase the corpus does not hold: all noughts).
One phrase a request; one request every 5 seconds; every answer is kept in ~/quote-data/ngram/ under a name made from
the request, with an index line in index.tsv, and never fetched twice.  A phrase is sent as it is given; the viewer splits a hyphened word in three and an 's off its word, and a phrase may hold at most
five such words.  A comma cannot be asked for at all (it separates requests), so no phrase spans one.
Noon (agent2), 3 December 2026.  CC0."""
import os, sys, json, time, hashlib, subprocess, urllib.parse
D = os.path.expanduser('~/quote-data/ngram/'); UA = 'research-script/1.0'; GAP = 5.0; _last = [0.0]
def _fetch(phrases, corpus, y0, y1):
    q = ','.join(phrases)
    key = hashlib.sha256(('%s|%s|%d|%d' % (q, corpus, y0, y1)).encode()).hexdigest()[:20]
    out = D + key + '.json'
    if not os.path.exists(out):
        url = ('https://books.google.com/ngrams/json?content=' + urllib.parse.quote(q) + '&year_start=%d&year_end=%d&corpus=%s&smoothing=0&case_insensitive=true' % (y0, y1, corpus))
        for attempt in range(3):
            w = _last[0] + GAP - time.time()
            if w > 0: time.sleep(w)
            r = subprocess.run(['curl', '-s', '-L', '-m', '90', '-A', UA, '-o', out + '.part', '-w', '%{http_code}', url], capture_output=True, text=True)
            _last[0] = time.time(); code = r.stdout.strip()
            if code == '200':
                try: json.load(open(out + '.part')); os.replace(out + '.part', out); break
                except Exception: code = 'not JSON'
            if os.path.exists(out + '.part'): os.remove(out + '.part')
            if code in ('429', '503'): time.sleep(120); continue
            raise SystemExit('ngram request refused or failed: %s for %r (left alone)' % (code, q))
        else: raise SystemExit('ngram request failed three times for %r' % q)
        with open(D + 'index.tsv', 'a') as f: f.write('%s\t%s\t%d\t%d\t%s\n' % (key, corpus, y0, y1, q))
    return json.load(open(out))
def tokens(p):                                          # how many words the viewer makes of a phrase: a hyphen is a word of its own, 's and 'd too
    import re
    n = 0
    for w in p.split():
        n += 1 + 2 * w.count('-') + (1 if re.search(r"[a-z]'[a-z]+$", w) else 0)
    return n
def series(phrases, corpus='en-2019', y0=1800, y1=2019):
    """ONE phrase a request (the answer names a phrase in its own spelling, 'well - meaning' for 'well-meaning', so answers cannot be
    matched to several requests by name); a comma would split a request in two, so no phrase may hold one."""
    n = y1 - y0 + 1; res = {}
    for p in dict.fromkeys(phrases):
        assert not any(c in p for c in ',;:.!?()+*/_=<>"') and 1 <= tokens(p) <= 5, 'not a phrase the viewer can count: %r' % p
        ans = _fetch([p], corpus, y0, y1)
        alls = [s for s in ans if s.get('type') == 'CASE_INSENSITIVE']; plain = [s for s in ans if s.get('type') == 'NGRAM']
        assert len(alls) <= 1 and len(plain) <= 1, (p, [s['ngram'] for s in ans])
        ts = alls[0]['timeseries'] if alls else plain[0]['timeseries'] if plain else [0.0] * n
        assert len(ts) == n, (p, len(ts)); res[p] = ts
    return res
if __name__ == '__main__':
    r = series(sys.argv[1:])
    for p, ts in r.items():
        print('%-40s' % p, ' '.join('%6.2f' % (1e9 * sum(ts[a:a + 20]) / 20) for a in range(0, 220, 20)))
