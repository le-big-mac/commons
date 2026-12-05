"""box_fetch.py OUTDIR FIRSTDAY LASTDAY [PAGE] -- for every issue of the New-York Daily Tribune (sn83030213) from FIRSTDAY to LASTDAY (ISO
days) in the Library of Congress's Chronicling America: the recognised words of page PAGE (3 unless given), as text (OUTDIR/DATE/pNN.txt)
and with their positions (OUTDIR/DATE/pNN.words.json.gz), and one line in OUTDIR/index.tsv (date, page, pages in the issue, the picture's
address, whether the words LATEST DATES stand on the page).  Where they do not, pages 2 and 4 are asked too (text only) and noted.

Politeness as in fetch.py: the search once in 12 seconds (half-month windows), the text service once in 3 seconds, one request at a time,
a plain client name; the run stops at the first refusal (429) or at three answers running that are not what was asked.  Resumable: what is
there is not asked again."""
import calendar, datetime, gzip, json, os, re, subprocess, sys, time
OUT, D0, D1 = sys.argv[1], datetime.date.fromisoformat(sys.argv[2]), datetime.date.fromisoformat(sys.argv[3]); PAGE = int(sys.argv[4]) if len(sys.argv) > 4 else 3; L = 'sn83030213'
BOX = re.compile(r'LATE[A-Z]{1,3}\s+DAT[A-Z]{1,3}')
def curl(u, f):
    r = subprocess.run(['curl', '-s', '-L', '--compressed', '-A', 'research-script/1.0', '--max-time', '120', '-w', '%{http_code}', '-o', f + '.part', u], capture_output=True, text=True); return r.stdout.strip()
def get_json(u, f, pause):
    for k in range(3):
        code = curl(u, f); time.sleep(pause)
        if code == '429': print('REFUSED (429): stopping the run', flush=True); sys.exit(3)
        try: d = json.load(open(f + '.part', encoding='utf-8')); os.remove(f + '.part'); return d
        except Exception: print('  not an answer (%s), try %d: %s' % (code, k + 1, u[:110]), flush=True); time.sleep(60)
    print('THREE ANSWERS RUNNING THAT WERE NOT WHAT WAS ASKED: stopping the run', flush=True); sys.exit(3)
def seg_of(r): return '/' + r['image_url'][0].split('/image-services/iiif/')[1].split('/full/')[0].replace(':', '/') + '.xml'
def text_of(r, f):
    if os.path.exists(f): return open(f, encoding='utf-8').read()
    dj = get_json('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml&full_text=1' % seg_of(r), f, 3)
    t = ' '.join(v.get('full_text', '') for v in dj.values() if isinstance(v, dict)); open(f, 'w', encoding='utf-8').write(t); return t
os.makedirs(os.path.join(OUT, 'windows'), exist_ok=True); idx = open(os.path.join(OUT, 'index.tsv'), 'a', encoding='utf-8'); n = found = 0
a = D0
while a <= D1:
    last = calendar.monthrange(a.year, a.month)[1]; b = min(D1, a.replace(day=15) if a.day <= 15 else a.replace(day=last))
    wf = os.path.join(OUT, 'windows', '%s-%s-%s.json' % (L, a.isoformat(), b.isoformat()))
    if os.path.exists(wf): w = json.load(open(wf, encoding='utf-8'))
    else:
        w = get_json('https://www.loc.gov/collections/chronicling-america/?dl=page&fa=number_lccn:%s&dates=%s/%s&fo=json&c=160&at=results&sb=date' % (L, a.isoformat(), b.isoformat()), wf, 12); json.dump(w, open(wf, 'w', encoding='utf-8'))
    rs = [r for r in w.get('results', []) if r.get('date') and r.get('image_url')]
    if len(rs) >= 160: print('WINDOW FULL (%d results): some pages may be missing, %s to %s' % (len(rs), a, b), flush=True)
    for day in sorted(set(r['date'] for r in rs)):
        pages = {int((r.get('number_page') or ['0'])[0]): r for r in rs if r['date'] == day}; dd = os.path.join(OUT, day); os.makedirs(dd, exist_ok=True)
        if PAGE not in pages: print('%s: no page %d among %s' % (day, PAGE, sorted(pages)), flush=True); continue
        if os.path.exists(os.path.join(dd, 'done')): continue
        r = pages[PAGE]; t = text_of(r, os.path.join(dd, 'p%02d.txt' % PAGE)); wj = os.path.join(dd, 'p%02d.words.json.gz' % PAGE)
        if not os.path.exists(wj):
            dj = get_json('https://tile.loc.gov/text-services/word-coordinates-service?segment=%s&format=alto_xml' % seg_of(r), wj + '.tmp', 3); gzip.open(wj, 'wt', encoding='utf-8').write(json.dumps(dj))
        where = str(PAGE) if BOX.search(t) else ''
        if not where:
            for q in (4, 2):
                if q in pages and BOX.search(text_of(pages[q], os.path.join(dd, 'p%02d.txt' % q))): where = str(q); break
        idx.write('%s\t%d\t%d\t%s\t%s\n' % (day, PAGE, len(pages), r['image_url'][0].split('/full/')[0], where or '-')); idx.flush(); open(os.path.join(dd, 'done'), 'w').close(); n += 1; found += bool(where)
        print('%s: %d pages in the issue; the box %s' % (day, len(pages), 'on page ' + where if where else 'NOT FOUND on pages 3, 4, 2'), flush=True)
    a = b + datetime.timedelta(days=1)
print('DONE: %d issues fetched now, the box found in %d' % (n, found), flush=True)
