"""history-loc.py OUT-DIR N -- old newspapers at the Library of Congress (Chronicling America) asked for the phrases "brightness control" and
"brilliance control" from 1939 to 1963; the N earliest pages found are fetched with their recognised words, and the words round the phrase are printed.  One request at a
time; the answers are kept as they came."""
import sys, os, json, time, subprocess, urllib.parse, re
import xml.etree.ElementTree as ET
out, N = sys.argv[1], int(sys.argv[2]); pages = {}
def curl(url, path, tries=3):
    for t in range(tries):
        if os.path.exists(path): break
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '120', '-o', path + '.part', url]); time.sleep(3)
        try:
            if path.endswith('.json'): json.load(open(path + '.part', encoding='utf-8'))
            else: ET.parse(path + '.part')
            os.rename(path + '.part', path)
        except Exception: time.sleep(10)
    return os.path.exists(path)
for phrase, a, b, k in (('brightness control', '1939-01-01', '1963-12-31', 1), ('brightness control', '1939-01-01', '1963-12-31', 2), ('brilliance control', '1939-01-01', '1963-12-31', 1)):          # (asked twice: the library's counts are not steady; narrower spans of years came back empty)
    p = os.path.join(out, re.sub(r'\W+', '-', phrase) + '-' + a[:4] + '-%d.json' % k)
    url = 'https://www.loc.gov/collections/chronicling-america/?dl=page&ops=PHRASE&qs=' + urllib.parse.quote_plus(phrase) + '&searchType=advanced&fo=json&c=80&at=pagination,search,results&start_date=%s&end_date=%s' % (a, b)
    if not curl(url, p): print('"%s" %s to %s: no answer' % (phrase, a, b)); continue
    d = json.load(open(p, encoding='utf-8')); res = d.get('results', []); print('"%s" %s to %s: %s pages by the library\'s count, %d returned' % (phrase, a, b, (d.get('pagination') or {}).get('of'), len(res)))
    for r in res: pages[r.get('id')] = (str(r.get('date')), str(r.get('title'))[:60], phrase)
for url, (date, title, phrase) in sorted(pages.items(), key=lambda kv: kv[1])[:N]:
    m = re.search(r'resource/([^/]+)/(\d{4}-\d\d-\d\d)/ed-(\d+)/\?sp=(\d+)', url); name = '%s-%s-p%s' % (m.group(1), m.group(2), m.group(4)); rec = os.path.join(out, name + '.json')
    if not curl(url.replace('http://', 'https://') + '&fo=json', rec): print('%s  %s: its record did not come' % (date, title)); continue
    r = json.load(open(rec, encoding='utf-8')); alto = next((x['url'] for x in r.get('page', []) if x['url'].endswith('.xml')), None)
    if not alto or not curl(alto, os.path.join(out, name + '.alto.xml')): print('%s  %s: its words did not come' % (date, title)); continue
    W = [e.get('CONTENT') for e in ET.parse(os.path.join(out, name + '.alto.xml')).getroot().iter() if e.tag.endswith('String')]; L = [re.sub(r'[^a-z]', '', w.lower()) for w in W]
    a0, b0 = phrase.split(); hits = [i for i in range(len(L) - 1) if L[i] == a0 and L[i + 1].startswith(b0)]
    print('%s  %s  (%s; %d words; the phrase %d times)' % (date, title, name, len(W), len(hits)))
    for i in hits[:3]: print('      … ' + ' '.join(W[max(0, i - 45):i + 60]) + ' …')
