"""look_pages.py DATADIR ADDRESS... -- an UNSEALED look: pages of the Library of Congress's newspapers read in its own words (20 s between
requests; a page already kept is not asked again); prints for each how often some words of the passage stand on it, and the passage's
surroundings where "lilacs" or "symphonies" stands."""
import json, os, re, subprocess, sys, time
P = sys.argv[1].rstrip('/') + '/loc-pages/'; os.makedirs(P, exist_ok=True)
for a in sys.argv[2:]:
    key = re.sub(r'[^A-Za-z0-9]', '_', a)[-60:]; j = P + key + '.json'; w = P + key + '.words'
    if not os.path.exists(w):
        if not os.path.exists(j): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', j, a + ('&' if '?' in a else '?') + 'fo=json']); time.sleep(20)
        try: pj = json.load(open(j, encoding='utf-8'))
        except Exception: os.remove(j); print(a, '| no data: left'); break
        ft = (pj.get('resource') or {}).get('fulltext_file') or (pj.get('page') or [{}])[0].get('fulltext_file')
        if not ft: print(a, '| no words named'); continue
        subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', w, ft]); time.sleep(20)
    raw = open(w, encoding='utf-8', errors='replace').read()
    try:
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', json.dumps(json.loads(raw))); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else raw
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    s = re.sub(r'\s+', ' ', s); print(a[-34:], len(s), {x: len(re.findall(x, s, re.I)) for x in ('Houssaye', 'Victor Hugo', 'atheis', 'lilacs', 'symphon', 'my head', 'eternal spring', 'dining')})
    k = re.search(r'(?i)lilacs|symphonies of the world', s)
    if k: print('      ...' + s[max(0, k.start() - 2600):k.start() + 500])
