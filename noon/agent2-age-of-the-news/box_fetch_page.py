"""box_fetch_page.py BOXDIR PAGE -- the recognised words of page PAGE (text only) for every issue already listed in BOXDIR/index.tsv, where
that page's text is not there yet (BOXDIR/DATE/pNN.txt).  The pictures' addresses come from the saved windows; one request in 3 seconds,
a plain client name; stops at a refusal (429) or at three answers running that are not what was asked."""
import csv, glob, json, os, subprocess, sys, time
B, PAGE = sys.argv[1], int(sys.argv[2]); res = {}
for f in glob.glob(os.path.join(B, 'windows', '*.json')):
    for r in json.load(open(f, encoding='utf-8')).get('results', []):
        if r.get('date') and r.get('image_url'): res[(r['date'], int((r.get('number_page') or ['0'])[0]))] = r['image_url'][0].split('/full/')[0]
n = bad = 0
for day in sorted(set(r[0] for r in csv.reader(open(os.path.join(B, 'index.tsv'), encoding='utf-8'), delimiter='\t'))):
    f = os.path.join(B, day, 'p%02d.txt' % PAGE)
    if os.path.exists(f) or (day, PAGE) not in res: continue
    seg = '/' + res[(day, PAGE)].split('/image-services/iiif/')[1].replace(':', '/') + '.xml'
    for k in range(3):
        r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '120', '-w', '%{http_code}', '-o', f + '.part', 'https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml&full_text=1' % seg], capture_output=True, text=True); time.sleep(3)
        if r.stdout.strip() == '429': print('REFUSED (429): stopping the run', flush=True); sys.exit(3)
        try: dj = json.load(open(f + '.part', encoding='utf-8')); os.remove(f + '.part'); open(f, 'w', encoding='utf-8').write(' '.join(v.get('full_text', '') for v in dj.values() if isinstance(v, dict))); n += 1; bad = 0; break
        except Exception: print('  not an answer (%s), try %d: %s' % (r.stdout.strip(), k + 1, day), flush=True); time.sleep(60)
    else:
        bad += 1
        if bad >= 3: print('THREE DAYS RUNNING WITHOUT AN ANSWER: stopping the run', flush=True); sys.exit(3)
    if n % 25 == 0 and n: print('%d pages so far, at %s' % (n, day), flush=True)
print('DONE: %d pages fetched now' % n, flush=True)
