"""loc_pages.py OUTDIR ADDRESS... -- for each newspaper page of the Library of Congress: its JSON, then its words (the file named at
resource.fulltext_file), 20 seconds between requests; prints the words around "must be done" and whether "Webster" or "bad measures" stand
on the page."""
import json, os, re, subprocess, sys, time
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def get(u, f):
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '120', '-o', f, u]); time.sleep(20)
for n, a in enumerate(sys.argv[2:], 1):
    a = a.replace('http://', 'https://'); j = os.path.join(OUT, 'p%d.json' % n); get(a + '&fo=json', j)
    try: d = json.load(open(j, encoding='utf-8'))
    except Exception as e: print(n, a, 'no answer', str(e)[:60]); continue
    ft = (d.get('resource') or {}).get('fulltext_file') or (d.get('page') or [{}])[0].get('fulltext_file')
    if not ft: print(n, a, 'no fulltext_file named'); continue
    t = os.path.join(OUT, 'p%d.words' % n); get(ft, t)
    raw = open(t, encoding='utf-8', errors='replace').read()
    try:
        w = json.loads(raw); s = json.dumps(w)
        m = re.findall(r'"full_text": "((?:[^"\\]|\\.)*)"', s); s = ' '.join(json.loads('"%s"' % x) for x in m) if m else s
    except Exception: s = re.sub(r'<[^>]+>', ' ', raw)
    s = re.sub(r'\s+', ' ', s)
    print('%d | %s | %d characters | Webster: %s | bad measures: %s' % (n, a, len(s), 'Webster' in s, 'bad measures' in s))
    for m in re.finditer(r'must be done', s): print('     ...' + s[max(0, m.start() - 260):m.end() + 200] + '...')
