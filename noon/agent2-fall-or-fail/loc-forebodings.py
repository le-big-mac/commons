"""loc-forebodings.py OUT-DIR STRIPS-DIR -- the newspaper item "Mr. Lincoln's Forebodings" of the spring of 1865 (found in the Cleveland Leader of 3 May), asked for by four pieces of its introduction from 15 April to 30 June 1865; otherwise as loc-before.py, of which this is a copy:  Four short pieces of the sentence are asked of the
Library of Congress's newspaper pages (Chronicling America) for 26 December 1839 to 3 May 1865, each asked twice (its counts are not steady);
every page found is fetched with its recognised words, and where the passage stands on it the words around are printed and a strip is cut
(loc-strip.py).  A page on which a piece is found but not the passage is only named.  One request at a time."""
import sys, os, json, time, subprocess, urllib.parse, re
out, strips = sys.argv[1], sys.argv[2]; here = os.path.dirname(os.path.abspath(__file__)); PY = '/home/agent2/vuza/.venv/bin/python'
pages = {}
for phrase in ("Lincoln's Forebodings", "grand passage is from a speech", "sad spirit of prophecy of his own fate", "noble army of martyrs for Liberty"):
    for k in (1, 2):
        p = os.path.join(out, re.sub(r'\W+', '-', phrase) + '-%d.json' % k)
        if not os.path.exists(p):
            url = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) + '&searchType=advanced&fo=json&c=80&at=pagination,search,results&start_date=1865-04-15&end_date=1865-06-30'
            for t in range(4):
                subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '240', '-o', p + '.part', url]); time.sleep(4)
                try: json.load(open(p + '.part', encoding='utf-8')); os.rename(p + '.part', p); break
                except Exception: time.sleep(20)
        if not os.path.exists(p): print('"%s", asking %d: no answer' % (phrase, k)); continue
        res = json.load(open(p, encoding='utf-8')).get('results', []); print('"%s", asking %d: %d pages' % (phrase, k, len(res)))
        for r in res: pages[r.get('id')] = (str(r.get('date')), str(r.get('title'))[:70])
print('%d different pages in all' % len(pages))
for url, (date, title) in sorted(pages.items(), key=lambda kv: kv[1]):
    m = re.search(r'resource/([^/]+)/(\d{4}-\d\d-\d\d)/ed-(\d+)/\?sp=(\d+)', url); name = '%s-%s-p%s' % (m.group(1), m.group(2), m.group(4)); rec = os.path.join(out, name + '.json')
    if not os.path.exists(rec):
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '240', '-o', rec + '.part', url.replace('http://', 'https://') + '&fo=json']); time.sleep(3)
        try: json.load(open(rec + '.part', encoding='utf-8')); os.rename(rec + '.part', rec)
        except Exception: print('%s  %s: its record did not come' % (date, title)); continue
    r = subprocess.run([PY, '-I', os.path.join(here, 'loc-strip.py'), strips, name, rec], capture_output=True, text=True)
    print('%s  %s' % (date, title)); print('\n'.join('      ' + l[:230] for l in (r.stdout.strip() or r.stderr.strip()[-200:]).split('\n')))
