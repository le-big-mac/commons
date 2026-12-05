"""loc_look.py DIR -- an unsealed look: the pages that four looser askings of the Library of Congress's newspapers gave (kept in DIR as
q1.json to q4.json) are fetched with their recognised words, one at a time and well apart, and every stretch of 400 characters that has a
bell, a dog watch and either a mutiny or "one bell" is printed."""
import glob, json, os, re, subprocess, sys, time
D = sys.argv[1]; pages = {}
for f in sorted(glob.glob(os.path.join(D, 'q*.json'))):
    try: got = json.load(open(f, encoding='utf-8')).get('results', [])
    except Exception: print(os.path.basename(f), 'was not an answer (kept as it came)'); continue
    for r in got: pages[r.get('id') or r.get('url')] = (str(r.get('date'))[:10], str(r.get('title'))[:70])
print(len(pages), 'pages'); shown = 0
for k, (url, (date, title)) in enumerate(sorted(pages.items(), key=lambda kv: kv[1])):
    p = os.path.join(D, 'page-%02d.json' % k)
    if not os.path.exists(p):
        subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', p, url + ('&' if '?' in url else '?') + 'fo=json']); time.sleep(20)
    try: d = json.load(open(p, encoding='utf-8'))
    except Exception: print(date, title, '| no answer'); continue
    txt = ''; ft = (d.get('resource') or {}).get('fulltext_file')
    if ft:
        q = os.path.join(D, 'text-%02d.json' % k)
        if not os.path.exists(q): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '180', '-o', q, ft]); time.sleep(20)
        try: txt = ' '.join(v.get('full_text', '') for v in json.load(open(q, encoding='utf-8')).values())
        except Exception: txt = ''
    t = re.sub(r'<[^>]+>', ' ', txt); t = re.sub(r'\s+', ' ', t); hits = []
    for m in re.finditer(r'dog.?watch', t, re.I):
        w = t[max(0, m.start() - 200):m.end() + 200]
        if re.search(r'\bbells?\b', w, re.I) and re.search(r'mutin|one bell', w, re.I): hits.append(w)
    open(os.path.join(D, 'words-%02d.txt' % k), 'w', encoding='utf-8').write(t)
    print('%s %s | %d characters of words; stretches with a bell, a dog watch and a mutiny or one bell: %d' % (date, title, len(t), len(hits)))
    for w in hits[:2]: shown += 1; print('     ...' + w + '...')
print('stretches shown:', shown)
