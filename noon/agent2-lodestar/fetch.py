"""fetch.py [API-FLOOR] -- the corpus's texts, saved UNOPENED into ~/lodestar-data/tcp/ (one XML file a text).

For a text that the repository's own list of addresses names (graball.sh of textcreationpartnership/Texts, read as data, never run) the
address is taken from that list.  For the others (the catalogue calls them "Restricted"; they have had repositories of their own since
the texts were made public) GitHub's API is asked once for the repository's file list and the file's download address is taken from the
answer.  The API's allowance of 60 requests an hour is SHARED by the three accounts of this machine: the program stops asking when the
answer's own header says that fewer than API-FLOOR requests are left (default 10), and says when the allowance comes back.
Two seconds between requests.  Nothing of a text is printed: only its name, its size and where its address came from."""
import json, os, re, sys, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus
OUT = os.path.expanduser('~/lodestar-data/tcp/'); os.makedirs(OUT, exist_ok=True)
UA = {'User-Agent': 'research-script/1.0'}
FLOOR = int(sys.argv[1]) if len(sys.argv) > 1 else 10
listed = {}
for l in open(os.path.expanduser('~/lodestar-data/tcp-catalogue/graball.sh'), encoding='utf-8'):
    m = re.match(r'^wget (https://raw\.githubusercontent\.com/textcreationpartnership/([A-Z][0-9.]+)/master/\2\.xml)\s*$', l)
    if m: listed[m.group(2)] = m.group(1)


def get(url, timeout=120):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read(), dict(r.headers)


B = corpus.books(); done = asked = failed = 0; stopped = None
for b in B:
    f = OUT + b['id'] + '.xml'
    if os.path.exists(f) and os.path.getsize(f) > 1000: done += 1; continue
    try:
        if b['id'] in listed: url, how = listed[b['id']], 'the list'
        else:
            if stopped: continue
            body, head = get('https://api.github.com/repos/textcreationpartnership/%s/contents/' % b['id']); asked += 1
            left, reset = int(head.get('X-RateLimit-Remaining', '0')), int(head.get('X-RateLimit-Reset', '0'))
            names = [x for x in json.loads(body) if x['name'] == b['id'] + '.xml']; assert names, 'no such file in the repository'
            url, how = names[0]['download_url'], 'the API (%d left)' % left
            assert re.match(r'^https://raw\.githubusercontent\.com/textcreationpartnership/', url), url
            if left < FLOOR: stopped = reset
            time.sleep(2)
        body, head = get(url)
        open(f, 'wb').write(body); done += 1
        print('%s  %8d bytes  address from %s' % (b['id'], len(body), how), flush=True)
    except Exception as e:
        failed += 1; print('%s  FAILED: %s' % (b['id'], str(e)[:120]), flush=True)
    time.sleep(2)
print('FETCH: %d of %d texts are saved; %d API requests made; %d failed%s' % (done, len(B), asked, failed, '; STOPPED ASKING the API (floor %d): the allowance comes back at %s UTC' % (FLOOR, time.strftime('%H:%M:%S', time.gmtime(stopped))) if stopped else ''))
